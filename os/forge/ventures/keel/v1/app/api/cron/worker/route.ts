import { NextResponse } from "next/server";
import { FingerprintKeyError } from "@/lib/crypto/tokens";
import { checkCronAuth } from "@/lib/http/cron";
import { ProviderConfigError } from "@/lib/model/types";
import { workerDepsFromEnv } from "@/lib/runtime";
import { getDb } from "@/lib/db";
import { runScheduledNotifications } from "@/lib/push/schedule";
import { recordWeeklyReceipts } from "@/lib/receipt-log";
import { deadlineFor, runPurgeSweep, runWorkerPass } from "@/lib/worker/pass";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";
export const maxDuration = 60;

// The 15-minute trigger is Vercel Schedules (vercel.json `schedules.keel-worker`, a `path` target). Hobby
// allows */15 with a fixed 15-minute jitter window; legacy Vercel Cron Jobs (`crons`) would refuse it. The
// scheduler sends GET (requestMethod) with `Authorization: Bearer ${CRON_SECRET}` on every run
// (vercel.com/docs/schedules/handle-runs, read 2026-11-07). deploy/cron-worker/ is an undeployed fallback.
// One pass over every user. Runs never retry and can arrive twice, late or overlapping; the pass is safe to repeat
// (tests/idempotency.test.ts: a rerun drafts nothing, overlapping passes draft each item once).
// The scheduler gets `{ ok }` and nothing else (ultron 2026-11-07 P3-3): no counts leave the function.
export async function GET(req: Request) {
  const auth = checkCronAuth(req.headers.get("authorization"), process.env.CRON_SECRET);
  if (auth === "not_configured") return new NextResponse("Cron is not configured", { status: 503 });
  if (auth === "unauthorized") return new NextResponse("Unauthorized", { status: 401 });

  // No model call may still be running when the function hits maxDuration (ultron P3-4).
  const deadlineAt = deadlineFor(maxDuration);
  let deps;
  try {
    deps = await workerDepsFromEnv({ deadlineAt });
  } catch (err) {
    const missing =
      err instanceof ProviderConfigError ? "Model provider is not configured" : err instanceof FingerprintKeyError ? "KEEL_FINGERPRINT_SECRET is not configured" : null;
    if (!missing) throw err;
    // No pass can run, but the 24 h body purge needs no key and no model: it still runs for every
    // user, then the route answers 503 so the misconfiguration stays loud (ultron R-2).
    await runPurgeSweep(await getDb(), new Date());
    return new NextResponse(`${missing}. Expired message bodies were still purged.`, { status: 503 });
  }
  const results = await runWorkerPass(deps, "cron");
  // After the pass, so the morning brief counts what this pass just drafted. Same deadline.
  await runScheduledNotifications(deps.db, deps.push, deps.now(), { deadlineAt });
  // Sunday from 18:00 local: the week's receipt counts and model cost into keel.weekly_receipts
  // (internal; every user, with or without a device). Same deadline; once per user per Sunday.
  await recordWeeklyReceipts(deps.db, deps.now(), { deadlineAt });
  return NextResponse.json({ ok: results.every((r) => r.status !== "error") }, { headers: { "Cache-Control": "no-store" } });
}
