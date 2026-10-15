// Builds ../SHEET.html: a fully self-contained contact sheet (logos inline, fonts embedded as base64 subsets).
// Usage: node sheet.mjs
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
const root = path.join(here, "..");
const SUB = path.join(process.env.LOCALAPPDATA, "auctus-brand-tools", "fonts", "subset");
const man = JSON.parse(fs.readFileSync(path.join(root, "logos", "manifest.json"), "utf8"));
const pal = JSON.parse(fs.readFileSync(path.join(root, "palette.json"), "utf8"));
const ec = JSON.parse(fs.readFileSync(path.join(root, "logos", "ledger", "endcard-parts.json"), "utf8"));
const CURRENT_LOGO = "C:/Users/lionelke/Downloads/Auctus Website New/logo.svg"; // read-only reference

const font = (fam, file, weight) => `@font-face{font-family:"${fam}";src:url(data:font/ttf;base64,${fs.readFileSync(path.join(SUB, file + ".ttf")).toString("base64")}) format("truetype");font-weight:${weight};font-style:normal;font-display:block}`;
const FONT_CSS = [
  font("Fraunces BS", "Fraunces-Display-400", 400),
  font("Fraunces BS", "Fraunces-Display-600", 600),
  font("Fraunces Logo BS", "Fraunces-Logo-600", 600),
  font("Instrument Sans BS", "InstrumentSans-400", 400),
  font("Instrument Sans BS", "InstrumentSans-600", 600),
  font("JetBrains Mono BS", "JetBrainsMono-500", 500),
].join("\n");

function svgInline(rel, style) {
  const s = fs.readFileSync(path.join(root, rel), "utf8").replace(/^<\?xml[^>]*>/, "");
  return s.replace(/\swidth="[^"]*"/, "").replace(/\sheight="[^"]*"/, "").replace("<svg ", `<svg style="${style}" `);
}
function svgPx(rel, hPx) {
  const s = fs.readFileSync(path.join(root, rel), "utf8");
  const vb = s.match(/viewBox="([^"]+)"/)[1].split(/\s+/).map(Number);
  const w = Math.round((vb[2] / vb[3]) * hPx * 100) / 100;
  return s.replace(/\swidth="[^"]*"/, "").replace(/\sheight="[^"]*"/, "").replace("<svg ", `<svg width="${w}" height="${hPx}" `);
}
const f = (d, k) => man[d].files[k].svg;

const DIRS = [
  {
    key: "hexstack", tag: "A", name: "Hex Stack", sub: "The current mark, redrawn",
    idea: "Keeps the live mark's silhouette (spine, roof, stacked plates), rebuilt on a true 30-degree roof with straight plates. The traced wordmark is replaced with real Fraunces outlines.",
    pro: "Zero recognition reset, and the mark is already on the live site.",
    con: "Hexagons read as crypto or a tech stack. The plates fill in below 32px, and the mark says 'software' more than 'operator'.",
  },
  {
    key: "routed", tag: "B", name: "Routed A", sub: "Systems / flow monogram",
    idea: "An A drawn as one route. The two legs are the two systems a client already runs, and the green crossbar with its node is the connection Auctus builds between them.",
    pro: "Ownable monogram that tells the story in one shape and stays readable at 16px.",
    con: "The rounded arch plus all-caps sans leans tech-product. It sits closest to the 'AI startup' look we're trying to avoid.",
  },
  {
    key: "handoff", tag: "C", name: "Handoff", sub: "Gear-less ops mark",
    idea: "One operation cut into two halves that meet exactly, with no gears and no sparkle. Every operation breaks at a handoff, and this mark is the handoff done right. It is 180-degree symmetric.",
    pro: "Strongest at 16px of the four. Echoes the 'seam' framing the content already uses, and makes a strong avatar.",
    con: "Abstract, so it means nothing until people have seen it many times. A new firm pays for that recognition in ad spend.",
  },
  {
    key: "ledger", tag: "D", name: "Ledger", sub: "Wordmark-led", rec: true,
    idea: "The name is the logo: Fraunces 'Auctus' over a ledger rule that steps up once at the end. Auctus is Latin for 'increased'. The sub-mark is the A over the same step, in a tile.",
    pro: "Reads like an established firm you'd hand your books to: advisory, title or legal, not an app. Fonts and greens are already live, so migration is close to zero.",
    con: "The least distinctive symbol of the four. The step has to stay small, or it turns into a stock-chart cliché.",
  },
];
const KINDS = [["primary", "Primary"], ["secondary", "Secondary"], ["simplified", "Simplified"], ["submark", "Sub-mark"]];

const dirBlocks = DIRS.map((d) => {
  const cells = (sch) => KINDS.map(([k, lbl]) => {
    const h = k === "secondary" ? "150px" : k === "submark" ? "84px" : "76px";
    return `<figure class="cell"><div class="cell-art">${svgInline(f(d.key, `${k}-${sch}`), `height:${h};width:auto;max-width:100%`)}</div><figcaption>${lbl}</figcaption></figure>`;
  }).join("");
  return `<article class="dir${d.rec ? " rec" : ""}" id="dir-${d.key}">
  <header class="dir-head"><span class="dir-tag">${d.tag}</span><div><h3>${d.name}${d.rec ? ' <span class="badge">Recommended</span>' : ""}</h3><p class="dir-sub">${d.sub}</p></div></header>
  <p class="dir-idea">${d.idea}</p>
  <div class="band dark">${cells("dark")}</div>
  <div class="band light">${cells("light")}</div>
  <dl class="procon"><div><dt>For</dt><dd>${d.pro}</dd></div><div><dt>Against</dt><dd>${d.con}</dd></div></dl>
</article>`;
}).join("\n");

const ladder = ["dark", "light"].map((sch) => `<div class="ladder ${sch}">
${DIRS.map((d) => `<div class="ladder-row"><span class="ladder-tag">${d.tag}</span>${[16, 32, 64, 256].map((px) => `<span class="ladder-cell" title="${px}px">${svgPx(f(d.key, `submark-${sch}`), px)}<small>${px}</small></span>`).join("")}</div>`).join("\n")}
</div>`).join("\n");

const REASONS = {
  ledger: "The anchor shade for light surfaces, print, proposals and the logo on Paper. Deepened one step from the site's #0F7A45 so it clears AA on Paper (that shade measured 4.37:1, just under 4.5).",
  signal: "The live site's green. It only appears on Ink: CTAs, the ledger rule, highlights. It is the one bright thing on the screen, so it means 'act here'. Never put it on Paper or white (2.2:1 and 2.7:1).",
  paper: "Warm off-white with a ledger-paper tone. It reads like a document rather than a screen, which is the register a brokerage owner trusts. Already live as --cream.",
  ink: "A warm near-black, not pure #000. It holds the dark half of the brand and keeps reels and ads quiet so the green carries the message. Already live as --ink.",
};
const swatches = Object.entries(pal.palette).map(([k, c]) => `<div class="sw"><div class="chip" style="background:${c.hex}"></div><div class="sw-meta"><span class="sw-role">${c.role}</span><strong>${c.name}</strong><code>${c.hex}</code><p>${REASONS[k]}</p></div></div>`).join("");
const contrastRows = pal.contrast.map((r) => `<tr class="${r.ratio < 3 ? "bad" : r.ratio < 4.5 ? "mid" : ""}"><td><span class="pair" style="background:${r.bg};color:${r.fg}">Aa</span></td><td>${r.label}</td><td class="num">${r.ratio.toFixed(2)}:1</td><td>${r.verdict}</td></tr>`).join("");

const LOGO_H = (d, k, sch, h) => svgInline(f(d, `${k}-${sch}`), `height:${h};width:auto;max-width:100%`);
const ads = `
<div class="ads">
  <figure class="ad"><div class="frame r11 inkbg">
    <div class="ad-top">${LOGO_H("ledger", "submark", "dark", "11%")}</div>
    <p class="ad-hl">Your week, minus the chasing.</p>
    <p class="ad-sub">We build the follow-up your brokerage runs on, so nobody has to remember it.</p>
    <p class="ad-cta">Free 20-minute call&nbsp;&nbsp;&rarr;</p>
  </div><figcaption>1:1 &middot; LinkedIn / IG feed &middot; 1080&times;1080</figcaption></figure>

  <figure class="ad"><div class="frame r916 inkbg">
    <p class="ad-kicker">For brokerage owners</p>
    <p class="ad-hl tall">The handoff is where deals stall.</p>
    <div class="ad-end">${LOGO_H("ledger", "primary", "dark", "15%")}<p class="ad-url">auctussystemsops.com</p></div>
  </div><figcaption>9:16 &middot; Reel / Story &middot; 1080&times;1920</figcaption></figure>

  <figure class="ad wide"><div class="frame r169 paperbg">
    <div class="ad-split"><div><p class="ad-hl dark">Get back the hours your team spends chasing every deal.</p><p class="ad-sub dark">A free 20-minute call, Fridays and Saturdays.</p><p class="ad-btn">Book the call</p></div>
    <div class="ad-logo">${LOGO_H("ledger", "secondary", "light", "62%")}</div></div>
  </div><figcaption>16:9 &middot; LinkedIn / YouTube / OG &middot; 1920&times;1080 (headline is the live site's own copy)</figcaption></figure>

  <figure class="ad"><div class="frame r34 inkbg texture">
    <p class="ad-kicker">Systems &amp; ops for real estate</p>
    <p class="ad-hl">Built for brokerages that run on follow-up.</p>
    <div class="ad-foot">${LOGO_H("ledger", "simplified", "dark", "9%")}</div>
  </div><figcaption>3:4 &middot; IG portrait feed &middot; 1080&times;1440 (Texture background)</figcaption></figure>
</div>`;

const endcard = (id) => {
  const sc = 0.6;
  return `<svg id="${id}" class="ec" viewBox="0 0 1080 1920" role="img" aria-label="Auctus end-card animation">
<rect width="1080" height="1920" fill="#0D0D0B"/>
<g transform="translate(${(1080 - ec.w * (1080 * sc / ec.w)) / 2} ${1920 * 0.44 - ec.ruleY * (1080 * sc / ec.w)}) scale(${(1080 * sc) / ec.w})">
<clipPath id="${id}-clip"><rect x="-20" y="-40" width="${ec.w + 40}" height="${ec.ruleY - ec.ruleW / 2 + 40}"/></clipPath>
<g clip-path="url(#${id}-clip)"><g class="ec-word">${ec.word}</g></g>
<path class="ec-rule" d="${ec.ruleD}" fill="none" stroke="${ec.ruleColor}" stroke-width="${ec.ruleW}" stroke-linejoin="miter" style="stroke-dasharray:${ec.ruleLen};stroke-dashoffset:${ec.ruleLen}"/>
<g class="ec-desc">${ec.desc}</g>
<g class="ec-url">${ec.url}</g>
</g></svg>`;
};

const photo = [
  ["Hero", "Owner's desk at 7am, shot from above. Two screens and a paper closing file. Shallow focus, warm practical light, no faces."],
  ["Tagline", "Ink full-bleed, one line of Fraunces, the ledger rule underneath. This is a type card, not a photo."],
  ["Product", "Screen capture of a real workflow: the deal board, a follow-up queue. Placed on Ink, never shown in a fake device mockup."],
  ["Texture", "Ledger ruling: Signal Green hairlines on Ink at an 8px rhythm. Use it as a quiet background behind type."],
].map(([t, d], i) => `<div class="photo${i === 3 ? " texture" : ""}${i === 1 ? " tagline" : ""}"><strong>${t}</strong><p>${d}</p></div>`).join("");

const current = fs.readFileSync(CURRENT_LOGO, "utf8").replace(/\swidth="[^"]*"/, "").replace(/\sheight="[^"]*"/, "").replace("<svg ", '<svg style="height:96px;width:auto" ');

const html = `<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Auctus Brand System</title>
<style>
${FONT_CSS}
:root{--ink:#0D0D0B;--ink2:#15140F;--paper:#ECE7DA;--paper2:#E3DDCD;--rule:#CFC8B6;--signal:#16B36A;--ledger:#0D6F3F;--muted:#5C5A50;
--display:"Fraunces BS",Georgia,"Times New Roman",serif;--body:"Instrument Sans BS",system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;--mono:"JetBrains Mono BS",ui-monospace,Consolas,"Courier New",monospace}
*{box-sizing:border-box}html,body{margin:0}
body{background:var(--paper);color:var(--ink);font-family:var(--body);font-size:16px;line-height:1.55;-webkit-font-smoothing:antialiased}
.wrap{max-width:1240px;margin:0 auto;padding:0 16px}
@media (min-width:760px){.wrap{padding:0 32px}}
header.top{background:var(--ink);color:var(--paper);padding:56px 0 44px}
header.top .eyebrow{font-family:var(--mono);font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--signal)}
h1{font-family:var(--display);font-weight:600;font-size:clamp(34px,5vw,58px);line-height:1.04;letter-spacing:-.015em;margin:14px 0 14px}
header.top p{max-width:46em;color:#B4B09F;margin:0}
nav.toc{display:flex;flex-wrap:wrap;gap:8px 18px;margin-top:26px;font-family:var(--mono);font-size:12.5px}
nav.toc a{color:var(--paper);text-decoration:none;border-bottom:1px solid #3a3830}
section{padding:52px 0;border-bottom:1px solid var(--rule)}
h2{font-family:var(--display);font-weight:600;font-size:clamp(26px,3vw,36px);letter-spacing:-.01em;margin:0 0 6px}
.lede{color:var(--muted);max-width:52em;margin:0 0 26px}
.kv{font-family:var(--mono);font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}
/* ground truth */
.gt{display:grid;grid-template-columns:1fr;gap:16px}
@media (min-width:900px){.gt{grid-template-columns:1.1fr 1fr}}
.gt-card{background:var(--ink);color:var(--paper);border-radius:8px;padding:22px}
.gt-card.lightc{background:#fff;color:var(--ink);border:1px solid var(--rule)}
.dots{display:flex;flex-wrap:wrap;gap:14px;margin-top:12px}
.dot{display:flex;align-items:center;gap:8px;font-size:14px}.dot i{width:22px;height:22px;border-radius:50%;display:inline-block;border:1px solid rgba(0,0,0,.15)}
.gt ul{margin:10px 0 0;padding-left:18px}.gt li{margin:4px 0}
/* directions */
.dir{border:1px solid var(--rule);border-radius:10px;background:#F3EFE5;margin:0 0 28px;overflow:hidden}
.dir.rec{border-color:var(--ledger);box-shadow:0 0 0 2px var(--ledger) inset}
.dir-head{display:flex;gap:14px;align-items:center;padding:20px 20px 0}
.dir-tag{font-family:var(--mono);font-weight:500;width:36px;height:36px;border-radius:6px;background:var(--ink);color:var(--paper);display:grid;place-items:center;flex:none}
.dir h3{font-family:var(--display);font-weight:600;font-size:24px;margin:0;line-height:1.1}
.dir-sub{margin:2px 0 0;color:var(--muted);font-size:14px}
.badge{font-family:var(--mono);font-size:11px;letter-spacing:.08em;text-transform:uppercase;background:var(--ledger);color:var(--paper);padding:3px 8px;border-radius:4px;vertical-align:middle;margin-left:6px}
.dir-idea{padding:0 20px;margin:12px 0 18px;max-width:60em}
.band{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0}
@media (min-width:900px){.band{grid-template-columns:1.25fr 1fr 1.25fr .7fr}}
.band.dark{background:var(--ink)}.band.light{background:var(--paper)}
.cell{margin:0;padding:26px 18px 14px;display:flex;flex-direction:column;justify-content:space-between;min-height:190px}
.cell-art{display:flex;align-items:center;justify-content:flex-start;flex:1}
.cell figcaption{font-family:var(--mono);font-size:11px;letter-spacing:.08em;text-transform:uppercase;margin-top:14px}
.band.dark figcaption{color:#8A8778}.band.light figcaption{color:var(--muted)}
.procon{display:grid;grid-template-columns:1fr;gap:10px;margin:0;padding:18px 20px 20px}
@media (min-width:760px){.procon{grid-template-columns:1fr 1fr}}
.procon dt{font-family:var(--mono);font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:var(--ledger)}
.procon div:last-child dt{color:#9A4B37}.procon dd{margin:4px 0 0;font-size:15px}
/* ladder */
.ladder{padding:18px;border-radius:8px;margin-bottom:14px;overflow-x:auto}
.ladder.dark{background:var(--ink);color:#8A8778}.ladder.light{background:#fff;border:1px solid var(--rule);color:var(--muted)}
.ladder-row{display:flex;align-items:flex-end;gap:22px;padding:12px 0;border-bottom:1px solid rgba(127,127,127,.18);min-width:520px}
.ladder-row:last-child{border-bottom:0}
.ladder-tag{font-family:var(--mono);width:20px;flex:none}
.ladder-cell{display:flex;flex-direction:column;align-items:flex-start;gap:6px}
.ladder-cell small{font-family:var(--mono);font-size:10.5px}
.ladder svg{display:block;image-rendering:auto}
/* palette */
.sws{display:grid;grid-template-columns:1fr;gap:14px}
@media (min-width:760px){.sws{grid-template-columns:repeat(2,1fr)}}
@media (min-width:1100px){.sws{grid-template-columns:repeat(4,1fr)}}
.sw{background:#fff;border:1px solid var(--rule);border-radius:8px;overflow:hidden}
.chip{height:120px}.sw-meta{padding:14px 16px 16px}
.sw-role{display:block;font-family:var(--mono);font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:var(--muted)}
.sw-meta strong{display:block;font-family:var(--display);font-size:21px;font-weight:600;margin-top:2px}
.sw-meta code{font-family:var(--mono);font-size:13px}.sw-meta p{font-size:14px;margin:8px 0 0;color:#3B3A33}
table.ct{width:100%;border-collapse:collapse;margin-top:22px;font-size:14.5px;background:#fff;border:1px solid var(--rule)}
.ct td{padding:9px 12px;border-bottom:1px solid #E6E0D2;vertical-align:middle}
.ct .num{font-family:var(--mono);white-space:nowrap}
.ct tr.mid td:last-child{color:#8A6A1F}.ct tr.bad td:last-child{color:#9A4B37;font-weight:600}
.pair{display:inline-grid;place-items:center;width:44px;height:30px;border-radius:4px;font-family:var(--body);font-weight:600;border:1px solid rgba(0,0,0,.12)}
.tablewrap{overflow-x:auto}
/* type */
.types{display:grid;grid-template-columns:1fr;gap:14px}
@media (min-width:900px){.types{grid-template-columns:repeat(2,1fr)}}
.type{background:#fff;border:1px solid var(--rule);border-radius:8px;padding:20px}
.type .spec{margin:10px 0 8px;line-height:1.15;overflow-wrap:anywhere}
.type p.why{font-size:14px;color:#3B3A33;margin:8px 0 0}
/* ads */
.ads{display:grid;grid-template-columns:1fr;gap:22px;align-items:start}
@media (min-width:760px){.ads{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (min-width:1100px){.ads{grid-template-columns:1fr .62fr 1.6fr 0.82fr}}
.ad{margin:0}.ad figcaption{font-family:var(--mono);font-size:11px;color:var(--muted);margin-top:8px;letter-spacing:.03em}
.frame{position:relative;width:100%;border-radius:6px;overflow:hidden;container-type:inline-size;display:flex;flex-direction:column;padding:7cqw}
.r11{aspect-ratio:1/1}.r916{aspect-ratio:9/16}.r169{aspect-ratio:16/9}.r34{aspect-ratio:3/4}
.inkbg{background:var(--ink);color:var(--paper)}.paperbg{background:var(--paper);color:var(--ink);border:1px solid var(--rule)}
.texture{background-color:var(--ink);background-image:repeating-linear-gradient(to bottom,transparent 0,transparent 7px,rgba(22,179,106,.16) 7px,rgba(22,179,106,.16) 8px)}
.ad-top{height:12cqw}.ad-top svg{height:100%!important}
.ad-hl{font-family:var(--display);font-weight:600;font-size:9.4cqw;line-height:1.04;letter-spacing:-.015em;margin:auto 0 3cqw}
.ad-hl.tall{font-size:12.5cqw;margin:6cqw 0 auto}.ad-hl.dark{color:var(--ink);font-size:5.2cqw;margin:0 0 2cqw}
.ad-sub{font-size:4.1cqw;line-height:1.4;color:#B4B09F;margin:0 0 5cqw}.ad-sub.dark{color:#3B3A33;font-size:2.2cqw}
.ad-cta{font-family:var(--mono);font-size:3.6cqw;color:var(--signal);margin:0}
.ad-kicker{font-family:var(--mono);font-size:3.6cqw;letter-spacing:.12em;text-transform:uppercase;color:var(--signal);margin:0}
.ad-end{display:flex;flex-direction:column;align-items:center;gap:4cqw;height:34%;justify-content:center}.ad-end svg{height:60%!important}
.ad-url{font-family:var(--mono);font-size:4.4cqw;margin:0;color:var(--paper)}
.ad-split{display:grid;grid-template-columns:1.25fr 1fr;gap:5cqw;align-items:center;height:100%}
.ad-logo{display:flex;justify-content:center;align-items:center;height:100%}.ad-logo svg{height:62%!important}
.ad-btn{display:inline-block;background:var(--ledger);color:var(--paper);font-weight:600;font-size:1.9cqw;padding:1.3cqw 2.4cqw;border-radius:.6cqw;margin:0}
.ad-foot{margin-top:auto;height:9cqw}.ad-foot svg{height:100%!important}
.photos{display:grid;grid-template-columns:1fr;gap:12px;margin-top:26px}
@media (min-width:760px){.photos{grid-template-columns:repeat(4,1fr)}}
.photo{border-radius:6px;padding:16px;min-height:150px;background:var(--ink2);color:var(--paper);border:1px dashed #4A473D}
.photo strong{font-family:var(--mono);font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--signal)}
.photo p{font-size:14px;color:#B4B09F;margin:8px 0 0}
.photo.texture{border-style:solid;border-color:var(--ink)}.photo.tagline{background:var(--ink);border-style:solid}
/* animation */
.anim{display:grid;grid-template-columns:1fr;gap:26px;align-items:start}
@media (min-width:900px){.anim{grid-template-columns:300px 1fr}}
.ec{width:100%;max-width:300px;height:auto;display:block;border-radius:8px}
.ec-word{opacity:0;transform:translateY(30px);animation:ecRise .75s cubic-bezier(.2,.7,.2,1) .6s forwards}
.ec-rule{animation:ecDraw .85s cubic-bezier(.65,0,.35,1) .2s forwards}
.ec-desc{opacity:0;animation:ecFade .55s ease-out 1.2s forwards}
.ec-url{opacity:0;animation:ecFade .45s ease-out 1.9s forwards}
@keyframes ecDraw{to{stroke-dashoffset:0}}@keyframes ecRise{to{opacity:1;transform:translateY(0)}}@keyframes ecFade{to{opacity:1}}
@media (prefers-reduced-motion:reduce){.ec-word,.ec-desc,.ec-url,.ec-rule{animation:none!important;opacity:1!important;transform:none!important;stroke-dashoffset:0!important}}
button.replay{font-family:var(--mono);font-size:12.5px;background:var(--ink);color:var(--paper);border:0;border-radius:4px;padding:8px 14px;margin-top:10px;cursor:pointer}
button.replay:focus-visible{outline:2px solid var(--signal);outline-offset:2px}
table.frames{width:100%;border-collapse:collapse;font-size:14.5px;background:#fff;border:1px solid var(--rule)}
.frames th,.frames td{text-align:left;padding:8px 12px;border-bottom:1px solid #E6E0D2;vertical-align:top}
.frames th{font-family:var(--mono);font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);font-weight:500}
.frames td:first-child{font-family:var(--mono);white-space:nowrap}
/* decisions */
ol.dec{padding-left:20px;max-width:60em}ol.dec li{margin:0 0 12px}ol.dec strong{font-family:var(--display);font-weight:600;font-size:18px}
footer{padding:30px 0 60px;color:var(--muted);font-size:13px;font-family:var(--mono)}
</style></head>
<body>
<header class="top"><div class="wrap">
  <div class="eyebrow">Auctus Systems &amp; Ops &middot; Brand system proposal &middot; 2026-10-15</div>
  <h1>Four logos, four colors, four fonts, four formats.</h1>
  <p>Built on the ReputeForge "four of everything" frame. There are four logo directions, each with a full Primary / Secondary / Simplified / Sub-mark set on dark and light backgrounds. <strong style="color:var(--paper)">Recommended: D, Ledger.</strong> Nothing here has been applied to the live site, the portal or the reels. This is a proposal.</p>
  <nav class="toc" aria-label="Sections"><a href="#now">01 What exists</a><a href="#dirs">02 Directions</a><a href="#sizes">03 Small sizes</a><a href="#color">04 Color</a><a href="#type">05 Type</a><a href="#ads">06 Ad formats</a><a href="#motion">07 Logo motion</a><a href="#decide">08 Decisions</a></nav>
</div></header>

<main class="wrap">
<section id="now">
  <h2>01 &middot; What exists today</h2>
  <p class="lede">The live identity is split three ways, and one of those ways collides with Alt. Ego. That split is the actual problem a brand system has to fix.</p>
  <div class="gt">
    <div class="gt-card"><span class="kv" style="color:#8A8778">Live logo &middot; auctussystemsops.com /logo.svg</span><div style="margin-top:14px">${current}</div>
      <ul style="color:#B4B09F;font-size:14px"><li>The mark is a hex-shaped stack: a spine, a roof and three plates.</li><li>The wordmark is an auto-trace from a raster image, not a font. Letter edges wobble, and it can't be set again at any other size.</li><li>The favicon and OG image use a different mark entirely: three ascending bars.</li></ul></div>
    <div class="gt-card lightc"><span class="kv">Accent colors in use</span>
      <div class="dots"><span class="dot"><i style="background:#16B36A"></i>#16B36A green: site</span><span class="dot"><i style="background:#C9A86A"></i>#C9A86A brass: client portal</span><span class="dot"><i style="background:#C8A45C"></i>#C8A45C gold: reel templates</span></div>
      <ul style="font-size:14px"><li>Gold on near-black is Alt. Ego's territory (dark, cinematic, violet / cyan / gold). Auctus reels currently borrow it.</li><li>Fonts: the site uses Fraunces, Instrument Sans and JetBrains Mono. The portal uses the system sans. The reels use Fraunces and Inter.</li><li>The proposal keeps what the site already uses, consolidates everything onto green, and retires brass and gold.</li></ul></div>
  </div>
</section>

<section id="dirs">
  <h2>02 &middot; Four directions, four logos each</h2>
  <p class="lede">Primary is the full lockup. Secondary is the alternate, stacked lockup. Simplified is for small or busy placements. The sub-mark stands alone as the avatar and favicon. Each set is shown on Ink and on Paper. Every file is a font-free SVG plus a PNG, in <code>logos/&lt;direction&gt;/</code>.</p>
  ${dirBlocks}
</section>

<section id="sizes">
  <h2>03 &middot; Sub-marks at 16 / 32 / 64 / 256 px</h2>
  <p class="lede">The favicon test. If a mark only works at 256px, it isn't a mark. C holds up best at 16px, D and B read clearly, and A's plates fill in.</p>
  ${ladder}
</section>

<section id="color">
  <h2>04 &middot; Four colors: shades, not "green"</h2>
  <p class="lede">The structure is PayPal's: a deep shade, a bright shade, a neutral and a dark. Three of the four hex values are already live on the site. The fourth is the site's deep green taken one step darker so it passes AA on Paper.</p>
  <div class="sws">${swatches}</div>
  <div class="tablewrap"><table class="ct" aria-label="WCAG contrast"><tbody>${contrastRows}</tbody></table></div>
  <p class="lede" style="margin-top:12px;font-size:14px">Contrast is WCAG 2.x relative luminance, computed in <code>build/contrast.mjs</code>. AA body text needs 4.5:1, large text and graphics need 3:1. The rule that follows: Signal Green appears only on Ink, and Ledger Green appears only on Paper or white.</p>
</section>

<section id="type">
  <h2>05 &middot; Four fonts, all SIL Open Font License</h2>
  <p class="lede">The font carries the feeling. All four are free for commercial use, logos included. Three of the four already load on the live site.</p>
  <div class="types">
    <div class="type"><span class="kv">Display &middot; Fraunces (opsz 144, SOFT 0, WONK 0, 500&ndash;600)</span><div class="spec" style="font-family:var(--display);font-weight:600;font-size:46px;letter-spacing:-.015em">The handoff is where deals stall.</div><p class="why">An editorial serif with a little warmth. Set sharp (SOFT 0, WONK 0), it reads as an established firm rather than an app. Use it for headlines and the wordmark only.</p></div>
    <div class="type"><span class="kv">Body &middot; Instrument Sans (400 / 600)</span><div class="spec" style="font-family:var(--body);font-size:20px;line-height:1.5">We map how a deal moves through your brokerage, find where it waits on a person, and build the follow-up so nobody has to remember it.</div><p class="why">A neutral grotesque that stays readable in long proposals. It replaces Inter in the reels, so the brand runs on one sans.</p></div>
    <div class="type"><span class="kv">UI / data &middot; JetBrains Mono (500)</span><div class="spec" style="font-family:var(--mono);font-size:22px">FRI 10:00 &middot; $2,499 &middot; 20 MIN</div><p class="why">For labels, timestamps, prices, eyebrows and on-screen figures. It's the "systems" voice: when something is a number, it looks like a number.</p></div>
    <div class="type"><span class="kv">Fallback &middot; system stacks</span><div class="spec" style="font-family:Georgia,serif;font-size:22px">Georgia &middot; <span style="font-family:system-ui,-apple-system,'Segoe UI',Roboto,Arial,sans-serif">system-ui / Segoe UI / Roboto</span> &middot; <span style="font-family:ui-monospace,Consolas,monospace">Consolas</span></div><p class="why">Email clients, Google Docs, slides on someone else's laptop. Serif falls back to Georgia, sans to the system UI font, mono to Consolas.</p></div>
  </div>
</section>

<section id="ads">
  <h2>06 &middot; Four ad formats, Direction D</h2>
  <p class="lede">These are layout mocks, not approved copy, and none of them contains a number. Ink is the default ground. Paper is for LinkedIn and anything that sits next to a document.</p>
  ${ads}
  <h3 style="font-family:var(--display);font-weight:600;font-size:22px;margin:36px 0 0">Brand photo &times;4: shot briefs, not photos</h3>
  <div class="photos">${photo}</div>
</section>

<section id="motion">
  <h2>07 &middot; Logo motion: the reel end card</h2>
  <p class="lede">The ledger rule draws, steps up once, and the name rises out of it. It lasts 2.4 seconds, then holds. There is no bounce, glow or particles, because the brand is calm. The standalone file is <code>animation/endcard-ledger-9x16.svg</code>. The frame spec is in the README.</p>
  <div class="anim">
    <div>${endcard("ec1")}<button class="replay" type="button" onclick="(function(){var a=document.getElementById('ec1');var b=a.cloneNode(true);a.parentNode.replaceChild(b,a);})()">Replay</button></div>
    <div class="tablewrap"><table class="frames"><thead><tr><th>Frames @30fps</th><th>Time</th><th>What moves</th><th>Easing</th></tr></thead><tbody>
      <tr><td>0&ndash;6</td><td>0.00&ndash;0.20s</td><td>Ink holds. A beat of nothing after the last cut.</td><td>&mdash;</td></tr>
      <tr><td>6&ndash;32</td><td>0.20&ndash;1.05s</td><td>The Signal Green ledger rule draws left to right, climbs the step, and finishes.</td><td>cubic-bezier(.65,0,.35,1)</td></tr>
      <tr><td>18&ndash;41</td><td>0.60&ndash;1.35s</td><td>"Auctus" rises half a cap height out from behind the rule (clipped at the rule) as it fades from 0 to 1.</td><td>cubic-bezier(.2,.7,.2,1)</td></tr>
      <tr><td>36&ndash;53</td><td>1.20&ndash;1.75s</td><td>SYSTEMS &amp; OPS fades in.</td><td>ease-out</td></tr>
      <tr><td>57&ndash;71</td><td>1.90&ndash;2.35s</td><td>The URL fades in, set in JetBrains Mono.</td><td>ease-out</td></tr>
      <tr><td>72&ndash;105</td><td>2.40&ndash;3.50s</td><td>Hold the final frame. The total card is 3.5s.</td><td>&mdash;</td></tr>
    </tbody></table></div>
  </div>
</section>

<section id="decide">
  <h2>08 &middot; What Kenneth decides</h2>
  <ol class="dec">
    <li><strong>Pick the direction.</strong> D (Ledger) is recommended. C (Handoff) is the runner-up if you want a symbol-first brand for IG. The one sensible hybrid is the D wordmark with the C sub-mark.</li>
    <li><strong>Retire brass and gold.</strong> One accent family (green) across the site, portal and reels. The reels' gold is Alt. Ego's color.</li>
    <li><strong>Approve the Ledger Green shift</strong> from #0F7A45 to #0D6F3F (it passes AA on Paper). It's a one-token change on the site.</li>
    <li><strong>Replace the traced wordmark and the three-bar favicon</strong> on the live site with the chosen set. That's a site change, so it's your call, not this proposal's.</li>
    <li><strong>Swap Inter for Instrument Sans in the reel templates</strong> so the brand runs on one sans.</li>
  </ol>
</section>
</main>
<footer class="wrap">Generated by build/gen.mjs + build/sheet.mjs. Fonts embedded as Latin subsets (SIL OFL 1.1). Proposal only: nothing on the live site, portal or reels was changed.</footer>
</body></html>`;
fs.writeFileSync(path.join(root, "SHEET.html"), html);
console.log("SHEET.html", Math.round(html.length / 1024) + " KB");
