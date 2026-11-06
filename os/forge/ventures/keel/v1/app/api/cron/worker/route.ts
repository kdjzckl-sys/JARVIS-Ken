import { NextResponse } from "next/server";
import { FingerprintKeyError } from "@/lib/crypto/tokens";
import { checkCronAuth } from "@/lib/http/cron";
import { ProviderConfigError } from "@/lib/model/types";
import { workerDepsFromEnv } from "@/lib/runtime";
import { deadlineFor, runWorkerPass } from "@/lib/worker/pass";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";
export const maxDuration = 60;

// Vercel Cron: GET with `Authorization: Bearer ${CRON_SECRET}` (vercel.json schedules it every 15
// minutes). One pass over every user. The response carries counts only, never mail content.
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
    if (err instanceof ProviderConfigError) return new NextResponse("Model provider is not configured", { status: 503 });
    if (err instanceof FingerprintKeyError) return new NextResponse("KEEL_COOKIE_SECRET is not configured", { status: 503 });
    throw err;
  }
  const results = await runWorkerPass(deps, "cron");
  return NextResponse.json(
    {
      ok: results.every((r) => r.status !== "error"),
      users: results.length,
      drafted: results.reduce((n, r) => n + r.decisionsDrafted, 0),
      paused: results.filter((r) => r.status === "paused_budget").length,
      errors: results.filter((r) => r.status === "error").length,
    },
    { headers: { "Cache-Control": "no-store" } },
  );
}
