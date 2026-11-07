import { FontLoader, type Font, type FontData } from "three/examples/jsm/loaders/FontLoader.js";
import helvetikerBold from "./fonts/helvetiker_bold.typeface.json";

/**
 * The one display face for extruded 3D text: Helvetiker Bold (MgOpen Moderna), typeface JSON copied from
 * three.js r183 examples/fonts (license in fonts/LICENSE-MgOpen.txt). Bundled into the JS by webpack:
 * nothing is fetched at render time, so a render never depends on the network.
 */
let cached: Font | null = null;
export const displayFont = (): Font => (cached ??= new FontLoader().parse(helvetikerBold as unknown as FontData));

const SUBST: Record<string, string> = {
  "‘": "'", "’": "'", "“": '"', "”": '"', "–": "-", "—": "-",
  "…": "...", " ": " ", "−": "-", "×": "x", "→": "->",
};

/** Replace characters the face has no glyph for, so TextGeometry never silently drops a character. */
export const sanitize = (s: string) => {
  const g = displayFont().data.glyphs;
  let out = "";
  for (const ch of s.replace(/\s+/g, " ").trim()) {
    if (g[ch]) out += ch;
    else if (SUBST[ch]) out += SUBST[ch];
    else if (/\s/.test(ch)) out += " ";
    // anything else (emoji, CJK) has no outline in this face: dropped rather than drawn as a box
  }
  return out;
};

/** Advance width of a single line at TextGeometry size `size` (same math as Font.generateShapes). */
export const lineWidth = (line: string, size: number) => {
  const d = displayFont().data;
  let w = 0;
  for (const ch of line) w += d.glyphs[ch]?.ha ?? d.glyphs["?"]?.ha ?? 0;
  return (w * size) / d.resolution;
};

/** Cap height of the face per unit of TextGeometry size, read from the 'H' outline. */
let capPerSize: number | null = null;
export const capHeightPerSize = () => {
  if (capPerSize !== null) return capPerSize;
  const d = displayFont().data;
  const o = d.glyphs.H?.o ?? "";
  const tok = o.split(" ").filter(Boolean);
  let yMax = 0;
  for (let i = 0; i < tok.length; ) {
    const c = tok[i++];
    const pairs = c === "m" || c === "l" ? 1 : c === "q" ? 2 : c === "b" ? 3 : 0;
    for (let p = 0; p < pairs; p++) {
      const y = Number(tok[i + 1]);
      if (Number.isFinite(y)) yMax = Math.max(yMax, y);
      i += 2;
    }
  }
  capPerSize = (yMax || 0.72 * d.resolution) / d.resolution;
  return capPerSize;
};

/** TextGeometry size that gives a cap height of capPx pixels. */
export const sizeForCap = (capPx: number) => capPx / capHeightPerSize();

/**
 * Greedy word wrap at a cap height, shrinking the type until it fits maxWidth in at most maxLines lines.
 * Returns the lines and the TextGeometry size actually used.
 */
export const wrapText = (text: string, capPx: number, maxWidth: number, maxLines: number, minCapPx = capPx * 0.45) => {
  const clean = sanitize(text);
  const words = clean.split(" ").filter(Boolean);
  let cap = capPx;
  for (let guard = 0; guard < 24; guard++) {
    const size = sizeForCap(cap);
    const lines: string[] = [];
    let cur = "";
    for (const w of words) {
      const next = cur ? `${cur} ${w}` : w;
      if (cur && lineWidth(next, size) > maxWidth) {
        lines.push(cur);
        cur = w;
      } else cur = next;
    }
    if (cur) lines.push(cur);
    const widest = Math.max(0, ...lines.map((l) => lineWidth(l, size)));
    if ((lines.length <= maxLines && widest <= maxWidth) || cap <= minCapPx) return { lines: lines.length ? lines : [""], size, cap };
    cap = Math.max(minCapPx, cap * 0.92);
  }
  const size = sizeForCap(cap);
  return { lines: words.length ? [clean] : [""], size, cap };
};
