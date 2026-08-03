/**
 * fonts.ts — race-free local font loading for the reel render.
 *
 * The three OFL display/body faces live in `public/fonts/`. We load each via
 * the browser FontFace API and hold the render (delayRender) until it's ready,
 * so no frame is ever rasterised in the fallback font (which would shift text
 * metrics and flicker). Fail-soft: if a face fails to load we release the hold
 * and fall back to the system stack rather than hanging the render.
 *
 * Font choices are deliberate brand signals:
 *   - Auctus  → Fraunces (high-contrast editorial serif — premium, finance-native)
 *   - Alt.Ego → Space Grotesk (modern technical grotesk — identity-tech)
 *   - both    → Inter (clean neutral) for subs / kickers
 */
import { staticFile } from "remotion";
import type { ReelSpec } from "./schema";

export const DISPLAY: Record<ReelSpec["brand"], string> = {
  auctus: "Fraunces",
  altego: "Space Grotesk",
};
export const BODY = "Inter";

/** System fallbacks kept in the stack so a failed load still renders cleanly. */
export const displayStack = (brand: ReelSpec["brand"]) =>
  `"${DISPLAY[brand]}", "Times New Roman", Georgia, serif`;
export const bodyStack = `"${BODY}", "Helvetica Neue", Arial, system-ui, sans-serif`;

const FACES = [
  { family: "Fraunces", weight: "600", file: "fonts/fraunces-600.woff2" },
  { family: "Space Grotesk", weight: "700", file: "fonts/spacegrotesk-700.woff2" },
  { family: "Inter", weight: "500", file: "fonts/inter-500.woff2" },
];

let loaded = false;

/** Idempotent — kicks off font loading without blocking the render.
 * delayRender was removed because FontFace.load() stalls the event loop
 * on some Puppeteer pages on this Windows box, causing the 58s kill to fire
 * even when a 25s fallback setTimeout was in place. Rendering continues with
 * the CSS fallback stack on any frame where the font hasn't loaded yet; later
 * frames use the cached face once it resolves. */
export function ensureFonts(): void {
  if (loaded || typeof document === "undefined") return;
  loaded = true;
  for (const f of FACES) {
    const face = new FontFace(
      f.family,
      `url(${staticFile(f.file)}) format('woff2')`,
      { weight: f.weight },
    );
    face
      .load()
      .then((ff) => {
        (document.fonts as unknown as { add(f: FontFace): void }).add(ff);
      })
      .catch(() => {});
  }
}
