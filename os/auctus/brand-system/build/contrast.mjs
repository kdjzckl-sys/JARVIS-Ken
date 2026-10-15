// WCAG 2.x contrast for every pairing the brand system allows (and the ones it bans).
// Usage: node contrast.mjs   -> prints a table and writes ../palette.json
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
export const PALETTE = {
  ledger: { name: "Ledger Green", role: "Primary", hex: "#0D6F3F" },
  signal: { name: "Signal Green", role: "Accent", hex: "#16B36A" },
  paper: { name: "Paper", role: "Neutral", hex: "#ECE7DA" },
  ink: { name: "Ink", role: "Dark", hex: "#0D0D0B" },
};
const WHITE = "#FFFFFF";

function lum(hex) {
  const n = hex.replace("#", "");
  const c = [0, 2, 4].map((i) => parseInt(n.slice(i, i + 2), 16) / 255).map((v) => (v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4));
  return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2];
}
export function ratio(a, b) {
  const [x, y] = [lum(a), lum(b)].sort((p, q) => q - p);
  return (x + 0.05) / (y + 0.05);
}
const P = PALETTE;
const pairs = [
  ["Paper text on Ink", P.paper.hex, P.ink.hex],
  ["Signal Green on Ink", P.signal.hex, P.ink.hex],
  ["Ink text on Signal Green (CTA button)", P.ink.hex, P.signal.hex],
  ["Ink text on Paper", P.ink.hex, P.paper.hex],
  ["Ledger Green on Paper", P.ledger.hex, P.paper.hex],
  ["Ledger Green on White", P.ledger.hex, WHITE],
  ["Paper text on Ledger Green (button on light)", P.paper.hex, P.ledger.hex],
  ["Ledger Green on Ink", P.ledger.hex, P.ink.hex],
  ["Signal Green on Paper", P.signal.hex, P.paper.hex],
  ["Signal Green on White", P.signal.hex, WHITE],
];
const verdict = (r) => (r >= 7 ? "AAA" : r >= 4.5 ? "AA" : r >= 3 ? "AA-large / graphics only" : "FAIL - do not pair");
const rows = pairs.map(([label, fg, bg]) => {
  const r = ratio(fg, bg);
  return { label, fg, bg, ratio: Math.round(r * 100) / 100, verdict: verdict(r) };
});
for (const r of rows) console.log(`${r.ratio.toFixed(2).padStart(6)}:1  ${r.verdict.padEnd(26)} ${r.label}`);
fs.writeFileSync(path.join(here, "..", "palette.json"), JSON.stringify({ palette: PALETTE, contrast: rows }, null, 2));
