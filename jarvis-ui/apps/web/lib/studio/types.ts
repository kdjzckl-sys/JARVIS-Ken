/**
 * Studio types — Kenneth's content-intelligence + edit-spec engine.
 *
 * Ported from the wow-cockpit podcast-studio engine (branch feat/podcast-studio)
 * per Kenneth's 2026-07-28 redirect: build the video/edit surface for HIS brands
 * instead of WOW's. The compute libs (spec/hooks/profile/ingest/safeFetch) came
 * over verbatim — they were already pure and framework-free. Only this file and
 * the store changed: the WOW version was Supabase-backed and scoped rows by
 * `user_id`; here everything is scoped by BRAND and persisted as flat JSON in
 * the vault, matching how the rest of jarvis-ui stores state.
 */

/** Kenneth's two content brands. The studio keeps a separate corpus per brand —
 *  Alt. Ego and Auctus have different audiences, voices and reference sets, and
 *  blending their style profiles would produce mush. */
export type Brand = "altego" | "auctus";

export const BRANDS: Brand[] = ["altego", "auctus"];

export const BRAND_LABELS: Record<Brand, string> = {
  altego: "Alt. Ego",
  auctus: "Auctus",
};

export function isBrand(v: unknown): v is Brand {
  return v === "altego" || v === "auctus";
}

/** "own" = Kenneth's own posts (what the style profile is derived FROM).
 *  "competitor" = reference material studied for hooks/formats. */
export type StudioSource = "own" | "competitor";

export type HookPattern = "question" | "stat" | "contrarian" | "story" | "open_loop";

export type SpecStatus = "draft" | "ready" | "queued" | "archived";

/** "heuristic" = deterministic, no model key needed. "model" = LLM-upgraded.
 *  A key improves quality; it never gates the engine. */
export type ProfileMode = "heuristic" | "model";

export interface StudioReference {
  id: string;
  brand: Brand;
  source: StudioSource;
  platform: string;
  url: string | null;
  handle: string | null;
  title: string | null;
  content: string | null;
  metrics: Record<string, unknown> | null;
  tags: string[] | null;
  created_at: string;
  updated_at: string;
}

export interface StudioStyleProfile {
  brand: Brand;
  tone: string | null;
  pacing: string | null;
  caption_style: string | null;
  hook_patterns: Record<string, unknown> | null;
  dos_donts: { dos: string[]; donts: string[] } | null;
  mode: ProfileMode;
  updated_at: string;
}

export interface StudioHook {
  id: string;
  brand: Brand;
  source_ref_id: string | null;
  hook_text: string;
  pattern: HookPattern;
  score: number | null;
  why_it_works: string | null;
  created_at: string;
  updated_at: string;
}

export interface ClipPick {
  in_ts: string;
  out_ts: string;
  rationale: string;
  hook_id: string | null;
}

export interface PlatformVariantSpec {
  platform: "ig_reel" | "yt_short" | "tiktok";
  aspect: string;
  max_duration_s: number;
  clip_picks: ClipPick[];
}

export interface TitleOption {
  text: string;
  hook_id: string | null;
}

export interface StudioSpec {
  id: string;
  brand: Brand;
  episode_label: string;
  transcript_ref_id: string | null;
  transcript_text: string | null;
  edl: ClipPick[] | null;
  caption_srt: string | null;
  caption_styled: Record<string, unknown> | null;
  title_options: TitleOption[] | null;
  platform_variants: PlatformVariantSpec[] | null;
  thumbnail_brief: string | null;
  status: SpecStatus;
  mode: ProfileMode;
  /** Reel-queue id once this spec has been pushed to the Remotion render queue. */
  queued_reel_id: string | null;
  created_at: string;
  updated_at: string;
}
