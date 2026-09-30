"use client";

import dynamic from "next/dynamic";

/**
 * Client-only, code-split wrapper around OrbStage.
 *
 * OrbStage pulls in the heavy 3D + speech stack (Three.js / @react-three/fiber
 * via Orb, onnxruntime-web + VAD via useVoiceCapture). Statically importing it
 * forced that whole bundle onto the home route's critical path. Loading it via
 * next/dynamic with ssr:false splits it into its own chunk that streams in after
 * first paint — the HUD frame, rails, and command box render immediately while
 * the orb fades in a beat later. ssr:false is why this lives in a "use client"
 * wrapper (a Server Component can't pass ssr:false to dynamic()).
 *
 * The placeholder reserves the same centered footprint so nothing reflows when
 * the real orb mounts.
 */
const OrbStage = dynamic(
  () => import("./OrbStage").then((m) => m.OrbStage),
  {
    ssr: false,
    loading: () => (
      <div
        aria-hidden
        className="h-64 w-64 rounded-full"
        style={{
          background:
            "radial-gradient(circle, rgba(232,179,74,0.18) 0%, rgba(232,179,74,0.04) 45%, transparent 70%)",
        }}
      />
    ),
  },
);

/** `color` tints the core (OS bridges); omitted on home, which stays gold. */
export function OrbStageLazy({ color }: { color?: string } = {}) {
  return <OrbStage color={color} />;
}
