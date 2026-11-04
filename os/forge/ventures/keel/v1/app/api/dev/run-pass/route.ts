import type { NextRequest } from "next/server";
import { sessionFromRequest } from "@/lib/auth/request";
import { devToolsEnabled } from "@/lib/config";
import { forbidden, isSameOrigin, json, notFound, unauthorized } from "@/lib/http/guard";
import { workerDepsFromEnv } from "@/lib/runtime";
import { deadlineFor, runUserPass } from "@/lib/worker/pass";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";
export const maxDuration = 60;

// Local testing: run one worker pass for the signed-in user now, instead of waiting for cron.
// Same gate as dev sign-in (KEEL_DEV_LOGIN=true, never on Vercel).
export async function POST(req: NextRequest) {
  if (!devToolsEnabled()) return notFound();
  if (!isSameOrigin(req)) return forbidden();
  const session = await sessionFromRequest(req);
  if (!session) return unauthorized();
  const r = await runUserPass(await workerDepsFromEnv({ deadlineAt: deadlineFor(maxDuration) }), session.userId, "dev");
  return json({ ok: r.status !== "error", status: r.status, drafted: r.decisionsDrafted, pushSent: r.pushSent });
}
