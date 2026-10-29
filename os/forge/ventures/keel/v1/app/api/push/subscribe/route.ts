import type { NextRequest } from "next/server";
import { sessionFromRequest } from "@/lib/auth/request";
import { getDb, withService, withUser } from "@/lib/db";
import { forbidden, isSameOrigin, json, readJson, unauthorized } from "@/lib/http/guard";
import { PushSubscriptionInput, PushUnsubscribeInput } from "@/lib/push/validate";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

export async function POST(req: NextRequest) {
  if (!isSameOrigin(req)) return forbidden();
  const session = await sessionFromRequest(req);
  if (!session) return unauthorized();
  const parsed = PushSubscriptionInput.safeParse(await readJson(req));
  if (!parsed.success) return json({ ok: false, code: "bad_request", message: "That push subscription isn't valid here." }, 400);
  const { endpoint, keys } = parsed.data;
  const db = await getDb();
  // A browser endpoint belongs to one device. If another account on this device registered it
  // earlier, that registration ends here (owner-level, because RLS hides the other user's row).
  await withService(db, (tx) =>
    tx.query("delete from keel.push_subscriptions where endpoint = $1 and user_id <> $2", [endpoint, session.userId]),
  );
  await withUser(db, session.userId, (tx) =>
    tx.query(
      `insert into keel.push_subscriptions (user_id, endpoint, p256dh, auth, user_agent)
       values ($1, $2, $3, $4, $5)
       on conflict (endpoint) do update set p256dh = excluded.p256dh, auth = excluded.auth, user_agent = excluded.user_agent`,
      [session.userId, endpoint, keys.p256dh, keys.auth, (req.headers.get("user-agent") ?? "").slice(0, 512) || null],
    ),
  );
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
