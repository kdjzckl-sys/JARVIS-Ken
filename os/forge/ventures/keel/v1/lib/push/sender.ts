import { type Db, withUser } from "../db/client";
import { isAllowedPushEndpoint } from "./validate";

// Web Push. The payload never carries mail content: push services (Apple, Google, Mozilla,
// Microsoft) are third parties, so a push says only "N decisions drafted, nothing sent".
// iOS requires every push to show a notification, and the service worker always does.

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

export class PushSender {
  constructor(private readonly transport: PushTransport | null) {}

  get enabled(): boolean {
    return this.transport !== null;
  }

  /** Delivers to every subscription of the user. Returns how many push services accepted it. */
  async notifyUser(db: Db, userId: string, payload: PushPayload): Promise<number> {
    if (!this.transport) return 0;
    const subs = await withUser(db, userId, (tx) =>
      tx.query<StoredSubscription & { id: string }>(
        "select id, endpoint, p256dh, auth from keel.push_subscriptions where user_id = $1",
        [userId],
      ),
    );
    const body = JSON.stringify(payload);
    let delivered = 0;
    for (const sub of subs.rows) {
      if (!isAllowedPushEndpoint(sub.endpoint)) continue;
      let status: number;
      try {
        status = await this.transport.send(sub, body);
      } catch {
        continue;
      }
      if (status === 404 || status === 410) {
        await withUser(db, userId, (tx) => tx.query("delete from keel.push_subscriptions where id = $1", [sub.id]));
      } else if (status >= 200 && status < 300) {
        delivered++;
        await withUser(db, userId, (tx) =>
          tx.query("update keel.push_subscriptions set last_success_at = now() where id = $1", [sub.id]),
        );
      }
    }
    return delivered;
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
        const res = await webpush.sendNotification(
          { endpoint: sub.endpoint, keys: { p256dh: sub.p256dh, auth: sub.auth } },
          payload,
          { vapidDetails: { subject, publicKey, privateKey }, TTL: 12 * 3600, urgency: "normal", timeout: 10_000 },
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

export function draftedPayload(count: number): PushPayload {
  return {
    title: "Keel",
    body: `${count} decision${count === 1 ? "" : "s"} drafted, nothing sent.`,
    tag: "keel-drafts",
    url: "/",
  };
}
