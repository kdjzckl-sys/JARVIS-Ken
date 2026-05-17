"use client";

import { useMode } from "../ModeProvider";

/**
 * Big, prominent rotating HUD rings rendered as a fixed backdrop behind the
 * dashboard panels. Theater-only. Multiple concentric rings at different
 * speeds and dash styles for the layered "HUD scope" look.
 *
 * Sits at z-0 with pointer-events: none. Panels render at z-10. The rings
 * never overlap real content — they live in the background of the viewport.
 */
export function HudRings() {
  const { mode } = useMode();
  if (mode !== "theater") return null;

  return (
    <div
      aria-hidden
      className="pointer-events-none fixed inset-0 z-0 grid place-items-center overflow-hidden"
    >
      {/* outer dashed ring, slow rotation */}
      <div
        className="absolute h-[120vmin] w-[120vmin] rounded-full border border-dashed animate-ring-spin"
        style={{ borderColor: "rgba(116, 230, 251, 0.10)" }}
      />
      {/* major ring, reverse rotation, faint solid */}
      <div
        className="absolute h-[88vmin] w-[88vmin] rounded-full border animate-ring-spin-rev"
        style={{
          borderColor: "rgba(116, 230, 251, 0.18)",
          boxShadow: "0 0 60px rgba(116, 230, 251, 0.05) inset",
        }}
      />
      {/* major ring with tick marks via repeating-conic-gradient */}
      <div
        className="absolute h-[88vmin] w-[88vmin] rounded-full animate-ring-spin"
        style={{
          background: `repeating-conic-gradient(
            rgba(116, 230, 251, 0.0) 0deg,
            rgba(116, 230, 251, 0.0) 4.5deg,
            rgba(116, 230, 251, 0.35) 5deg
          )`,
          WebkitMask:
            "radial-gradient(circle, transparent 43.4vmin, black 43.5vmin, black 44vmin, transparent 44.1vmin)",
          mask:
            "radial-gradient(circle, transparent 43.4vmin, black 43.5vmin, black 44vmin, transparent 44.1vmin)",
        }}
      />
      {/* inner dashed ring */}
      <div
        className="absolute h-[60vmin] w-[60vmin] rounded-full border-2 border-dashed animate-ring-spin-rev"
        style={{ borderColor: "rgba(116, 230, 251, 0.13)" }}
      />
      {/* inner solid ring */}
      <div
        className="absolute h-[42vmin] w-[42vmin] rounded-full border animate-ring-spin"
        style={{
          borderColor: "rgba(116, 230, 251, 0.22)",
          boxShadow: "0 0 80px rgba(116, 230, 251, 0.06) inset",
        }}
      />
      {/* compass-cross hairlines */}
      <div
        className="absolute h-[88vmin] w-px"
        style={{ background: "linear-gradient(180deg, transparent, rgba(116, 230, 251, 0.12), transparent)" }}
      />
      <div
        className="absolute h-px w-[88vmin]"
        style={{ background: "linear-gradient(90deg, transparent, rgba(116, 230, 251, 0.12), transparent)" }}
      />
      {/* center reticle dot */}
      <div
        className="absolute h-2 w-2 rounded-full"
        style={{
          background: "rgba(116, 230, 251, 0.9)",
          boxShadow: "0 0 18px rgba(116, 230, 251, 0.8)",
        }}
      />
    </div>
  );
}
