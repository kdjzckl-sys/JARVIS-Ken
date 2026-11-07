import type { NextRequest } from "next/server";
import { sessionFromRequest } from "@/lib/auth/request";
import { getDb } from "@/lib/db";
import { forbidden, isSameOrigin, json, unauthorized } from "@/lib/http/guard";
import { TEST_PAYLOAD } from "@/lib/push/notify";
import { PushSender, webPushTransportFromEnv } from "@/lib/push/sender";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";
export const maxDuration = 30;

// "Send me a test push": lets the user confirm pushes reach this device (iPhone home-screen
// installs especially). One per user per 30 seconds; in-memory, per server instance.
const lastSent = new Map<string, number>();
const WINDOW_MS = 30_000;

export async function POST(req: NextRequest) {
  if (!isSameOrigin(req)) return forbidden();
  const session = await sessionFromRequest(req);
  if (!session) return unauthorized();
  const now = Date.now();
  if (now - (lastSent.get(session.userId) ?? 0) < WINDOW_MS) {
    return json({ ok: false, code: "rate_limited", message: "Wait half a minute before sending another test." }, 429);
  }
  lastSent.set(session.userId, now);
  const sender = new PushSender(await webPushTransportFromEnv());
  if (!sender.enabled) {
    return json({ ok: false, code: "push_not_configured", message: "Push isn't configured on this server (VAPID keys missing)." }, 503);
  }
  // The user asked for this one: no switch and no quiet hours apply (lib/push/notify.ts mayNotify).
  // At most 10 devices, each send bounded; still no send starts that could outlive maxDuration (D-2).
  const delivered = await sender.notifyUser(await getDb(), session.userId, TEST_PAYLOAD, new Date(), {
    deadlineAt: now + maxDuration * 1000 - 5_000,
  });
  return json({
    ok: delivered > 0,
    delivered,
    message:
      delivered > 0
        ? `Test push sent to ${delivered} ${delivered === 1 ? "device" : "devices"}.`
        : "No device accepted the push. Turn pushes off and on again on this device.",
  });
}
