/**
 * Cinematic Minimal: no corner brackets. A single soft vignette darkens the
 * edges for depth, so content sits forward on a clean near-black field. Purely
 * decorative, behind all content, non-interactive.
 */
export function HudFrame() {
  return (
    <div
      aria-hidden
      className="pointer-events-none absolute inset-0 z-0"
      style={{
        background:
          "radial-gradient(125% 125% at 50% 38%, transparent 56%, rgba(0,0,0,0.55) 100%)",
      }}
    />
  );
}
