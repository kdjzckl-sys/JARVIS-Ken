import { StudioClient } from "@/components/studio/StudioClient";

export const dynamic = "force-dynamic";

/**
 * /studio — Kenneth's content-intelligence + edit-spec desk.
 *
 * Built 2026-07-28 per his redirect: the video/edit engine that was being built
 * for WOW Brand now serves HIS brands (Alt. Ego + Auctus). Three stages, left to
 * right: build a corpus (references) -> learn from it (profile + hooks) -> turn a
 * transcript into a render-ready edit spec, then hand it to the reel factory.
 *
 * Everything runs with zero API keys — derivation and spec-building are
 * deterministic heuristics. It plans the edit; it does not render or post.
 */
export default function StudioPage() {
  return <StudioClient />;
}
