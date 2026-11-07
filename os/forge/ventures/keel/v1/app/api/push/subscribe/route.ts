import type { NextRequest } from "next/server";
import { sessionFromRequest } from "@/lib/auth/request";
import { type Db, type Queryable, getDb, withService, withUser } from "@/lib/db";
import { forbidden, isSameOrigin, json, readJson, unauthorized } from "@/lib/http/guard";
import { MAX_SUBSCRIPTIONS_PER_USER } from "@/lib/push/sender";
import { PushSubscriptionInput, PushUnsubscribeInput, subscriptionExpiry } from "@/lib/push/validate";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

/**
 * True when the user already has MAX_SUBSCRIPTIONS_PER_USER devices other than this endpoint. With
 * `lock`, two registrations by the same user are serialized first (a transaction-scoped advisory
 * lock, so it is safe on a pooled connection), and the count cannot be raced past the cap.
 */
async function deviceCapTx(tx: Queryable, userId: string, endpoint: string, lock: boolean): Promise<boolean> {
  if (lock) await tx.query("select pg_advisory_xact_lock(hashtext('keel.push_subscriptions:' || $1))", [userId]);
  const r = await tx.query<{ n: number }>(
    "select count(*)::int as n from keel.push_subscriptions where user_id = $1 and endpoint <> $2",
    [userId, endpoint],
  );
  return (r.rows[0]?.n ?? 0) >= MAX_SUBSCRIPTIONS_PER_USER;
}

function atDeviceCap(db: Db, userId: string, endpoint: string, lock: boolean): Promise<boolean> {
  return withUser(db, userId, (tx) => deviceCapTx(tx, userId, endpoint, lock));
}

function tooManyDevices() {
  return json(
    {
      ok: false,
      code: "too_many_devices",
      message: `Keel already pushes to ${MAX_SUBSCRIPTIONS_PER_USER} devices on this account. Turn pushes off on one you no longer use, then try again.`,
    },
    409,
  );
}

export async function POST(req: NextRequest) {
  if (!isSameOrigin(req)) return forbidden();
  const session = await sessionFromRequest(req);
  if (!session) return unauthorized();
  const parsed = PushSubscriptionInput.safeParse(await readJson(req));
  if (!parsed.success) return json({ ok: false, code: "bad_request", message: "That push subscription isn't valid here." }, 400);
  const { endpoint, keys, expirationTime } = parsed.data;
  const now = new Date();
  if (typeof expirationTime === "number" && expirationTime <= now.getTime()) {
    return json({ ok: false, code: "expired", message: "This browser handed over a push subscription that has already expired." }, 400);
  }
  const expiresAt = subscriptionExpiry(expirationTime, now);
  const db = await getDb();
  // At most MAX_SUBSCRIPTIONS_PER_USER devices (ultron D-2): every push walks them in turn inside
  // the cron. Re-registering a device already on the account (the settings screen does on every
  // open) never counts against it. Checked before anything changes, and again under a lock below.
  if (await atDeviceCap(db, session.userId, endpoint, false)) return tooManyDevices();
  // A browser endpoint belongs to one device. If another account on this device registered it
  // earlier, that registration ends here (owner-level, because RLS hides the other user's row).
  await withService(db, (tx) =>
    tx.query("delete from keel.push_subscriptions where endpoint = $1 and user_id <> $2", [endpoint, session.userId]),
  );
  const stored = await withUser(db, session.userId, async (tx) => {
    if (await deviceCapTx(tx, session.userId, endpoint, true)) return false;
    await tx.query(
      `insert into keel.push_subscriptions (user_id, endpoint, p256dh, auth, user_agent, expires_at)
       values ($1, $2, $3, $4, $5, $6::timestamptz)
       on conflict (endpoint) do update set p256dh = excluded.p256dh, auth = excluded.auth, user_agent = excluded.user_agent,
         expires_at = excluded.expires_at, failure_count = 0, last_failure_at = null`,
      [
        session.userId,
        endpoint,
        keys.p256dh,
        keys.auth,
        (req.headers.get("user-agent") ?? "").slice(0, 512) || null,
        expiresAt ? expiresAt.toISOString() : null,
      ],
    );
    return true;
  });
  if (!stored) return tooManyDevices();
  return json({ ok: true });
}

export async function DELETE(req: NextRequest) {
  if (!isSameOrigin(req)) return forbidden();
  const session = await sessionFromRequest(req);
  if (!session) return unauthorized();
  const parsed = PushUnsubscribeInput.safeParse(await readJson(req));
  if (!parsed.success) return json({ ok: false, code: "bad_request", message: "Send { endpoint }." }, 400);
  await withUser(await getDb(), session.userId, (tx) =>
    tx.query("delete from keel.push_subscriptions where endpoint = $1 and user_id = $2", [parsed.data.endpoint, session.userId]),
  );
  return json({ ok: true });
}
