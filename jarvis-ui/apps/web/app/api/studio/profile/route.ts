import { NextResponse } from "next/server";
import { brandFromParam, getProfile, listReferences, nowIso, putProfile } from "@/lib/studio/store";
import { buildProfile } from "@/lib/studio/profile";
import { requireCockpitRequest } from "@/lib/cockpitGuard";
import type { StudioStyleProfile } from "@/lib/studio/types";

export const dynamic = "force-dynamic";

/**
 * Brand style profile — derived from the `source:"own"` references, i.e. what
 * Kenneth's voice actually IS on that brand, not what he'd like it to be.
 *
 * GET  returns the stored profile (null if never built).
 * POST rebuilds it from the current corpus and stores the result.
 *
 * Derivation is deterministic and needs no model key (`mode:"heuristic"`). A key
 * would upgrade quality; it does not gate the feature.
 */

export async function GET(req: Request) {
  const brand = brandFromParam(new URL(req.url).searchParams.get("brand"));
  return NextResponse.json({ ok: true, brand, profile: await getProfile(brand) });
}

export async function POST(req: Request) {
  // CSRF — state-changing (rebuilds and persists the brand style profile).
  const blocked = requireCockpitRequest(req);
  if (blocked) return blocked;

  const brand = brandFromParam(new URL(req.url).searchParams.get("brand"));
  const refs = await listReferences(brand);
  // Profile from Kenneth's OWN posts only — deriving his voice from competitor
  // material would train the brand toward someone else's.
  const own = refs.filter((r) => r.source === "own");
  if (own.length === 0) {
    return NextResponse.json(
      {
        ok: false,
        error:
          'no "own" references yet - add a few of your own posts before building a style profile',
      },
      { status: 400 },
    );
  }

  const built = buildProfile(own);
  const profile: StudioStyleProfile = {
    brand,
    tone: built.tone,
    pacing: built.pacing,
    caption_style: built.caption_style,
    hook_patterns: built.hook_patterns,
    dos_donts: built.dos_donts,
    mode: built.mode,
    updated_at: nowIso(),
  };
  await putProfile(brand, profile);
  return NextResponse.json({ ok: true, brand, profile, refs_used: own.length });
}
