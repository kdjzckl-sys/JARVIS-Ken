import type { CSSProperties } from "react";

/**
 * The OS display face. Bahnschrift is Windows' own DIN variable font -- already
 * on the box, so no network fetch, and its condensed width reads like signage.
 * Falls back to a condensed system sans elsewhere (phone over Tailscale).
 */
export const osFace: CSSProperties = {
  fontFamily: '"Bahnschrift", "DIN Alternate", "Arial Narrow", ui-sans-serif, sans-serif',
  fontStretch: "condensed",
  fontWeight: 600,
  letterSpacing: "-0.01em",
};

export function pct(x: number): string {
  if (!Number.isFinite(x)) return "–";
  const p = x * 100;
  return p > 0 && p < 1 ? "<1%" : `${Math.round(p)}%`;
}
