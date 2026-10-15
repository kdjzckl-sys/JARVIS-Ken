// Builds ../SHEET.html (self-contained: inline SVG, fonts embedded as base64) and
// ../png/end-card-storyboard.png (static frames of the end-card animation, via sharp).
//   node os/altego/brand-system/src/sheet.mjs <path-to-inter-latin.woff2>
// Inter (OFL 1.1) is not on this box; pass the woff2 downloaded from fonts.gstatic.com.
import { createRequire } from 'node:module';
import { readFileSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import * as M from './marks.mjs';

const require = createRequire('C:/Users/lionelke/Downloads/Alt.-Ego-/package.json');
const sharp = require('sharp');
const { C } = M;
const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
const SVG = (n) => readFileSync(join(ROOT, 'svg', `${n}.svg`), 'utf8')
  .replace(/<title>[^<]*<\/title>\s*/, '').replace(/^<svg /, '<svg aria-hidden="true" ');
const b64 = (p) => readFileSync(p).toString('base64');
const FONT_DIR = `${M.BRAND_DIR}/source`;
const interPath = process.argv[2];
const contrast = JSON.parse(readFileSync(join(ROOT, 'src', 'contrast.json'), 'utf8'));

// ---------- end-card geometry (lockup viewBox 205.4 x 218, same as base-1-primary) ----------
const [BODY_D, HEAD_D] = M.MARK_D.split(/(?<=Z)(?=M)/);
const HEAD = { x: 102.71, y: 24.44, r: 8.06 }; // 27.71 + 50*1.5, 6 + 12.29*1.5, 5.37*1.5
const PER = { x: 92.36, y: 189.63, s: 2.43 }; // the wordmark period, centre + size
const WM_NOP = `<path fill="currentColor" transform="translate(9.19 190.84) scale(0.2592)" d="${M.WORD_NO_PERIOD}"/>`;
const WM_PER = `<path fill="currentColor" transform="translate(9.19 190.84) scale(0.2592)" d="${M.WORD_PERIOD}"/>`;
const TAG = `<path class="ae-accent" fill="${C.gold}" transform="translate(19.35 209.87) scale(0.1000)" d="${M.LINE_D}"/>`;

// Static state at time t (seconds) for the storyboard. Mirrors the CSS keyframes below.
const clamp = (v) => Math.max(0, Math.min(1, v));
const ease = (v) => 1 - (1 - v) ** 3;
const seg = (t, a, b) => ease(clamp((t - a) / (b - a)));
function frame(t) {
  const k1 = seg(t, 0, 0.3);               // dot appears at the period
  const k2 = seg(t, 0.3, 0.85);            // dot leaps to the head, square -> circle, gold -> paper
  const k3 = seg(t, 0.7, 1.25);            // body radiates out from the head
  const k4 = seg(t, 1.1, 1.65);            // wordmark wipes in left -> right
  const k5 = seg(t, 1.55, 1.75);           // period lands back in the wordmark
  const k6 = seg(t, 1.6, 2.2);             // tagline rises
  const k7 = seg(t, 2.3, 2.7);             // "Link in bio"
  const size = PER.s + (HEAD.r * 2 - PER.s) * k2;
  const arcY = -60 * Math.sin(Math.PI * k2); // overshoot arc above the straight line
  const cx = PER.x + (HEAD.x - PER.x) * k2;
  const cy = PER.y + (HEAD.y - PER.y) * k2 + arcY * (1 - k2) * 0.6;
  const rx = (size / 2) * k2;
  const mix = (a, b, v) => '#' + [1, 3, 5].map((i) => Math.round(parseInt(a.slice(i, i + 2), 16) * (1 - v) + parseInt(b.slice(i, i + 2), 16) * v).toString(16).padStart(2, '0')).join('');
  const dotFill = mix(C.gold, C.paper, k2);
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="-32 -130 269.4 478.9" width="270" height="480" preserveAspectRatio="xMidYMid meet" color="${C.paper}">
<rect x="-32" y="-130" width="269.4" height="478.9" fill="${C.ink}"/>
<defs><clipPath id="b"><circle cx="${HEAD.x}" cy="${HEAD.y}" r="${(k3 * 150).toFixed(2)}"/></clipPath>
<clipPath id="w"><rect x="0" y="160" width="${(k4 * 205.4).toFixed(2)}" height="40"/></clipPath></defs>
<g clip-path="url(#b)"><path fill="currentColor" transform="translate(27.71 6) scale(1.5)" d="${BODY_D}"/></g>
<g clip-path="url(#w)">${WM_NOP}</g>
<g opacity="${k5.toFixed(2)}">${WM_PER}</g>
<g opacity="${k6.toFixed(2)}" transform="translate(0 ${(4 * (1 - k6)).toFixed(2)})">${TAG}</g>
<rect x="${(cx - size / 2).toFixed(2)}" y="${(cy - size / 2).toFixed(2)}" width="${size.toFixed(2)}" height="${size.toFixed(2)}" rx="${rx.toFixed(2)}" fill="${dotFill}" opacity="${k1.toFixed(2)}"/>
<text x="102.7" y="246" text-anchor="middle" font-family="Arial" font-size="7" letter-spacing="2.2" fill="${C.paper}" opacity="${(k7 * 0.8).toFixed(2)}">LINK IN BIO</text>
</svg>`;
}
const STORY_T = [0.15, 0.55, 0.9, 1.3, 1.9, 3.0];
const tiles = await Promise.all(STORY_T.map((t) => sharp(Buffer.from(frame(t))).png().toBuffer()));
const W = 270 * 6 + 16 * 7, H = 480 + 32 + 40;
const labels = STORY_T.map((t, i) => `<text x="${16 + i * 286}" y="${H - 22}" font-family="Arial" font-size="15" fill="#A9A4BD">t = ${t.toFixed(2)}s  (frame ${Math.round(t * 30)} @30fps)</text>`).join('');
await sharp(Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}"><rect width="100%" height="100%" fill="#05040A"/>${labels}</svg>`))
  .composite(tiles.map((input, i) => ({ input, left: 16 + i * 286, top: 16 })))
  .png().toFile(join(ROOT, 'png', 'end-card-storyboard.png'));

// ---------- page helpers ----------
const SIZES = [256, 64, 32, 16];
const sizeRow = (name) => SIZES.map((s) => `<figure class="sz"><div class="m" style="width:${s}px;height:${s}px">${SVG(name)}</div><figcaption>${s}px</figcaption></figure>`).join('');
const markBand = (name, label, note) => `
<div class="band">
  <div class="band-head"><h3>${label}</h3><p>${note}</p><code>svg/${name}.svg</code></div>
  <div class="split"><div class="pane dark">${sizeRow(name)}</div><div class="pane light">${sizeRow(name)}</div></div>
</div>`;
const lockupBand = (name, label, note, widths) => `
<div class="band">
  <div class="band-head"><h3>${label}</h3><p>${note}</p><code>svg/${name}.svg</code></div>
  <div class="split">${['dark', 'light'].map((m) => `<div class="pane ${m}">${widths.map((w) => `<figure class="sz"><div class="m" style="width:${w}px">${SVG(name)}</div><figcaption>${w}px wide</figcaption></figure>`).join('')}</div>`).join('')}</div>
</div>`;

const swatches = [
  ['Primary', 'Violet', C.violet, 'A light, luminous violet, not a royal one. On ink it glows, so it reads as aspiration (the self you could become) rather than authority. Its pressed and on-paper shade is Violet deep #6B4FE8.'],
  ['Accent', 'Gold', C.gold, 'A warm, slightly muted metallic gold, not a yellow. Bright yellow reads cheap or as a warning; this one reads earned. It marks greatness, so it appears once per composition. On paper it drops to #7E5E17.'],
  ['Neutral', 'Paper', C.paper, 'A cool lavender white. Auctus uses a warm cream (#ECE7DA), so the cool cast is half of what keeps the two brands apart. It is the default colour of the mark.'],
  ['Dark', 'Ink', C.ink, 'A violet-tinted black. Pure black makes the violet glow look pasted on; this ink lets it bleed in. It is the default background, because the brand is dark and cinematic.'],
];
const ct = contrast.map((r) => {
  const grade = r.ratio >= 7 ? 'AAA' : r.ratio >= 4.5 ? 'AA' : r.ratio >= 3 ? 'large text and graphics only' : 'fails, decoration only';
  return `<tr><td><span class="chip" style="background:${r.hexFg}"></span>${r.fg}</td><td><span class="chip" style="background:${r.hexBg}"></span>${r.bg}</td><td>${r.ratio.toFixed(2)}:1</td><td>${grade}</td></tr>`;
}).join('');

const css = `
@font-face{font-family:Michroma;src:url(data:font/ttf;base64,${b64(`${FONT_DIR}/Michroma-Regular.ttf`)}) format('truetype');font-display:block}
@font-face{font-family:'Inter Tight';src:url(data:font/ttf;base64,${b64(`${FONT_DIR}/InterTight-400.ttf`)}) format('truetype');font-weight:400;font-display:block}
@font-face{font-family:Inter;src:url(data:font/woff2;base64,${b64(interPath)}) format('woff2');font-weight:400 600;font-display:block}
:root{--ink:${C.ink};--paper:${C.paper};--violet:${C.violet};--violet-deep:${C.violetDeep};--cyan:${C.cyan};--gold:${C.gold};--gold-deep:${C.goldDeep};
--bg:#06050B;--line:#211E2E;--mute:#A9A4BD;--fg:var(--paper)}
*{box-sizing:border-box}html{background:var(--bg)}
body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.55 'Inter Tight',system-ui,sans-serif}
main{max-width:1240px;margin:0 auto;padding:0 16px 120px}
h1,h2{font-family:Michroma,sans-serif;font-weight:400;letter-spacing:.06em}
h1{font-size:clamp(26px,4vw,44px);line-height:1.15;margin:0 0 16px}
h2{font-size:22px;margin:96px 0 8px;padding-top:24px;border-top:1px solid var(--line)}
h3{font-size:17px;font-weight:400;margin:0}
p{max-width:68ch;margin:0 0 12px;color:var(--mute)}
code{font:13px/1.4 Inter,sans-serif;color:var(--violet)}
.hero{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,340px);gap:40px;align-items:end;padding:72px 0 24px}
.hero .lede{color:var(--fg);font-size:18px}
.band{margin:28px 0 40px}
.band-head{display:grid;grid-template-columns:220px minmax(0,1fr) auto;gap:16px;align-items:baseline;margin-bottom:12px}
.band-head p{margin:0}
.split{display:grid;grid-template-columns:1fr 1fr;border:1px solid var(--line);border-radius:14px;overflow:hidden}
.pane{display:flex;flex-wrap:wrap;align-items:flex-end;gap:28px;padding:28px;min-width:0}
.pane.dark{background:var(--ink);color:var(--paper)}
.pane.light{background:var(--paper);color:var(--ink)}
.pane.light .ae-accent{fill:var(--gold-deep)}
.pane.light figcaption{color:#6E6880}
.sz{margin:0;display:flex;flex-direction:column;gap:8px;align-items:flex-start;min-width:0}
.sz .m{max-width:100%}.sz svg{display:block;width:100%;height:auto}
figcaption{font:12px Inter,sans-serif;color:var(--mute)}
.alts{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;margin-top:20px}
.alt{border:1px solid var(--line);border-radius:14px;overflow:hidden;background:#0D0B15}
.alt .lk{background:var(--ink);padding:28px 32px}.alt .lk svg{width:100%;height:auto;display:block}
.alt .tx{padding:18px 20px}.alt h3{margin-bottom:6px}
.rec{border-left:3px solid var(--gold);padding:4px 0 4px 18px;margin:24px 0}
.rec p{color:var(--fg)}
.pal{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.sw .c{height:150px;border-radius:12px;border:1px solid var(--line);display:flex;align-items:flex-end;padding:14px;font:13px Inter,sans-serif}
.sw h3{margin:12px 0 2px}.sw p{font-size:14px}
table{border-collapse:collapse;width:100%;font:14px Inter,sans-serif;margin-top:16px}
td,th{text-align:left;padding:8px 10px;border-bottom:1px solid var(--line)}th{color:var(--mute);font-weight:500}
.chip{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:8px;vertical-align:-1px;border:1px solid #3a3550}
.type{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
.ty{border:1px solid var(--line);border-radius:12px;padding:22px}
.ty .spec{font-size:30px;line-height:1.2;color:var(--fg);margin:8px 0 12px;overflow-wrap:anywhere}
.ty .role{color:var(--gold)}
.ads{display:flex;flex-wrap:wrap;gap:20px;align-items:flex-start}
.ad{background:var(--ink);border:1px solid var(--line);border-radius:10px;overflow:hidden;position:relative;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;padding:24px}
.ad .t{font-family:Michroma,sans-serif;letter-spacing:.06em;color:var(--paper);line-height:1.35}
.ad .s{font:12px Inter,sans-serif;color:var(--mute);margin-top:10px}
.ad svg{display:block;height:auto}
.glow{background:radial-gradient(60% 45% at 50% 42%,rgba(157,127,255,.30),rgba(107,79,232,.10) 55%,rgba(11,10,18,0) 80%),var(--ink)}
.cap{font:12px Inter,sans-serif;color:var(--mute);margin-top:8px}
.anim{display:grid;grid-template-columns:auto minmax(0,1fr);gap:32px;align-items:start}
.stage{width:270px;height:480px;border-radius:14px;overflow:hidden;border:1px solid var(--line);background:var(--ink)}
.stage svg{width:100%;height:100%;display:block}
button{font:14px Inter,sans-serif;background:transparent;color:var(--paper);border:1px solid var(--violet);border-radius:999px;padding:8px 18px;margin-top:12px;cursor:pointer}
button:focus-visible{outline:2px solid var(--gold);outline-offset:3px}
ol.kf{padding-left:20px;color:var(--mute);max-width:68ch}ol.kf li{margin-bottom:6px}ol.kf b{color:var(--fg);font-weight:500}
.photos{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.ph{border:1px dashed #3a3550;border-radius:12px;padding:18px;min-height:220px}
.ph h3{margin-bottom:8px}.ph p{font-size:14px}
/* end-card animation: the dot that leapt */
.ec .dot{transform-box:fill-box;transform-origin:center;animation:leap .55s cubic-bezier(.3,0,.2,1) .3s both, appear .3s ease-out 0s both;rx:0}
.ec .body{clip-path:circle(0% at 50% 11%);animation:radiate .55s cubic-bezier(.2,.7,.2,1) .7s both}
.ec .wm{clip-path:inset(0 100% 0 0);animation:wipe .55s cubic-bezier(.2,.7,.2,1) 1.1s both}
.ec .per{opacity:0;animation:fade .2s linear 1.55s both}
.ec .tag{opacity:0;animation:rise .6s cubic-bezier(.2,.7,.2,1) 1.6s both}
.ec .lib{opacity:0;animation:fade .4s linear 2.3s both}
@keyframes appear{from{opacity:0}to{opacity:1}}
@keyframes leap{
 0%{translate:-10.35px 165.19px;scale:.151;rx:0;fill:var(--gold)}
 12%{translate:-10.35px 165.19px;scale:.19 .12}
 50%{translate:-9px 70px;scale:.6 .8}
 100%{translate:0 0;scale:1;rx:8.06px;fill:var(--paper)}}
@keyframes radiate{to{clip-path:circle(150% at 50% 11%)}}
@keyframes wipe{to{clip-path:inset(0 0 0 0)}}
@keyframes fade{to{opacity:1}}
@keyframes rise{from{opacity:0;translate:0 4px}to{opacity:1;translate:0 0}}
@media (prefers-reduced-motion:reduce){.ec *{animation-duration:.01s!important;animation-delay:0s!important}}
@media (max-width:900px){.hero,.anim{grid-template-columns:1fr}.band-head{grid-template-columns:1fr}.split{grid-template-columns:1fr}
 .alts,.pal,.photos{grid-template-columns:1fr}.type{grid-template-columns:1fr}.pane{gap:18px;padding:20px}}
`;

const endCard = `<svg class="ec" viewBox="-32 -130 269.4 478.9" preserveAspectRatio="xMidYMid meet" color="${C.paper}" aria-label="End card animation: the gold period leaps up and becomes the figure's head">
<path class="body" fill="currentColor" transform="translate(27.71 6) scale(1.5)" d="${BODY_D}"/>
<g class="wm">${WM_NOP}</g><g class="per">${WM_PER}</g><g class="tag">${TAG}</g>
<rect class="dot" x="${(HEAD.x - HEAD.r).toFixed(2)}" y="${(HEAD.y - HEAD.r).toFixed(2)}" width="${(HEAD.r * 2).toFixed(2)}" height="${(HEAD.r * 2).toFixed(2)}" fill="${C.gold}"/>
<text class="lib" x="102.7" y="246" text-anchor="middle" font-family="Michroma" font-size="6.4" letter-spacing="1.6" fill="${C.paper}" fill-opacity=".8">LINK IN BIO</text>
</svg>`;

// Ad-format mocks use the recommended set (figure Primary + AE Sub-mark).
const ad = (w, h, label, inner, glow = true) => `<div><div class="ad${glow ? ' glow' : ''}" style="width:${w}px;height:${h}px">${inner}</div><div class="cap">${label}</div></div>`;
const sub = (n, w) => SVG(n).replace('<svg ', `<svg style="width:${w}px" `);

const html = `<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Alt. Ego brand system</title>
<style>${css}</style></head>
<body><main>
<section class="hero">
  <div>
    <h1>Alt. Ego brand system</h1>
    <p class="lede">A proposal built to ReputeForge's "everything a brand needs" frame: four logos, four colours, four fonts, four ad formats and four brand photos. Nothing here replaces the ratified v1 files in the app repo until you pick.</p>
    <p>Every mark is drawn on dark and on light. Marks are shown at 256, 64, 32 and 16px so you can see where each one stops reading. Proposal date 2026-10-15.</p>
  </div>
  <div>${sub('base-1-primary', 300)}</div>
</section>

<h2>Logo ×4</h2>
<p>Built from the leap figure you already ratified. The Primary and Secondary are the v1 lockups, re-composed from the same paths. The Simplified mark and the Sub-mark are new.</p>
${lockupBand('base-1-primary', 'Primary', 'The full stacked lockup: figure, ALT. EGO, Chasing Greatness. For end cards, splash screens and posters. Drop the tagline under 160px wide.', [300, 160])}
${lockupBand('base-2-secondary', 'Secondary', 'The horizontal lockup. For nav bars, headers, email signatures, the X banner. 96px wide minimum.', [360, 180, 96])}
${markBand('base-3-simplified', 'Simplified', 'The figure cut from about 190 nodes to 20. Thicker arms, one swept leg form, a bigger floating head. It holds at 16px and over busy photos, where v1 breaks up.')}
${markBand('base-4-submark-reach', 'Sub-mark (from the mark)', 'The Reach: head, rising arms, and the torso ending in the leg sweep. This is the only sub-mark built purely from v1. It reads as a joyful jump, which is also why I rank it last: it looks like a generic wellness pictogram.')}

<h2>Three other directions for the Sub-mark</h2>
<p>Each one works as the stand-alone icon (the Disney "D" slot) and comes with its own Primary lockup. They are alternatives for the Sub-mark, not replacements for the figure.</p>
${markBand('alt-a-ae-submark', 'A: the Æ ligature', 'The name as one letter. It is built on Michroma\'s own numbers (9.38 stem, 7.81 bars, 75 cap), so it sits inside the wordmark family. The A\'s right leg becomes the E\'s stem.')}
${markBand('alt-b-period-submark', 'B: the period', 'The dot in "Alt." is the alternate self. The square period leaves the baseline and lands at cap height, gold. It is the simplest of the three, and the one nearest Auctus\'s angular A monogram.')}
${markBand('alt-c-prism-submark', 'C: the prism', 'One identity, three worlds. Astra is the left facet, Brotherhood the right, and Higher-Self the base the other two stand on. The apex leans right so it moves forward instead of sitting still as a pyramid.')}
<div class="alts">
  <div class="alt"><div class="lk">${SVG('alt-a-ae-primary')}</div><div class="tx"><h3>A as Primary</h3><p>Æ over the wordmark. Gold stays on the tagline.</p></div></div>
  <div class="alt"><div class="lk">${SVG('alt-b-period-primary')}</div><div class="tx"><h3>B as Primary</h3><p>Wordmark-led. The gold moves from the tagline to the period, so it still appears only once. At feed size the period is a speck, and that is this direction's weakness.</p></div></div>
  <div class="alt"><div class="lk">${SVG('alt-c-prism-primary')}</div><div class="tx"><h3>C as Primary</h3><p>Prism over the wordmark. It has the strongest silhouette at 16px, but there's no person in it.</p></div></div>
</div>
<div class="rec"><h3>Recommendation</h3><p>Keep the figure as the Primary, Secondary and Simplified, and take <b>A, the Æ ligature, as the Sub-mark</b>. The figure carries the feeling and the Æ carries the name, the same split as Disney's castle and "D". Use the Simplified figure for the favicon below 24px, where Æ's hairline bars thin out. Keep C as the in-app glyph for the three worlds rather than a brand mark, and use B's idea in motion only: the end card below is B's period leaping into the figure's head.</p></div>

<h2>Colour ×4</h2>
<p>These are the ratified tokens, assigned to the four slots, with no new hue family. Cyan stays in the system as a UI-only signal colour outside the four (13.13:1 on ink) and is never used for the mark.</p>
<div class="pal">${swatches.map(([slot, name, hex, why]) => `<div class="sw"><div class="c" style="background:${hex};color:${[C.paper, C.gold].includes(hex) ? C.ink : C.paper}">${hex}</div><h3>${slot}: ${name}</h3><p>${why}</p></div>`).join('')}</div>
<table><thead><tr><th>Foreground</th><th>Background</th><th>Contrast</th><th>WCAG 2.2</th></tr></thead><tbody>${ct}</tbody></table>
<p class="cap">Computed from the WCAG relative-luminance formula by src/build.mjs and written to src/contrast.json. Gold on paper at 1.62:1 is why the light-surface gold is #7E5E17.</p>

<h2>Font ×4</h2>
<div class="type">
  <div class="ty"><span class="role">Display</span><div class="spec" style="font-family:Michroma;letter-spacing:.16em">ALT. EGO</div><p>Michroma: wide and machined, so it reads as driven without tipping into a gym poster. One weight only, so use it for the wordmark, headlines and reel cards, in caps at +0.16em.</p></div>
  <div class="ty"><span class="role">Body</span><div class="spec" style="font-family:'Inter Tight'">You already know who you'd be if nothing stopped you.</div><p>Inter Tight 400/500: tight enough to sit beside Michroma, and quiet. Use it for captions, landing copy and the tagline at +0.42em.</p></div>
  <div class="ty"><span class="role">UI (proposed)</span><div class="spec" style="font-family:Inter;font-size:24px;font-feature-settings:'tnum','cv11'">Level 12 · 3,480 XP · 14-day streak</div><p>Inter: the same skeleton as Inter Tight with normal spacing, which reads better at 11 to 14px. Tabular figures keep stats from jittering. The app currently uses Inter Tight for UI as well.</p></div>
  <div class="ty"><span class="role">Fallback</span><div class="spec" style="font-family:-apple-system,'Segoe UI',Roboto,Arial,sans-serif;font-size:24px">-apple-system, Segoe UI, Roboto, Arial</div><p>For email, Canva when the face is missing, and slides on someone else's laptop. When Michroma is unavailable, the wordmark goes in as an image and is never retyped in Arial.</p></div>
</div>

<h2>Ad format ×4</h2>
<p>These are mock tiles at scale, built from the recommended set. The copy is the three-worlds line from the product itself, and the reel line is placeholder copy, not a claim.</p>
<div class="ads">
  ${ad(216, 384, '9:16 · Reel / Story end card (1080×1920)', `${sub('base-1-primary', 150)}<div class="s" style="margin-top:22px;font-family:Michroma;letter-spacing:.12em;color:var(--paper)">LINK IN BIO</div>`)}
  ${ad(300, 300, '1:1 · Feed post / avatar (1080×1080)', `${sub('alt-a-ae-submark', 120)}<div class="t" style="font-size:12px;margin-top:6px">KNOW YOURSELF<br>BUILD YOURSELF<br>PROVE YOURSELF</div>`)}
  ${ad(240, 320, '3:4 · Feed portrait (1080×1440)', `<div class="t" style="font-size:15px">YOU ALREADY KNOW WHO YOU'D BE</div><div class="s">placeholder hook, identity frame</div><div style="margin-top:34px">${sub('base-3-simplified', 34)}</div>`, false)}
  ${ad(400, 225, '16:9 · YouTube / X header (1920×1080)', `${sub('base-2-secondary', 260)}`)}
</div>

<h2>Logo animation: the dot that leapt</h2>
<div class="anim">
  <div><div class="stage" id="stage">${endCard}</div><button id="replay" type="button">Replay</button></div>
  <div>
    <p>This is the reel end card, 3.4s at 30fps (102 frames). The gold period from "Alt." leaps up and becomes the figure's head. It ties the period, the figure and the gold together in one move, and the gold lands back in the tagline.</p>
    <ol class="kf">
      <li><b>0.00–0.30s (f0–9).</b> The gold square appears at the period's position, scaling from 20% to 100% with an ease-out.</li>
      <li><b>0.30–0.85s (f9–26).</b> The leap: it squashes to 120×80% on take-off, arcs about 60u above the straight line, and rounds from square to circle as it turns from gold to paper. Easing is cubic-bezier(.3,0,.2,1).</li>
      <li><b>0.70–1.25s (f21–38).</b> The body radiates outward from the head (circle mask 0% to 150%), so the arms land before the legs sweep.</li>
      <li><b>1.10–1.65s (f33–50).</b> ALT. EGO wipes in from left to right. The period fades back in at 1.55–1.75s: the dot comes home.</li>
      <li><b>1.60–2.20s (f48–66).</b> Chasing Greatness rises 4u and fades to gold.</li>
      <li><b>2.30–2.70s (f69–81).</b> LINK IN BIO in Michroma at 80% paper, then a hold to 3.40s.</li>
    </ol>
    <p>For a 15s reel, scale every time by 0.6 to get a 2.0s card. Pagani can rebuild it in CapCut from png/end-card-storyboard.png and these timings. No sound cue is specified; that's a call for the reel's audio.</p>
  </div>
</div>

<h2>Brand photo ×4</h2>
<p>None of these is shot yet, and none is faked here. These are the briefs, each tagged with how it gets made.</p>
<div class="photos">
  <div class="ph"><h3>Hero</h3><p>Kenneth at the apex of the leap, low angle against open sky. It's the same session as the mark trace in BRAND.md. <code>raw: founder</code></p></div>
  <div class="ph"><h3>Tagline</h3><p>A moment of the chase: the 6am sprint, the last rep. Hands and motion, not a face. <code>raw: founder</code> first, <code>gen: flux→LTX</code> for atmosphere only.</p></div>
  <div class="ph"><h3>Product</h3><p>The app in hand: an Astra reveal or Higher-Self plan on a real phone, in dark mode. <code>raw: founder</code> + <code>canva</code> frame.</p></div>
  <div class="ph"><h3>Texture</h3><p>Ink-violet grain, a chalk-dust haze, a track lane at night. The background plate for cards. <code>gen: flux</code> (Cloudflare FLUX.1-schnell).</p></div>
</div>
</main>
<script>
document.getElementById('replay').addEventListener('click',function(){var s=document.getElementById('stage');var h=s.innerHTML;s.innerHTML='';void s.offsetWidth;s.innerHTML=h;});
</script>
</body></html>`;
writeFileSync(join(ROOT, 'SHEET.html'), html);
console.log('SHEET.html', (html.length / 1024).toFixed(0), 'KB; storyboard written');
