import { NextResponse } from "next/server";
import { brandFromParam, listHooks, listReferences, newId, nowIso, putHooks } from "@/lib/studio/store";
import { mineHooks } from "@/lib/studio/hooks";
import { requireCockpitRequest } from "@/lib/cockpitGuard";
import type { StudioHook } from "@/lib/studio/types";

export const dynamic = "force-dynamic";

/**
 * Hook library — the mined, scored opening lines the spec builder picks clips
 * against. Mined from the WHOLE corpus (own + competitor): a hook that worked
 * for someone else is exactly the structural pattern worth stealing, while
 * Kenneth's own high performers keep the library on-voice.
 *
 * GET  returns the stored library.
 * POST re-mines from the current corpus and REPLACES it — mining is idempotent
 * over the same corpus, so replacing avoids unbounded duplicate accumulation.
 */

export async function GET(req: Request) {
  const brand = brandFromParam(new URL(req.url).searchParams.get("brand"));
  const hooks = await listHooks(brand);
  return NextResponse.json({ ok: true, brand, hooks });
}

export async function POST(req: Request) {
  // CSRF — state-changing (rebuilds and persists the hook library).
  const blocked = requireCockpitRequest(req);
  if (blocked) return blocked;

  const brand = brandFromParam(new URL(req.url).searchParams.get("brand"));
  const refs = await listReferences(brand);
  if (refs.length === 0) {
    return NextResponse.json(
      { ok: false, error: "no references yet - add some before mining hooks" },
      { status: 400 },
    );
  }

  const mined = mineHooks(refs);
  const ts = nowIso();
  const hooks: StudioHook[] = mined.hooks.map((h) => ({
    id: newId(),
    brand,
    source_ref_id: h.source_ref_id,
    hook_text: h.hook_text,
    pattern: h.pattern,
    score: h.score,
    why_it_works: h.why_it_works,
    created_at: ts,
    updated_at: ts,
  }));
  await putHooks(brand, hooks);

  return NextResponse.json({
    ok: true,
    brand,
    hooks,
    caption_cues: mined.caption_cues,
    refs_processed: mined.refs_processed,
    mode: mined.mode,
  });
}
