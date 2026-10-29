import type { NextRequest } from "next/server";
import { sessionFromRequest } from "@/lib/auth/request";
import { devToolsEnabled } from "@/lib/config";
import { forbidden, isSameOrigin, json, notFound, unauthorized } from "@/lib/http/guard";
import { workerDepsFromEnv } from "@/lib/runtime";
import { runUserPass } from "@/lib/worker/pass";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

// Local testing: run one worker pass for the signed-in user now, instead of waiting for cron.
// Same gate as dev sign-in (KEEL_DEV_LOGIN=true, never on Vercel).
export async function POST(req: NextRequest) {
  if (!devToolsEnabled()) return notFound();
  if (!isSameOrigin(req)) return forbidden();
  const session = await sessionFromRequest(req);
  if (!session) return unauthorized();
  const r = await runUserPass(await workerDepsFromEnv(), session.userId, "dev");
  return json({ ok: r.status !== "error", status: r.status, drafted: r.decisionsDrafted, pushSent: r.pushSent });
}
