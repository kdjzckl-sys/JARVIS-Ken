// Auctus brand-system logo generator.
// Marks are hand-authored geometry; wordmarks are set in OFL fonts (Fraunces, Instrument Sans,
// JetBrains Mono) and converted to outlines by resvg, so every shipped SVG is font-free.
//
// Usage: node gen.mjs [direction...]     e.g. node gen.mjs ledger handoff
// Tools live OUTSIDE the repo: %LOCALAPPDATA%\auctus-brand-tools (pinned @resvg/resvg-js@2.6.2 + static font instances).
import fs from "node:fs";
import path from "node:path";
import { createRequire } from "node:module";
import { fileURLToPath } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
const TOOLS = path.join(process.env.LOCALAPPDATA, "auctus-brand-tools");
const require = createRequire(path.join(TOOLS, "package.json"));
const { Resvg } = require("@resvg/resvg-js");
const FONT_DIR = path.join(TOOLS, "fonts");
const fontFiles = fs.readdirSync(FONT_DIR).filter((f) => /^(Fraunces-Display|Fraunces-Logo|Fraunces-Tile|InstrumentSans|JetBrainsMono)-\d+\.ttf$/.test(f)).map((f) => path.join(FONT_DIR, f));
const FONT_OPTS = { fontFiles, loadSystemFonts: false, defaultFontFamily: "Instrument Sans Static" };
const OUT = path.join(here, "..", "logos");

const C = { ledger: "#0D6F3F", signal: "#16B36A", paper: "#ECE7DA", ink: "#0D0D0B" };
const SCHEMES = {
  dark: { text: C.paper, accent: C.signal, desc: C.signal, tileFg: C.ink }, // for Ink / dark photo backgrounds
  light: { text: C.ink, accent: C.ledger, desc: C.ledger, tileFg: C.paper }, // for Paper / white backgrounds
};
const FONTS = {
  serif: { family: "Fraunces Display", weight: 600 },
  serifMed: { family: "Fraunces Display", weight: 500 },
  serifLogo: { family: "Fraunces Logo", weight: 600 }, // opsz 72: hairlines survive at nav-bar sizes
  serifTile: { family: "Fraunces Tile", weight: 700 }, // opsz 30: survives 16px
  sans: { family: "Instrument Sans Static", weight: 600 },
  sansMed: { family: "Instrument Sans Static", weight: 500 },
  mono: { family: "JetBrains Mono Static", weight: 500 },
};
const r2 = (n) => Math.round(n * 100) / 100;
const esc = (s) => s.replace(/&/g, "&amp;");

// ---------- text measurement (rendered ink bbox at 1000px, relative to the text origin) ----------
const mcache = new Map();
function measure(str, font, lsEm = 0) {
  const key = `${str}|${font.family}|${font.weight}|${lsEm}`;
  if (mcache.has(key)) return mcache.get(key);
  // Canvas must be far wider than any tracked run: innerBBox clips to the canvas.
  const S = 1000, ox = 1000, oy = 1500;
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="${S * 80}" height="3000"><text x="${ox}" y="${oy}" font-family="${font.family}" font-weight="${font.weight}" font-size="${S}" letter-spacing="${lsEm * S}">${esc(str)}</text></svg>`;
  const bb = new Resvg(svg, { font: FONT_OPTS }).innerBBox();
  const m = { x: (bb.x - ox) / S, top: (bb.y - oy) / S, w: bb.width / S, h: bb.height / S };
  mcache.set(key, m);
  return m;
}
const capOf = (font) => -measure("H", font).top; // cap height in em

// A text run placed so its ink box starts at (x, capTop) with the requested cap height.
function textRun(str, font, capH, x, capTop, fill, lsEm = 0) {
  const size = capH / capOf(font);
  const m = measure(str, font, lsEm);
  const tx = x - m.x * size;
  const baseline = capTop + capOf(font) * size;
  return {
    svg: `<text x="${r2(tx)}" y="${r2(baseline)}" font-family="${font.family}" font-weight="${font.weight}" font-size="${r2(size)}" letter-spacing="${r2(lsEm * size)}" fill="${fill}">${esc(str)}</text>`,
    w: m.w * size,
    size,
  };
}
// Track a run so its ink width equals targetW.
function fitTracking(str, font, capH, targetW) {
  const size = capH / capOf(font);
  let ls = 0;
  for (let i = 0; i < 4; i++) {
    const w = measure(str, font, ls).w * size;
    ls += (targetW - w) / size / (str.length - 1);
    ls = Math.round(ls * 10000) / 10000;
  }
  return ls;
}

// ---------- marks (each returns {w, h, body(scheme)} in its own unit box, origin top-left) ----------
const MARKS = {
  // A - the current hex-stack mark, redrawn as straight-edged geometry on a 30-degree roof.
  hexstack: {
    w: 78, h: 107.5,
    body: (s) => {
      const T = (pts) => pts.map(([x, y]) => `${r2(x - 20)} ${r2(y - 20)}`).join(" L ");
      const k = 0.268; // plate slope (15 deg)
      const plate = (yTopRight, th = 12.5) => {
        const yl = yTopRight + 54 * k;
        return `M ${T([[98, yTopRight], [98, yTopRight + th], [44, yl + th], [44, yl]])} Z`;
      };
      const frame = `M ${T([[20, 42.5], [59, 20], [98, 42.5], [98, 63], [44, 63 + 54 * k], [44, 65], [86, 65 - 42 * k], [86, 49.44], [59, 33.86], [32, 49.44], [32, 120], [20, 113.07]])} Z`;
      return `<path fill="${s.accent}" d="${frame} ${plate(75.5)} ${plate(101)}"/>`;
    },
  },
  // B - the routed A: two legs are two systems, the crossbar is the connection Auctus builds.
  routed: {
    w: 72, h: 84,
    body: (s) => {
      const sw = 14;
      const o = sw / 2;
      // arch with squared shoulders (route-like corners), legs flush to the bottom
      const arch = `M ${o} 84 V ${28 + o} Q ${o} ${o} ${28 + o} ${o} H ${72 - 28 - o} Q ${72 - o} ${o} ${72 - o} ${28 + o} V 84`;
      return `<path d="${arch}" fill="none" stroke="${s.text}" stroke-width="${sw}" stroke-linejoin="round"/>` +
        `<rect x="0" y="47" width="72" height="13" fill="${s.accent}"/>` +
        `<circle cx="${72 - o}" cy="53.5" r="11" fill="${s.accent}"/>`;
    },
  },
  // C - the handoff: one operation cut into two halves that meet exactly. 180-degree symmetric.
  handoff: {
    w: 84, h: 84,
    body: (s) => {
      const t = 22, g = 5, W = 84;
      const L1 = `M0 0 H${W} V${t} H${t} V${W - t - g} H0 Z`;
      const L2 = `M${W} ${W} H0 V${W - t} H${W - t} V${t + g} H${W} Z`;
      return `<path fill="${s.text}" d="${L1}"/><path fill="${s.accent}" d="${L2}"/>`;
    },
  },
  // D - the ledger monogram tile: Fraunces A over the stepped ledger rule.
  ledgertile: {
    w: 100, h: 100,
    body: (s) => {
      const fA = FONTS.serifTile;
      const capH = 46;
      const m = measure("A", fA);
      const size = capH / capOf(fA);
      const glyphW = m.w * size;
      const x = 50 - glyphW / 2 - m.x * size;
      const capTop = 18;
      const base = capTop + capH;
      // Rule sits clear of the A's feet; the raised step stays below the baseline.
      const th = 6, stepH = 6.5, ry = base + 7 + stepH + th / 2;
      const rule = `M 21 ${r2(ry)} H 64 V ${r2(ry - stepH)} H 79`;
      return `<rect width="100" height="100" rx="12" fill="${s.accent}"/>` +
        `<text x="${r2(x)}" y="${r2(base)}" font-family="${fA.family}" font-weight="${fA.weight}" font-size="${r2(size)}" fill="${s.tileFg}">A</text>` +
        `<path d="${rule}" fill="none" stroke="${s.tileFg}" stroke-width="${th}" stroke-linejoin="miter" stroke-linecap="butt"/>`;
    },
  },
};

// ---------- the stepped ledger rule (direction D) ----------
function ledgerRule(x0, x1, y, th, stepH, color) {
  const xs = x0 + (x1 - x0) * 0.86;
  return `<path d="M ${r2(x0)} ${r2(y)} H ${r2(xs)} V ${r2(y - stepH)} H ${r2(x1)}" fill="none" stroke="${color}" stroke-width="${r2(th)}" stroke-linejoin="miter" stroke-linecap="butt"/>`;
}

// ---------- direction definitions ----------
const DIRS = {
  hexstack: { label: "A - Hex Stack (current, refined)", mark: "hexstack", word: { str: "Auctus", font: FONTS.serif, ls: -0.01 }, desc: { str: "SYSTEMS & OPS", font: FONTS.sans } },
  routed: { label: "B - Routed A", mark: "routed", word: { str: "AUCTUS", font: FONTS.sans, ls: 0.06 }, desc: { str: "SYSTEMS & OPS", font: FONTS.mono, ls: 0.14, cap: 0.3 } },
  handoff: { label: "C - Handoff", mark: "handoff", word: { str: "Auctus", font: FONTS.sans, ls: -0.025 }, desc: { str: "SYSTEMS & OPS", font: FONTS.sansMed } },
  ledger: { label: "D - Ledger (wordmark-led)", mark: "ledgertile", word: { str: "Auctus", font: FONTS.serifLogo, ls: -0.012 }, desc: { str: "SYSTEMS & OPS", font: FONTS.sans }, rule: true },
};

// Text block: word over (optional rule) over (optional) descriptor. Returns {svg, w, h}.
function textBlock(dir, s, capW, { withDesc = true, withRule = !!dir.rule, align = "left", width = null } = {}) {
  const parts = [];
  const wordM = measure(dir.word.str, dir.word.font, dir.word.ls);
  const wordW = wordM.w * (capW / capOf(dir.word.font));
  const blockW = width ?? wordW;
  const wx = align === "center" ? (blockW - wordW) / 2 : 0;
  parts.push(textRun(dir.word.str, dir.word.font, capW, wx, 0, s.text, dir.word.ls).svg);
  let y = capW;
  if (withRule) {
    const th = capW * 0.075, stepH = capW * 0.17;
    const ry = y + capW * 0.3;
    parts.push(ledgerRule(wx, wx + wordW, ry, th, stepH, s.accent));
    y = ry + th / 2;
  }
  if (withDesc) {
    const capD = capW * (dir.desc.cap ?? (dir.rule ? 0.25 : 0.26));
    const gap = dir.rule ? capW * 0.26 : capW * 0.3;
    // Tracked to the wordmark's width unless the direction fixes its own tracking.
    const ls = dir.desc.ls ?? fitTracking(dir.desc.str, dir.desc.font, capD, wordW);
    const dW = measure(dir.desc.str, dir.desc.font, ls).w * (capD / capOf(dir.desc.font));
    const dx = align === "center" ? (blockW - dW) / 2 : wx;
    parts.push(textRun(dir.desc.str, dir.desc.font, capD, dx, y + gap, s.desc, ls).svg);
    y = y + gap + capD;
  }
  return { svg: parts.join(""), w: blockW, h: y };
}

function lockup(dirKey, kind, schemeKey) {
  const dir = DIRS[dirKey];
  const s = SCHEMES[schemeKey];
  const mk = MARKS[dir.mark];
  const M = 100; // mark height in lockup units
  const ms = M / mk.h;
  const markSvg = (x, y, scale) => `<g transform="translate(${r2(x)} ${r2(y)}) scale(${r2(scale)})">${mk.body(s)}</g>`;
  let body = "", W = 0, H = 0;

  if (kind === "submark") {
    body = mk.body(s);
    W = mk.w; H = mk.h;
  } else if (dirKey === "ledger" && kind === "primary") {
    const tb = textBlock(dir, s, 60);
    body = tb.svg; W = tb.w; H = tb.h;
  } else if (dirKey === "ledger" && kind === "simplified") {
    const tb = textBlock(dir, s, 60, { withDesc: false });
    body = tb.svg; W = tb.w; H = tb.h;
  } else if (kind === "primary" || kind === "simplified") {
    const withDesc = kind === "primary";
    const capW = withDesc ? M * 0.44 : M * 0.5;
    const tb = textBlock(dir, s, capW, { withDesc, withRule: dirKey === "ledger" });
    const gap = M * 0.3;
    const mw = mk.w * ms;
    const ty = (M - tb.h) / 2;
    body = markSvg(0, 0, ms) + `<g transform="translate(${r2(mw + gap)} ${r2(ty)})">${tb.svg}</g>`;
    W = mw + gap + tb.w; H = M;
  } else if (kind === "secondary") {
    const capW = M * 0.36;
    const tb0 = textBlock(dir, s, capW, { withRule: dirKey === "ledger" });
    const mw = mk.w * ms;
    W = Math.max(mw, tb0.w);
    const tb = textBlock(dir, s, capW, { withRule: dirKey === "ledger", align: "center", width: W });
    const gap = M * 0.32;
    body = markSvg((W - mw) / 2, 0, ms) + `<g transform="translate(0 ${r2(M + gap)})">${tb.svg}</g>`;
    H = M + gap + tb.h;
  }
  const pad = kind === "submark" ? 0 : 6;
  const vbW = r2(W + pad * 2), vbH = r2(H + pad * 2);
  const raw = `<svg xmlns="http://www.w3.org/2000/svg" width="${vbW}" height="${vbH}" viewBox="0 0 ${vbW} ${vbH}"><g transform="translate(${pad} ${pad})">${body}</g></svg>`;
  return { raw, W: vbW, H: vbH };
}

function outline(raw, label) {
  const out = new Resvg(raw, { font: FONT_OPTS }).toString();
  const clean = out.replace(/\n\s*/g, "").replace(/<defs\/>/, "");
  return clean.replace("<svg ", `<svg role="img" aria-label="${esc(label)}" `);
}

const KINDS = ["primary", "secondary", "simplified", "submark"];
const want = process.argv.slice(2);
const dirs = want.length ? want : Object.keys(DIRS);
const manifest = fs.existsSync(path.join(OUT, "manifest.json")) ? JSON.parse(fs.readFileSync(path.join(OUT, "manifest.json"), "utf8")) : {};
for (const d of dirs) {
  const dd = path.join(OUT, d);
  fs.mkdirSync(path.join(dd, "svg"), { recursive: true });
  fs.mkdirSync(path.join(dd, "png"), { recursive: true });
  manifest[d] = { label: DIRS[d].label, files: {} };
  for (const kind of KINDS) {
    for (const scheme of Object.keys(SCHEMES)) {
      const { raw, W, H } = lockup(d, kind, scheme);
      const svg = outline(raw, `Auctus Systems & Ops - ${DIRS[d].label} - ${kind} (${scheme} backgrounds)`);
      const base = `auctus-${d}-${kind}-on-${scheme}`;
      fs.writeFileSync(path.join(dd, "svg", base + ".svg"), svg);
      const pngW = kind === "submark" ? 1024 : 1600;
      const png = new Resvg(svg, { fitTo: { mode: "width", value: pngW }, font: FONT_OPTS }).render().asPng();
      fs.writeFileSync(path.join(dd, "png", base + ".png"), png);
      manifest[d].files[`${kind}-${scheme}`] = { svg: `logos/${d}/svg/${base}.svg`, png: `logos/${d}/png/${base}.png`, w: W, h: H };
      console.log(d, kind, scheme, W + "x" + H);
    }
  }
}
// ---------- profile avatars (LinkedIn / IG): sub-mark centred on Ink, safe inside a circle crop ----------
for (const d of dirs) {
  const mk = MARKS[DIRS[d].mark];
  const S = 1080, box = d === "ledger" ? S * 0.62 : S * 0.5;
  const sc = box / Math.max(mk.w, mk.h);
  const x = (S - mk.w * sc) / 2, y = (S - mk.h * sc) / 2;
  const raw = `<svg xmlns="http://www.w3.org/2000/svg" width="${S}" height="${S}" viewBox="0 0 ${S} ${S}"><rect width="${S}" height="${S}" fill="${C.ink}"/><g transform="translate(${r2(x)} ${r2(y)}) scale(${r2(sc)})">${mk.body(SCHEMES.dark)}</g></svg>`;
  const f = path.join(OUT, d, "png", `auctus-${d}-avatar-1080.png`);
  fs.writeFileSync(f, new Resvg(raw, { font: FONT_OPTS }).render().asPng());
  manifest[d].files.avatar = { png: `logos/${d}/png/auctus-${d}-avatar-1080.png` };
}
fs.writeFileSync(path.join(OUT, "manifest.json"), JSON.stringify(manifest, null, 2));

// ---------- end-card parts for the logo animation (direction D, the recommendation) ----------
// Each piece is outlined separately so the animation can drive it on its own layer.
if (dirs.includes("ledger")) {
  const dir = DIRS.ledger, s = SCHEMES.dark;
  const capW = 60;
  const word = textRun(dir.word.str, dir.word.font, capW, 0, 0, s.text, dir.word.ls);
  const wordW = word.w;
  const th = capW * 0.075, stepH = capW * 0.17, ry = capW + capW * 0.3;
  const xs = wordW * 0.86;
  const ruleD = `M 0 ${r2(ry)} H ${r2(xs)} V ${r2(ry - stepH)} H ${r2(wordW)}`;
  const ruleLen = r2(xs + stepH + (wordW - xs));
  const capD = capW * 0.25, descTop = ry + th / 2 + capW * 0.26;
  const ls = fitTracking(dir.desc.str, dir.desc.font, capD, wordW);
  const desc = textRun(dir.desc.str, dir.desc.font, capD, 0, descTop, s.desc, ls);
  const urlCap = capD * 0.82, urlStr = "auctussystemsops.com";
  const urlW = measure(urlStr, FONTS.mono, 0.02).w * (urlCap / capOf(FONTS.mono));
  const urlTop = descTop + capD + capW * 0.95;
  const url = textRun(urlStr, FONTS.mono, urlCap, (wordW - urlW) / 2, urlTop, s.text, 0.02);
  const vbH = urlTop + urlCap;
  const innerOf = (frag) => {
    const out = new Resvg(`<svg xmlns="http://www.w3.org/2000/svg" width="${r2(wordW)}" height="${r2(vbH + 20)}" viewBox="0 -10 ${r2(wordW)} ${r2(vbH + 20)}">${frag}</svg>`, { font: FONT_OPTS }).toString();
    return out.replace(/^[\s\S]*?<svg[^>]*>/, "").replace(/<\/svg>\s*$/, "").replace(/\n\s*/g, "").replace(/<defs\/>/, "");
  };
  const parts = { w: r2(wordW), h: r2(vbH), ruleY: r2(ry), ruleD, ruleLen, ruleW: r2(th), ruleColor: s.accent, word: innerOf(word.svg), desc: innerOf(desc.svg), url: innerOf(url.svg) };
  fs.mkdirSync(path.join(here, "..", "animation"), { recursive: true });
  fs.writeFileSync(path.join(OUT, "ledger", "endcard-parts.json"), JSON.stringify(parts));

  // Standalone animated SVG: 9:16 reel end card. Open in a browser to watch it play.
  const F = { w: 1080, h: 1920 };
  const sc = (F.w * 0.6) / parts.w;
  const ox = (F.w - parts.w * sc) / 2, oy = F.h * 0.44 - (parts.ruleY * sc);
  const clipTop = -40;
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="${F.w}" height="${F.h}" viewBox="0 0 ${F.w} ${F.h}" role="img" aria-label="Auctus end card animation">
<style>
.rule{stroke-dasharray:${parts.ruleLen};stroke-dashoffset:${parts.ruleLen};animation:draw .85s cubic-bezier(.65,0,.35,1) .2s forwards}
.word{opacity:0;transform:translateY(${r2(capW * 0.5)}px);animation:rise .75s cubic-bezier(.2,.7,.2,1) .6s forwards}
.desc{opacity:0;animation:fade .55s ease-out 1.2s forwards}
.url{opacity:0;animation:fade .45s ease-out 1.9s forwards}
@keyframes draw{to{stroke-dashoffset:0}}
@keyframes rise{to{opacity:1;transform:translateY(0)}}
@keyframes fade{to{opacity:1}}
@media (prefers-reduced-motion:reduce){.rule,.word,.desc,.url{animation:none;opacity:1;transform:none;stroke-dashoffset:0}}
</style>
<rect width="${F.w}" height="${F.h}" fill="${C.ink}"/>
<g transform="translate(${r2(ox)} ${r2(oy)}) scale(${r2(sc)})">
<clipPath id="above-rule"><rect x="-20" y="${clipTop}" width="${r2(parts.w + 40)}" height="${r2(parts.ruleY - parts.ruleW / 2 - clipTop)}"/></clipPath>
<g clip-path="url(#above-rule)"><g class="word">${parts.word}</g></g>
<path class="rule" d="${parts.ruleD}" fill="none" stroke="${parts.ruleColor}" stroke-width="${parts.ruleW}" stroke-linejoin="miter"/>
<g class="desc">${parts.desc}</g>
<g class="url">${parts.url}</g>
</g>
</svg>`;
  fs.writeFileSync(path.join(here, "..", "animation", "endcard-ledger-9x16.svg"), svg);
  // Final-frame still for decks / thumbnails.
  const still = svg.replace(/<style>[\s\S]*?<\/style>/, "");
  fs.writeFileSync(path.join(here, "..", "animation", "endcard-ledger-9x16-final-frame.png"), new Resvg(still, { fitTo: { mode: "width", value: 1080 } }).render().asPng());
  console.log("endcard parts + animated svg written");
}
