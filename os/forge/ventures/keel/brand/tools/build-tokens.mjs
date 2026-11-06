// Keel brand tokens: one source (tokens.json), three outputs.
//   1. tokens.json  $extensions.keel.{hex,contrast} written back (hex fallback + measured WCAG ratios)
//   2. tokens.css   custom properties, light + dark, hex first and OKLCH under @supports
//   3. brand-kit.html  the same CSS injected between the @tokens markers, so the review page is the shipped tokens
// Node built-ins only. Run from anywhere: node os/forge/ventures/keel/brand/tools/build-tokens.mjs [--check]
// --check: write nothing, exit 1 if any pair fails or any color is out of sRGB gamut.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const SRC = path.join(ROOT, "tokens.json");
const CSS = path.join(ROOT, "tokens.css");
const KIT = path.join(ROOT, "brand-kit.html");
const CHECK = process.argv.includes("--check");

// ---------------------------------------------------------------- color math (OKLCH -> sRGB, WCAG 2.x)
function parseOklch(s) {
  const m = /^oklch\(\s*([\d.]+)\s+([\d.]+)\s+([\d.]+)\s*(?:\/\s*([\d.]+))?\)$/.exec(s.trim());
  if (!m) throw new Error(`not an oklch() color: ${s}`);
  return { L: +m[1], C: +m[2], h: +m[3], a: m[4] === undefined ? 1 : +m[4] };
}
function oklchToLinear({ L, C, h }) {
  const a = C * Math.cos((h * Math.PI) / 180);
  const b = C * Math.sin((h * Math.PI) / 180);
  const l = (L + 0.3963377774 * a + 0.2158037573 * b) ** 3;
  const m = (L - 0.1055613458 * a - 0.0638541728 * b) ** 3;
  const s = (L - 0.0894841775 * a - 1.291485548 * b) ** 3;
  return [
    4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
    -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
    -0.0041960863 * l - 0.7034186147 * m + 1.707614701 * s,
  ];
}
const encode = (x) => (x <= 0.0031308 ? 12.92 * x : 1.055 * Math.pow(x, 1 / 2.4) - 0.055);
const decode = (x) => (x <= 0.04045 ? x / 12.92 : Math.pow((x + 0.055) / 1.055, 2.4));
const clamp01 = (x) => Math.min(1, Math.max(0, x));
function toHex(lin) {
  return "#" + lin.map((x) => Math.round(clamp01(encode(x)) * 255).toString(16).padStart(2, "0")).join("");
}
// Contrast is measured on the hex that actually ships as the fallback (8-bit, gamut-clamped),
// so the stated ratio holds on browsers that never parse oklch().
function hexLum(hex) {
  const [r, g, b] = [1, 3, 5].map((i) => decode(parseInt(hex.slice(i, i + 2), 16) / 255));
  return 0.2126 * r + 0.7152 * g + 0.0722 * b;
}
const ratio = (a, b) => {
  const [hi, lo] = [hexLum(a) + 0.05, hexLum(b) + 0.05].sort((x, y) => y - x);
  return hi / lo;
};

// ---------------------------------------------------------------- read
const tokens = JSON.parse(fs.readFileSync(SRC, "utf8"));
const THEMES = ["light", "dark"];
const problems = [];
const hex = {};
for (const t of THEMES) {
  hex[t] = {};
  for (const [name, tok] of Object.entries(tokens.color[t])) {
    if (name.startsWith("$")) continue;
    const lin = oklchToLinear(parseOklch(tok.$value));
    if (lin.some((x) => x < -0.0015 || x > 1.0015)) problems.push(`${t}.${name} ${tok.$value} is outside sRGB`);
    hex[t][name] = toHex(lin);
    tok.$extensions = { keel: { hex: hex[t][name] } };
  }
}
const contrast = {};
for (const t of THEMES) {
  contrast[t] = tokens.contrast.pairs.map(([fg, bg, min]) => {
    if (!hex[t][fg] || !hex[t][bg]) throw new Error(`unknown token in pair ${fg}/${bg}`);
    const r = Math.floor(ratio(hex[t][fg], hex[t][bg]) * 100) / 100; // floor: never round a fail into a pass
    if (r < min) problems.push(`${t}: ${fg} on ${bg} = ${r} < ${min}`);
    const grade = min < 4.5 ? (r >= min ? "AA non-text" : "FAIL") : r >= 7 ? "AAA" : r >= 4.5 ? "AA" : "FAIL";
    return [fg, bg, r, min, grade];
  });
}
tokens.contrast.$extensions = { keel: { measured: new Date().toISOString().slice(0, 10), results: contrast } };

// ---------------------------------------------------------------- css
const px = (n) => `${n}px`;
const bez = (v) => `cubic-bezier(${v.join(", ")})`;
function colorBlock(t, useOklch) {
  return Object.entries(tokens.color[t])
    .filter(([n]) => !n.startsWith("$"))
    .map(([n, tok]) => `  --k-${n}: ${useOklch ? tok.$value : hex[t][n]};`)
    .join("\n");
}
function elevBlock(t) {
  return Object.entries(tokens.elevation[t]).map(([k, v]) => `  --k-elev-${k}: ${v};`).join("\n");
}
const typeVars = Object.entries(tokens.type)
  .filter(([n]) => !n.startsWith("$"))
  .map(([n, s]) =>
    [
      `  --k-text-${n}: ${px(s.size)};`,
      `  --k-leading-${n}: ${s.lineHeight};`,
      `  --k-weight-${n}: ${s.weight};`,
      `  --k-tracking-${n}: ${s.tracking}em;`,
    ].join("\n"),
  )
  .join("\n");
const spaceVars = Object.entries(tokens.space).filter(([n]) => !n.startsWith("$")).map(([n, v]) => `  --k-space-${n}: ${v};`).join("\n");
const radiusVars = Object.entries(tokens.radius).filter(([n]) => !n.startsWith("$")).map(([n, v]) => `  --k-radius-${n}: ${v};`).join("\n");
const durVars = Object.entries(tokens.motion.duration).map(([n, v]) => `  --k-dur-${n}: ${v.$value};`).join("\n");
const easeVars = Object.entries(tokens.motion.easing).map(([n, v]) => `  --k-ease-${n}: ${bez(v.$value)};`).join("\n");
const family = (arr) => arr.map((f) => (/[\s]/.test(f) ? `"${f}"` : f)).join(", ");

const css = `/* Keel brand tokens v1. GENERATED from tokens.json by tools/build-tokens.mjs. Do not hand-edit. */
/* Theme: follows the system; data-theme="light" | "dark" on <html> forces one. Dark is Keel's home theme. */
/* Every color ships as an sRGB hex first, then OKLCH where supported (Safari 15.4+, Chrome 111+). */

:root {
  color-scheme: light dark;
  --k-font-sans: ${family(tokens.font.sans.$value)};
  --k-font-serif: ${family(tokens.font.serif.$value)};
${typeVars}
${spaceVars}
  --k-touch: ${tokens.size.touch.$value};
  --k-measure: ${tokens.size.measure.$value};
  --k-content: ${tokens.size.content.$value};
${radiusVars}
${durVars}
${easeVars}
}

/* light (default) */
:root {
${colorBlock("light", false)}
${elevBlock("light")}
}
@supports (color: oklch(0 0 0)) {
  :root {
${colorBlock("light", true).replace(/^ {2}/gm, "    ")}
  }
}

/* dark: system preference unless light is forced, or forced */
@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) {
    color-scheme: dark;
${colorBlock("dark", false).replace(/^ {2}/gm, "    ")}
${elevBlock("dark").replace(/^ {2}/gm, "    ")}
  }
}
:root[data-theme="dark"] {
  color-scheme: dark;
${colorBlock("dark", false)}
${elevBlock("dark")}
}
@supports (color: oklch(0 0 0)) {
  @media (prefers-color-scheme: dark) {
    :root:not([data-theme="light"]) {
${colorBlock("dark", true).replace(/^ {2}/gm, "      ")}
    }
  }
  :root[data-theme="dark"] {
${colorBlock("dark", true).replace(/^ {2}/gm, "    ")}
  }
}
:root[data-theme="light"] { color-scheme: light; }

@media (prefers-reduced-motion: reduce) {
  :root { --k-dur-press: 0ms; --k-dur-state: 0ms; --k-dur-settle: 0ms; --k-dur-tide: 120ms; }
}
`;

// ---------------------------------------------------------------- report
for (const t of THEMES) {
  console.log(`\n${t}`);
  for (const [fg, bg, r, min, grade] of contrast[t]) console.log(`  ${fg.padEnd(12)} on ${bg.padEnd(15)} ${r.toFixed(2).padStart(6)}  (min ${min})  ${grade}`);
}
console.log(problems.length ? `\nPROBLEMS:\n  ${problems.join("\n  ")}` : "\nall pairs pass, all colors in sRGB gamut");
if (CHECK) process.exit(problems.length ? 1 : 0);

// ---------------------------------------------------------------- write
// Short arrays stay on one line so the file stays readable after a rewrite.
const json = JSON.stringify(tokens, null, 2).replace(/\[\s+([^\[\]{}]*?)\s+\]/g, (_, inner) => `[${inner.replace(/\s*\n\s*/g, " ")}]`);
fs.writeFileSync(SRC, json + "\n");
fs.writeFileSync(CSS, css);
// ---------------------------------------------------------------- review-page fragments (static HTML, no JS needed)
const esc = (s) => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
function swatchHtml() {
  // One row per role, both themes side by side, so a reviewer compares the pair rather than two palettes.
  const names = Object.keys(tokens.color.dark).filter((n) => !n.startsWith("$"));
  const rows = names.map((n) => {
    const cell = (t) => {
      const tok = tokens.color[t][n];
      return `<td class="sw-cell"><span class="sw-chip" style="background:${hex[t][n]};background:${tok.$value}"></span><span class="sw-val"><code>${esc(tok.$value)}</code><code>${hex[t][n]}</code></span></td>`;
    };
    return `<tr><th scope="row"><code>--k-${n}</code><span class="sw-desc">${esc(tokens.color.dark[n].$description || "")}</span></th>${cell("dark")}${cell("light")}</tr>`;
  });
  return `<table class="swatches"><caption class="sr-only">Color tokens, dark and light</caption><thead><tr><th scope="col">Role</th><th scope="col">Dark (home)</th><th scope="col">Light</th></tr></thead><tbody>\n${rows.join("\n")}\n</tbody></table>`;
}
function contrastHtml() {
  const rows = tokens.contrast.pairs.map(([fg, bg, min], i) => {
    const d = contrast.dark[i];
    const l = contrast.light[i];
    const cell = (t, r) => `<td><span class="cx-sample" style="color:${hex[t][fg]};background:${hex[t][bg]}">${min < 4.5 ? "&#9632;&#9632;" : "Aa"}</span><b>${r[2].toFixed(2)}</b><span class="cx-grade">${r[4]}</span></td>`;
    return `<tr><th scope="row"><code>${fg}</code> on <code>${bg}</code></th><td>${min}</td>${cell("dark", d)}${cell("light", l)}</tr>`;
  });
  return `<table class="contrast"><caption class="sr-only">Measured WCAG 2.2 contrast ratios</caption><thead><tr><th scope="col">Pair</th><th scope="col">Floor</th><th scope="col">Dark</th><th scope="col">Light</th></tr></thead><tbody>\n${rows.join("\n")}\n</tbody></table>`;
}
function inject(src, start, end, body) {
  const re = new RegExp(`(${start.replace(/[.*+?^${}()|[\]\\/]/g, "\\$&")})[\\s\\S]*?(${end.replace(/[.*+?^${}()|[\]\\/]/g, "\\$&")})`);
  if (!re.test(src)) throw new Error(`brand-kit.html has no ${start} marker`);
  return src.replace(re, (_, a, b) => `${a}\n${body}\n${b}`);
}
if (fs.existsSync(KIT)) {
  let kit = fs.readFileSync(KIT, "utf8");
  kit = inject(kit, "/* @tokens:start */", "/* @tokens:end */", css);
  kit = inject(kit, "<!-- @swatches:start -->", "<!-- @swatches:end -->", swatchHtml());
  kit = inject(kit, "<!-- @contrast:start -->", "<!-- @contrast:end -->", contrastHtml());
  fs.writeFileSync(KIT, kit);
  console.log("injected tokens, swatches and contrast table into brand-kit.html");
}
if (problems.length) process.exit(1);
