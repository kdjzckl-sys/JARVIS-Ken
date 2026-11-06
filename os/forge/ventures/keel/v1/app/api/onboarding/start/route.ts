import type { NextRequest } from "next/server";
import { sessionFromRequest } from "@/lib/auth/request";
import { FingerprintKeyError } from "@/lib/crypto/tokens";
import { getDb } from "@/lib/db";
import { forbidden, isSameOrigin, json, unauthorized } from "@/lib/http/guard";
import { ProviderConfigError } from "@/lib/model/types";
import { claimOnboarding } from "@/lib/profile/repo";
import { accountView } from "@/lib/queue/repo";
import { workerDepsFromEnv } from "@/lib/runtime";
import { deadlineFor, runUserPass } from "@/lib/worker/pass";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";
export const maxDuration = 60;

// Onboarding, after the plain-language screen: the user's FIRST pass, run now instead of waiting
// for cron. Once only: an onboarded user gets 409, so this route can't be used to run passes on
// demand (cron does that). Budget, deadline and the one-pass-per-user slot apply as everywhere.
// The once-only claim is taken BEFORE the pass (ultron V11-10): a request killed at maxDuration
// has already spent its claim, so a retry gets 409 and cron picks the user up as usual.
export async function POST(req: NextRequest) {
  if (!isSameOrigin(req)) return forbidden();
  const session = await sessionFromRequest(req);
  if (!session) return unauthorized();
  const db = await getDb();
  const account = await accountView(db, session.userId);
  if (account.kind !== "google" || account.connection !== "active") {
    return json({ ok: false, code: "no_connection", message: "Connect Google first." }, 409);
  }
  if (account.onboarded) return json({ ok: false, code: "already_onboarded", message: "Keel already ran your first pass." }, 409);

  let deps;
  try {
    deps = await workerDepsFromEnv({ deadlineAt: deadlineFor(maxDuration) });
  } catch (err) {
    if (err instanceof ProviderConfigError) return json({ ok: false, code: "not_configured", message: "The model provider isn't configured." }, 503);
    if (err instanceof FingerprintKeyError) return json({ ok: false, code: "not_configured", message: "Keel isn't fully configured." }, 503);
    throw err;
  }
  if (!(await claimOnboarding(db, session.userId, new Date()))) {
    return json({ ok: false, code: "already_onboarded", message: "Keel already ran your first pass." }, 409);
  }
  const r = await runUserPass(deps, session.userId, "onboarding");
  return json({ ok: r.status === "ok" || r.status === "busy", status: r.status, drafted: r.decisionsDrafted });
}
