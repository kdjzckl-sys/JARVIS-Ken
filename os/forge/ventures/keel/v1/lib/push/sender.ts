import { type Db, withUser } from "../db/client";
import { isAllowedPushEndpoint } from "./validate";

// Web Push. The payload never carries mail content: push services (Apple, Google, Mozilla,
// Microsoft) are third parties, so a push carries counts only (lib/push/notify.ts holds the copy).
// iOS requires every push to show a notification, and the service worker always does.
//
// Cleanup of subscriptions that can no longer be delivered to, on every send:
//   * 404 / 410 from the push service: the subscription is gone. Deleted at once.
//   * the browser's own expirationTime has passed: deleted before anything is sent to it.
//   * MAX_CONSECUTIVE_FAILURES refusals in a row (any other 4xx, e.g. a 403 after a VAPID key
//     change): deleted. A success resets the count. 429 and 5xx are the push service's trouble,
//     not the subscription's, and count for nothing.
//   * an endpoint that fails the allowlist (stored before a rule tightened): deleted, never POSTed to.

export interface PushPayload {
  title: string;
  body: string;
  tag: string;
  url: string;
}

export interface StoredSubscription {
  endpoint: string;
  p256dh: string;
  auth: string;
}

export interface PushTransport {
  /** Resolves with the push service's HTTP status. Rejects only on network failure. */
  send(sub: StoredSubscription, payload: string): Promise<number>;
}

export const MAX_CONSECUTIVE_FAILURES = 5;
/** One push service call's ceiling (web-push `timeout`). No send starts with less than this left. */
export const SEND_TIMEOUT_MS = 10_000;
/** Devices per user (ultron D-2): past this the subscribe route answers 409. */
export const MAX_SUBSCRIPTIONS_PER_USER = 10;

export interface NotifyOptions {
  /** Epoch ms. A send that could not finish before it is not started (ultron D-2). */
  deadlineAt?: number;
  /** Wall clock for the deadline check; tests pass a fake. */
  clock?: () => number;
}

interface SubRow extends StoredSubscription {
  id: string;
  expires_at: Date | string | null;
}

export class PushSender {
  constructor(private readonly transport: PushTransport | null) {}

  get enabled(): boolean {
    return this.transport !== null;
  }

  /**
   * Delivers to every live subscription of the user, in turn, until the deadline: a send that could
   * not finish before `deadlineAt` is not started, so a user with many devices cannot push the cron
   * past maxDuration (ultron D-2). Returns how many push services accepted it.
   */
  async notifyUser(db: Db, userId: string, payload: PushPayload, now: Date = new Date(), opts: NotifyOptions = {}): Promise<number> {
    if (!this.transport) return 0;
    const wall = opts.clock ?? Date.now;
    const subs = await withUser(db, userId, (tx) =>
      tx.query<SubRow>("select id, endpoint, p256dh, auth, expires_at from keel.push_subscriptions where user_id = $1", [userId]),
    );
    const body = JSON.stringify(payload);
    let delivered = 0;
    for (const sub of subs.rows) {
      const expired = sub.expires_at !== null && new Date(sub.expires_at).getTime() <= now.getTime();
      if (expired || !isAllowedPushEndpoint(sub.endpoint)) {
        await this.remove(db, userId, sub.id);
        continue;
      }
      if (opts.deadlineAt !== undefined && wall() + SEND_TIMEOUT_MS > opts.deadlineAt) break;
      let status: number;
      try {
        status = await this.transport.send(sub, body);
      } catch {
        continue;
      }
      if (status === 404 || status === 410) {
        await this.remove(db, userId, sub.id);
      } else if (status >= 200 && status < 300) {
        delivered++;
        await withUser(db, userId, (tx) =>
          tx.query("update keel.push_subscriptions set last_success_at = $2::timestamptz, failure_count = 0 where id = $1", [
            sub.id,
            now.toISOString(),
          ]),
        );
      } else if (status >= 400 && status < 500 && status !== 429) {
        const r = await withUser(db, userId, (tx) =>
          tx.query<{ failure_count: number }>(
            "update keel.push_subscriptions set failure_count = failure_count + 1, last_failure_at = $2::timestamptz where id = $1 returning failure_count",
            [sub.id, now.toISOString()],
          ),
        );
        if ((r.rows[0]?.failure_count ?? 0) >= MAX_CONSECUTIVE_FAILURES) await this.remove(db, userId, sub.id);
      }
    }
    return delivered;
  }

  private async remove(db: Db, userId: string, id: string): Promise<void> {
    await withUser(db, userId, (tx) => tx.query("delete from keel.push_subscriptions where id = $1", [id]));
  }
}

/** web-push with VAPID keys from env. Null (push off) if the keys are not configured. */
export async function webPushTransportFromEnv(env: NodeJS.ProcessEnv = process.env): Promise<PushTransport | null> {
  const publicKey = env.VAPID_PUBLIC_KEY;
  const privateKey = env.VAPID_PRIVATE_KEY;
  const subject = env.VAPID_SUBJECT;
  if (!publicKey || !privateKey || !subject) return null;
  const { default: webpush } = await import("web-push");
  return {
    async send(sub, payload) {
      try {
        // web-push signs a VAPID JWT (ES256, aud = the endpoint's origin, sub = VAPID_SUBJECT) on
        // every send and encrypts the payload to the subscription's p256dh/auth (RFC 8291).
        const res = await webpush.sendNotification(
          { endpoint: sub.endpoint, keys: { p256dh: sub.p256dh, auth: sub.auth } },
          payload,
          { vapidDetails: { subject, publicKey, privateKey }, TTL: 12 * 3600, urgency: "normal", timeout: SEND_TIMEOUT_MS },
        );
        return res.statusCode;
      } catch (err) {
        const code = (err as { statusCode?: number }).statusCode;
        if (typeof code === "number") return code;
        throw err;
      }
    },
  };
}

/** Kept for existing callers and tests; the copy lives in lib/push/notify.ts. */
export function draftedPayload(count: number): PushPayload {
  return {
    title: "Keel",
    body: `${count} decision${count === 1 ? "" : "s"} drafted, nothing sent.`,
    tag: "keel-drafts",
    url: "/",
  };
}
