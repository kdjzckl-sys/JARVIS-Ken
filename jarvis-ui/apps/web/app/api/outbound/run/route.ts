import { NextResponse } from "next/server";
import { runDyno } from "@/lib/dyno";
import { requireCockpitRequest } from "@/lib/cockpitGuard";

export const dynamic = "force-dynamic";

/**
 * POST /api/outbound/run — the "Run Dyno" button. Re-runs the verification +
 * routing engine over the live window and rewrites dyno's snapshot
 * (`outbound.json`). Read-only on the lead store; only dyno's own output is
 * written here. `?business=auctus` scopes it. The client re-polls /api/outbound
 * after this resolves to pick up the fresh counts and per-card verdicts.
 */
export async function POST(req: Request) {
  // CSRF: re-runs dyno and rewrites outbound.json. [Ultron audit] Guard first.
  const blocked = requireCockpitRequest(req);
  if (blocked) return blocked;

  const business = new URL(req.url).searchParams.get("business") || "auctus";
  try {
    const result = await runDyno(business);
    if (!result.ok) {
      return NextResponse.json({ ok: false, error: `unknown business "${business}"` }, { status: 400 });
    }
    return NextResponse.json(result);
  } catch {
    return NextResponse.json({ ok: false, error: "dyno run failed" }, { status: 500 });
  }
}
