import { NextResponse } from "next/server";
import {
  addSpec, brandFromParam, getProfile, listHooks, listSpecs, newId, nowIso, updateSpec,
} from "@/lib/studio/store";
import { buildSpec } from "@/lib/studio/spec";
import { requireCockpitRequest } from "@/lib/cockpitGuard";
import type { SpecHookInput, SpecProfileInput } from "@/lib/studio/spec";
import type { SpecStatus, StudioSpec } from "@/lib/studio/types";

export const dynamic = "force-dynamic";

/**
 * Edit specs — the deliverable. Given a transcript (pasted, or an uploaded
 * SRT/VTT with real timestamps), produce an EDL of ranked clip picks, an SRT
 * caption track, a styled-caption JSON, title options, per-platform variants
 * (IG Reel / YT Short / TikTok) and a thumbnail brief.
 *
 * HONEST PHYSICS — inherited from the original engine and still true here:
 *   - No ASR. The builder consumes an EXISTING transcript. It never invents one
 *     from audio, and raw text without timestamps gets clearly-estimated ones.
 *   - No rendering. Output is the PLAN, not the pixels. Remotion (the reel
 *     factory) or a human renders the MP4 — see /api/studio/specs/queue.
 */

const MAX_TRANSCRIPT = 500_000;

export async function GET(req: Request) {
  const brand = brandFromParam(new URL(req.url).searchParams.get("brand"));
  return NextResponse.json({ ok: true, brand, specs: await listSpecs(brand) });
}

export async function POST(req: Request) {
  // CSRF — state-changing (creates and persists an edit spec).
  const blocked = requireCockpitRequest(req);
  if (blocked) return blocked;

  const brand = brandFromParam(new URL(req.url).searchParams.get("brand"));
  let body: Record<string, unknown>;
  try {
    body = (await req.json()) as Record<string, unknown>;
  } catch {
    return NextResponse.json({ ok: false, error: "bad json" }, { status: 400 });
  }

  const transcript = String(body.transcript ?? "").slice(0, MAX_TRANSCRIPT);
  const episode_label = String(body.episode_label ?? "").slice(0, 200).trim();
  if (!transcript.trim()) {
    return NextResponse.json({ ok: false, error: "need a transcript" }, { status: 400 });
  }
  if (!episode_label) {
    return NextResponse.json({ ok: false, error: "need an episode_label" }, { status: 400 });
  }

  const [profile, hooks] = await Promise.all([getProfile(brand), listHooks(brand)]);
  const style_profile: SpecProfileInput | undefined = profile
    ? {
        tone: profile.tone,
        pacing: profile.pacing,
        caption_style: profile.caption_style,
        hook_patterns: profile.hook_patterns,
        dos_donts: profile.dos_donts,
      }
    : undefined;
  const hook_library: SpecHookInput[] = hooks.map((h) => ({
    id: h.id,
    hook_text: h.hook_text,
    pattern: h.pattern,
    score: h.score,
    why_it_works: h.why_it_works,
  }));

  const built = buildSpec({ transcript, episode_label, style_profile, hook_library });
  if (built.segments_count === 0) {
    return NextResponse.json(
      { ok: false, error: "transcript produced no usable segments - check the SRT/VTT format" },
      { status: 400 },
    );
  }

  const ts = nowIso();
  const spec: StudioSpec = {
    id: newId(),
    brand,
    episode_label,
    transcript_ref_id: body.transcript_ref_id ? String(body.transcript_ref_id) : null,
    transcript_text: transcript,
    edl: built.edl,
    caption_srt: built.caption_srt,
    caption_styled: built.caption_styled,
    title_options: built.title_options,
    platform_variants: built.platform_variants,
    thumbnail_brief: built.thumbnail_brief,
    status: "draft",
    mode: built.mode,
    queued_reel_id: null,
    created_at: ts,
    updated_at: ts,
  };
  await addSpec(brand, spec);
  return NextResponse.json({ ok: true, spec, segments_count: built.segments_count });
}

/** PATCH — status transitions only (draft -> ready -> archived). */
export async function PATCH(req: Request) {
  // CSRF — state-changing (mutates spec status/content, incl. promotion to `ready`).
  const blocked = requireCockpitRequest(req);
  if (blocked) return blocked;

  const brand = brandFromParam(new URL(req.url).searchParams.get("brand"));
  let body: Record<string, unknown>;
  try {
    body = (await req.json()) as Record<string, unknown>;
  } catch {
    return NextResponse.json({ ok: false, error: "bad json" }, { status: 400 });
  }
  const id = String(body.id ?? "");
  const status = String(body.status ?? "");
  const allowed: SpecStatus[] = ["draft", "ready", "archived"];
  if (!id) return NextResponse.json({ ok: false, error: "need id" }, { status: 400 });
  if (!(allowed as string[]).includes(status)) {
    return NextResponse.json({ ok: false, error: "bad status" }, { status: 400 });
  }
  const updated = await updateSpec(brand, id, { status: status as SpecStatus });
  if (!updated) return NextResponse.json({ ok: false, error: "not found" }, { status: 404 });
  return NextResponse.json({ ok: true, spec: updated });
}
