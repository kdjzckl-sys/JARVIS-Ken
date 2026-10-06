// Alt. Ego brand kit: every logo PNG, social asset and mockup sheet from the live SVGs.
// Run:  node os/altego/brand-lab/kit/build.mjs
// Source of truth = Alt.-Ego-/assets/brand/*.svg. Change the mark there (source/build.js), rerun this.
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
import { fileURLToPath, pathToFileURL } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const ALTEGO = process.env.ALTEGO_ROOT || 'C:/Users/lionelke/Downloads/Alt.-Ego-';
const BRAND = path.join(ALTEGO, 'assets/brand');
const OUT = path.join(HERE, 'out');
const BUILD = path.join(HERE, '_build');
const COPY_TO = process.env.KIT_COPY_TO || 'C:/Users/lionelke/Downloads/altego-brand';
const { chromium } = createRequire(path.join(ALTEGO, 'server/package.json'))('playwright');

// ---- tokens (BRAND.md) ----
const C = { ink: '#0B0A12', paper: '#F2EFFA', violet: '#9D7FFF', violetDeep: '#6B4FE8', cyan: '#6FE2FF', gold: '#E8B84B', goldOnPaper: '#B8862A' };

// ---- SVG loader: inline, recolourable ----
function load(name) {
  const s = fs.readFileSync(path.join(BRAND, name), 'utf8');
  const vb = s.match(/viewBox="([^"]+)"/)[1];
  const inner = s.replace(/^[\s\S]*?<svg[^>]*>/, '').replace(/<\/svg>\s*$/, '').replace(/<title>[\s\S]*?<\/title>/, '');
  return { vb, inner };
}
const SV = { mark: load('logo-mark.svg'), horiz: load('logo.svg'), stack: load('logo-tagline.svg'), compact: load('logo-compact.svg') };
// tag colour applies to the 3rd path of the stacked lockup (the tagline) at full opacity
let SVG_N = 0;
function svg(kind, { color = C.paper, tag = C.gold, style = '' } = {}) {
  const { vb, inner } = SV[kind];
  const id = `s${++SVG_N}`;
  const tagCss = kind === 'stack' ? `<style>.${id} path:nth-of-type(3){fill:${tag};fill-opacity:1}</style>` : '';
  return `${tagCss}<svg class="${id}" xmlns="http://www.w3.org/2000/svg" viewBox="${vb}" style="color:${color};display:block;${style}">${inner}</svg>`;
}

const FONT = pathToFileURL(path.join(BRAND, 'source')).href;
const BASE_CSS = `
@font-face{font-family:'Inter Tight';font-weight:400;src:url('${FONT}/InterTight-400.ttf')}
@font-face{font-family:'Inter Tight';font-weight:500;src:url('${FONT}/InterTight-500.ttf')}
@font-face{font-family:'Michroma';font-weight:400;src:url('${FONT}/Michroma-Regular.ttf')}
.wm{font-family:'Michroma',sans-serif;font-weight:400;letter-spacing:.16em}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Inter Tight',system-ui,sans-serif;-webkit-font-smoothing:antialiased}
.glow{background:radial-gradient(60% 60% at 50% 45%,rgba(157,127,255,.32),rgba(111,226,255,.10) 55%,transparent 75%),${C.ink}}
`;
const page = (body, css = '', bg = 'transparent') =>
  `<!doctype html><html><head><meta charset="utf-8"><style>${BASE_CSS}html,body{background:${bg}}${css}</style></head><body>${body}</body></html>`;

// =====================================================================
// 1. LOGOS (single assets)
// =====================================================================
const centered = (w, h, inner, bg, pad) => page(
  `<div style="width:${w}px;height:${h}px;display:flex;align-items:center;justify-content:center;padding:${pad}px">${inner}</div>`, '', bg);

const LOGOS = [];
const add = (dir, name, w, h, html, transparent = false) => LOGOS.push({ dir, name, w, h, html, transparent });
// stacked lockup (mark / ALT. EGO / CHASING GREATNESS)
add('logos', 'lockup-stacked-on-ink', 2048, 2048, centered(2048, 2048, svg('stack', { style: 'width:100%;height:100%' }), C.ink, 300));
add('logos', 'lockup-stacked-on-paper', 2048, 2048, centered(2048, 2048, svg('stack', { color: C.ink, tag: C.goldOnPaper, style: 'width:100%;height:100%' }), C.paper, 300));
add('logos', 'lockup-stacked-on-glow', 2048, 2048, page(`<div class="glow" style="width:2048px;height:2048px;display:flex;align-items:center;justify-content:center;padding:300px">${svg('stack', { style: 'width:100%;height:100%' })}</div>`));
add('logos', 'lockup-stacked-paper-transparent', 2048, 2048, centered(2048, 2048, svg('stack', { style: 'width:100%;height:100%' }), 'transparent', 120), true);
add('logos', 'lockup-stacked-ink-transparent', 2048, 2048, centered(2048, 2048, svg('stack', { color: C.ink, tag: C.goldOnPaper, style: 'width:100%;height:100%' }), 'transparent', 120), true);
// horizontal lockup (mark + ALT. EGO)
add('logos', 'lockup-horizontal-paper-transparent', 2400, 800, centered(2400, 800, svg('horiz', { style: 'width:100%;height:100%' }), 'transparent', 100), true);
add('logos', 'lockup-horizontal-ink-transparent', 2400, 800, centered(2400, 800, svg('horiz', { color: C.ink, style: 'width:100%;height:100%' }), 'transparent', 100), true);
add('logos', 'lockup-horizontal-on-ink', 2400, 800, centered(2400, 800, svg('horiz', { style: 'width:100%;height:100%' }), C.ink, 140));
// mark alone
add('logos', 'mark-paper-transparent', 1024, 1024, centered(1024, 1024, svg('mark', { style: 'width:100%;height:100%' }), 'transparent', 60), true);
add('logos', 'mark-ink-transparent', 1024, 1024, centered(1024, 1024, svg('mark', { color: C.ink, style: 'width:100%;height:100%' }), 'transparent', 60), true);
add('logos', 'mark-violet-transparent', 1024, 1024, centered(1024, 1024, svg('mark', { color: C.violet, style: 'width:100%;height:100%' }), 'transparent', 60), true);
add('logos', 'mark-gold-transparent', 1024, 1024, centered(1024, 1024, svg('mark', { color: C.gold, style: 'width:100%;height:100%' }), 'transparent', 60), true);
// avatars (circle-safe: mark sits inside the inscribed circle)
add('logos', 'avatar-ink', 1080, 1080, centered(1080, 1080, svg('mark', { style: 'width:100%;height:100%' }), C.ink, 250));
add('logos', 'avatar-glow', 1080, 1080, page(`<div class="glow" style="width:1080px;height:1080px;display:flex;align-items:center;justify-content:center;padding:250px">${svg('mark', { style: 'width:100%;height:100%' })}</div>`));
add('logos', 'avatar-paper', 1080, 1080, centered(1080, 1080, svg('mark', { color: C.ink, style: 'width:100%;height:100%' }), C.paper, 250));
add('logos', 'avatar-violet', 1080, 1080, centered(1080, 1080, svg('mark', { style: 'width:100%;height:100%' }), C.violetDeep, 250));
// app icon (square master; the OS applies the mask)
add('logos', 'app-icon-glow-1024', 1024, 1024, page(`<div class="glow" style="width:1024px;height:1024px;display:flex;align-items:center;justify-content:center;padding:200px">${svg('mark', { style: 'width:100%;height:100%' })}</div>`));

// =====================================================================
// 2. SOCIAL (sized for the platform)
// =====================================================================
const SOCIAL = [];
const glowWide = `background:radial-gradient(45% 90% at 22% 50%,rgba(157,127,255,.30),transparent 70%),radial-gradient(40% 80% at 85% 60%,rgba(111,226,255,.10),transparent 70%),${C.ink}`;
SOCIAL.push({ name: 'linkedin-banner-1584x396', w: 1584, h: 396, html: page(`
<div style="width:1584px;height:396px;${glowWide};display:flex;align-items:center;justify-content:space-between;padding:0 110px 0 360px">
  <div style="width:360px">${svg('horiz', { style: 'width:100%' })}</div>
  <div style="text-align:right;color:${C.paper}">
    <div style="font-size:30px;font-weight:500;letter-spacing:.01em;white-space:nowrap">Know yourself. Build yourself. Prove yourself.</div>
    <div style="margin-top:14px;font-size:18px;letter-spacing:.42em;color:${C.gold}">CHASING GREATNESS</div>
    <div style="margin-top:22px;font-size:20px;color:rgba(242,239,250,.6)">Friends beta · alt-ego.org</div>
  </div>
</div>`) });
SOCIAL.push({ name: 'x-header-1500x500', w: 1500, h: 500, html: page(`
<div style="width:1500px;height:500px;${glowWide};display:flex;align-items:center;justify-content:center;gap:90px">
  <div style="width:240px">${svg('mark', { style: 'width:100%' })}</div>
  <div style="color:${C.paper}"><div class="wm" style="font-size:52px">ALT. EGO</div>
  <div style="margin-top:16px;font-size:22px;letter-spacing:.42em;color:${C.gold}">CHASING GREATNESS</div></div>
</div>`) });
SOCIAL.push({ name: 'ig-story-beta-1080x1920', w: 1080, h: 1920, html: page(`
<div class="glow" style="width:1080px;height:1920px;display:flex;flex-direction:column;align-items:center;justify-content:center;color:${C.paper};text-align:center">
  <div style="width:560px">${svg('stack', { style: 'width:100%' })}</div>
  <div style="margin-top:150px;font-size:58px;font-weight:500;line-height:1.2">Friends beta<br>is open.</div>
  <div style="margin-top:36px;font-size:30px;color:rgba(242,239,250,.65)">Take the test. Tell me what's wrong with it.</div>
  <div style="margin-top:90px;padding:22px 48px;border:2px solid rgba(242,239,250,.4);border-radius:999px;font-size:30px;letter-spacing:.06em">alt-ego.org</div>
</div>`) });
SOCIAL.push({ name: 'ig-post-beta-1080x1350', w: 1080, h: 1350, html: page(`
<div style="width:1080px;height:1350px;background:${C.ink};display:flex;flex-direction:column;justify-content:space-between;padding:110px 100px;color:${C.paper}">
  <div style="width:110px">${svg('mark', { style: 'width:100%' })}</div>
  <div><div style="font-size:96px;font-weight:500;line-height:1.05">Know yourself.<br>Build yourself.<br>Prove yourself.</div>
  <div style="margin-top:48px;font-size:24px;letter-spacing:.42em;color:${C.gold}">CHASING GREATNESS</div></div>
  <div style="font-size:28px;color:rgba(242,239,250,.6)">Friends beta · alt-ego.org</div>
</div>`) });
SOCIAL.push({ name: 'link-preview-1200x630', w: 1200, h: 630, html: centered(1200, 630, svg('stack', { style: 'height:500px;width:auto' }), '#06070b', 0) });

// =====================================================================
// 3. MOCKUP SHEETS (Unity-style: dark presentation boards, 1100 wide @2x)
// =====================================================================
const SHEET_CSS = `
body{background:#0A0A0F;color:${C.paper}}
.wrap{width:1100px;padding:56px 32px 48px}
.kicker{font-size:12px;font-weight:500;letter-spacing:.32em;color:${C.gold}}
h1{font-size:64px;font-weight:500;letter-spacing:.04em;margin-top:14px;line-height:1}
.sub{margin-top:14px;font-size:12px;letter-spacing:.3em;color:rgba(242,239,250,.5)}
.lab{font-size:12px;letter-spacing:.3em;color:rgba(242,239,250,.45);margin:44px 0 16px}
.card{background:#14131B;border:1px solid #23222C;border-radius:4px;overflow:hidden}
.cap{padding:14px 16px;border-top:1px solid #23222C;font-size:10.5px;letter-spacing:.24em;color:rgba(242,239,250,.55);line-height:1.6}
.stage{display:flex;align-items:center;justify-content:center;position:relative}
.note{margin-top:22px;font-size:11px;color:rgba(242,239,250,.4);line-height:1.6}
`;
const sheet = (kicker, title, sub, body) => page(`<div class="wrap"><div class="kicker">${kicker}</div><h1>${title}</h1><div class="sub">${sub}</div>${body}</div>`, SHEET_CSS, '#0A0A0F');

// garments, drawn flat in SVG
const tee = (fill, shade, print, printBox) => `
<svg viewBox="0 0 400 420" style="width:100%;height:100%;overflow:visible">
  <defs><linearGradient id="g${fill.slice(1)}" x1="0" x2="1"><stop offset="0" stop-color="${shade}"/><stop offset=".18" stop-color="${fill}"/><stop offset=".82" stop-color="${fill}"/><stop offset="1" stop-color="${shade}"/></linearGradient></defs>
  <path d="M138 18 Q200 62 262 18 L370 66 Q378 70 375 78 L340 158 Q336 165 328 162 L292 146 L292 400 Q292 410 282 410 L118 410 Q108 410 108 400 L108 146 L72 162 Q64 165 60 158 L25 78 Q22 70 30 66 Z" fill="url(#g${fill.slice(1)})"/>
  <path d="M138 18 Q200 62 262 18" fill="none" stroke="${shade}" stroke-width="7"/>
  <foreignObject x="${printBox[0]}" y="${printBox[1]}" width="${printBox[2]}" height="${printBox[3]}"><div xmlns="http://www.w3.org/1999/xhtml" style="width:100%;height:100%;display:flex;align-items:center;justify-content:center">${print}</div></foreignObject>
</svg>`;
const hoodieBack = (fill, shade, print) => `
<svg viewBox="0 0 400 440" style="width:100%;height:100%">
  <path d="M130 40 Q200 -10 270 40 L372 92 Q380 96 378 106 L352 300 Q350 310 340 308 L300 300 L300 420 Q300 430 290 430 L110 430 Q100 430 100 420 L100 300 L60 308 Q50 310 48 300 L22 106 Q20 96 28 92 Z" fill="${fill}"/>
  <path d="M128 44 Q200 4 272 44 Q284 118 200 132 Q116 118 128 44 Z" fill="${fill}" stroke="${shade}" stroke-width="5"/>
  <path d="M150 52 Q200 30 250 52 Q252 96 200 104 Q148 96 150 52 Z" fill="${shade}" opacity=".55"/>
  <rect x="44" y="284" width="46" height="22" rx="6" fill="${shade}" transform="rotate(-6 67 295)"/><rect x="310" y="284" width="46" height="22" rx="6" fill="${shade}" transform="rotate(6 333 295)"/>
  <rect x="100" y="400" width="200" height="30" rx="6" fill="${shade}"/>
  <foreignObject x="120" y="150" width="160" height="200"><div xmlns="http://www.w3.org/1999/xhtml" style="width:100%;height:100%;display:flex;align-items:center;justify-content:center">${print}</div></foreignObject>
</svg>`;
const cap = (fill, shade, print) => `
<svg viewBox="0 0 400 300" style="width:100%;height:100%">
  <path d="M60 210 Q60 60 200 50 Q340 60 340 210 Z" fill="${fill}"/>
  <path d="M200 50 L200 210" stroke="${shade}" stroke-width="2" opacity=".6"/>
  <circle cx="200" cy="54" r="7" fill="${shade}"/>
  <path d="M40 212 Q200 180 360 212 Q370 250 330 262 Q200 236 70 262 Q30 250 40 212 Z" fill="${shade}"/>
  <foreignObject x="160" y="105" width="80" height="80"><div xmlns="http://www.w3.org/1999/xhtml" style="width:100%;height:100%;display:flex;align-items:center;justify-content:center">${print}</div></foreignObject>
</svg>`;
const tile = (inner, h = 330) => `<div class="stage" style="height:${h}px">${inner}</div>`;

const apparel = sheet('MERCH · CONCEPT', 'APPAREL', 'ALT. EGO · CHASING GREATNESS', `
<div class="lab">TEES</div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:20px">
  <div class="card">${tile(`<div style="width:300px;height:315px">${tee('#2B2A35', '#1C1B24', `<div style="width:100%">${svg('stack', { style: 'width:100%' })}</div>`, [135, 95, 130, 140])}</div>`, 360)}<div class="cap">INK TEE · CENTRE CHEST · STACKED LOCKUP, GOLD TAGLINE</div></div>
  <div class="card">${tile(`<div style="width:300px;height:315px">${tee('#ECE8F4', '#C9C4D6', `<div style="width:100%">${svg('mark', { color: C.ink, style: 'width:100%' })}</div>`, [236, 96, 30, 30])}</div>`, 360)}<div class="cap">PAPER TEE · LEFT CHEST, 2.5IN · MARK ONLY</div></div>
</div>
<div class="lab">HOODIE + CAP</div>
<div style="display:grid;grid-template-columns:1.3fr 1fr;gap:20px">
  <div class="card">${tile(`<div style="width:320px;height:350px">${hoodieBack('#2B2A35', '#1C1B24', `<div style="width:100%">${svg('stack', { style: 'width:100%' })}</div>`)}</div>`, 380)}<div class="cap">INK HOODIE · BACK PRINT, 11IN · STACKED LOCKUP</div></div>
  <div class="card">${tile(`<div style="width:300px;height:225px">${cap('#2B2A35', '#1C1B24', `<div style="width:70px">${svg('mark', { color: C.gold, style: 'width:100%' })}</div>`)}</div>`, 380)}<div class="cap">INK CAP · FRONT · GOLD MARK EMBROIDERY</div></div>
</div>
<div class="note">Flat concept renders, not photographs. Print sizes are starting points for a vendor proof.</div>`);

const igTiles = [
  `<div style="background:${C.ink};width:100%;height:100%;display:flex;align-items:center;justify-content:center"><div style="width:44%">${svg('mark', { style: 'width:100%' })}</div></div>`,
  `<div style="background:${C.ink};width:100%;height:100%;display:flex;align-items:center;justify-content:center;text-align:center;font-size:24px;font-weight:500;line-height:1.1">KNOW<br>YOURSELF.</div>`,
  `<div class="glow" style="width:100%;height:100%;display:flex;align-items:center;justify-content:center"><div style="width:62%">${svg('stack', { style: 'width:100%' })}</div></div>`,
  `<div style="background:${C.paper};color:${C.ink};width:100%;height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center"><div style="font-size:24px;font-weight:500;line-height:1.1">FRIENDS<br>BETA</div><div style="margin-top:10px;font-size:10px;letter-spacing:.3em;color:${C.goldOnPaper}">OPEN NOW</div></div>`,
  `<div style="background:${C.ink};width:100%;height:100%;display:flex;align-items:center;justify-content:center;text-align:center;font-size:24px;font-weight:500;line-height:1.1">BUILD<br>YOURSELF.</div>`,
  `<div style="background:${C.violetDeep};width:100%;height:100%;display:flex;align-items:center;justify-content:center"><div style="width:44%">${svg('mark', { style: 'width:100%' })}</div></div>`,
  `<div style="background:${C.ink};width:100%;height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center"><div style="font-size:42px;font-weight:500;color:${C.gold}">01</div><div style="margin-top:8px;font-size:10px;letter-spacing:.3em">FIRST COHORT</div></div>`,
  `<div style="background:${C.ink};width:100%;height:100%;display:flex;align-items:center;justify-content:center;text-align:center;font-size:24px;font-weight:500;line-height:1.1">PROVE<br>YOURSELF.</div>`,
  `<div style="background:${C.paper};width:100%;height:100%;display:flex;align-items:center;justify-content:center"><div style="width:44%">${svg('mark', { color: C.ink, style: 'width:100%' })}</div></div>`,
];
const instagram = sheet('SOCIAL · CONCEPT', 'INSTAGRAM', '@ALTDOTEGO · PROFILE + GRID', `
<div style="display:grid;grid-template-columns:1fr 360px;gap:24px;margin-top:44px">
  <div style="background:#fff;color:#111;border-radius:4px;overflow:hidden">
    <div style="display:flex;gap:28px;align-items:center;padding:24px 24px 12px">
      <div class="glow" style="width:96px;height:96px;border-radius:50%;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 3px #fff,0 0 0 5px ${C.violet}"><div style="width:52%">${svg('mark', { style: 'width:100%' })}</div></div>
      <div><div style="font-size:19px;font-weight:500">altdotego</div>
      <div style="display:flex;gap:26px;margin-top:10px;font-size:14px"><span><b>9</b> posts</span><span><b>—</b> followers</span><span><b>—</b> following</span></div></div>
    </div>
    <div style="padding:4px 24px 16px;font-size:14px;line-height:1.5"><b>Alt. Ego</b><br><span style="color:#777">App</span><br>Know yourself. Build yourself. Prove yourself.<br>Chasing Greatness.<br><span style="color:#00376b;font-weight:500">alt-ego.org</span></div>
    <div style="display:flex;border-top:1px solid #ddd;font-size:11px;letter-spacing:.14em;text-align:center"><div style="flex:1;padding:11px;border-top:1.5px solid #111;margin-top:-1px;font-weight:500">POSTS</div><div style="flex:1;padding:11px;color:#999">REELS</div><div style="flex:1;padding:11px;color:#999">TAGGED</div></div>
    <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:2px;color:${C.paper}">${igTiles.map(t => `<div style="aspect-ratio:1">${t}</div>`).join('')}</div>
  </div>
  <div>
    <div style="font-size:12px;letter-spacing:.3em;color:rgba(242,239,250,.45);margin-bottom:16px">STORY</div>
    <div style="width:360px;height:640px;border-radius:18px;overflow:hidden;border:1px solid #23222C">
      <div class="glow" style="width:100%;height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center">
        <div style="width:190px">${svg('stack', { style: 'width:100%' })}</div>
        <div style="margin-top:56px;font-size:22px;font-weight:500;line-height:1.2">Friends beta<br>is open.</div>
        <div style="margin-top:14px;font-size:12px;color:rgba(242,239,250,.65)">Take the test. Tell me what's wrong with it.</div>
        <div style="margin-top:34px;padding:9px 20px;border:1px solid rgba(242,239,250,.4);border-radius:999px;font-size:12px">alt-ego.org</div>
      </div>
    </div>
  </div>
</div>
<div class="note">Sample grid. Follower counts are left blank on purpose. Tiles use only brand copy already live on the site.</div>`);

const homeApps = ['Messages', 'Calendar', 'Photos', 'Camera', 'Notes', 'Maps', 'Music', 'Mail', 'Clock', 'Weather', 'Settings', 'Files'];
const appIcon = (size) => `<div class="glow" style="width:${size}px;height:${size}px;border-radius:${size * 0.225}px;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 1px rgba(255,255,255,.08)"><div style="width:58%">${svg('mark', { style: 'width:100%' })}</div></div>`;
const phone = (screen) => `<div style="width:300px;height:620px;border-radius:48px;background:#050508;padding:12px;box-shadow:0 0 0 2px #2A2934,0 30px 80px rgba(0,0,0,.6)"><div style="width:100%;height:100%;border-radius:38px;overflow:hidden;position:relative">${screen}<div style="position:absolute;top:10px;left:50%;transform:translateX(-50%);width:90px;height:26px;border-radius:20px;background:#000"></div></div></div>`;
const homeScreen = `<div style="width:100%;height:100%;background:linear-gradient(160deg,#2B2440,#0E1424 60%,#0B0A12);padding:64px 20px 0">
  <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:20px 12px">
    ${homeApps.slice(0, 7).map(a => `<div style="text-align:center"><div style="width:52px;height:52px;margin:0 auto;border-radius:12px;background:rgba(255,255,255,.14)"></div><div style="font-size:9.5px;margin-top:5px;color:rgba(255,255,255,.75)">${a}</div></div>`).join('')}
    <div style="text-align:center">${appIcon(52).replace('display:flex', 'margin:0 auto;display:flex')}<div style="font-size:9.5px;margin-top:5px;color:#fff">Alt. Ego</div></div>
    ${homeApps.slice(7).map(a => `<div style="text-align:center"><div style="width:52px;height:52px;margin:0 auto;border-radius:12px;background:rgba(255,255,255,.14)"></div><div style="font-size:9.5px;margin-top:5px;color:rgba(255,255,255,.75)">${a}</div></div>`).join('')}
  </div></div>`;
const splash = `<div class="glow" style="width:100%;height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center"><div style="width:150px">${svg('stack', { style: 'width:100%' })}</div></div>`;
const signIn = `<div style="width:100%;height:100%;background:${C.ink};display:flex;flex-direction:column;justify-content:space-between;padding:80px 26px 44px">
  <div style="width:150px">${svg('horiz', { style: 'width:100%' })}</div>
  <div><div style="font-size:30px;font-weight:500;line-height:1.15">Find out who<br>you really are.</div>
  <div style="margin-top:12px;font-size:12.5px;color:rgba(242,239,250,.6);line-height:1.5">An identity test, then a plan built around the result. About 10 minutes.</div></div>
  <div><div style="background:${C.paper};color:${C.ink};border-radius:12px;padding:14px;text-align:center;font-size:14px;font-weight:500">Start free</div>
  <div style="margin-top:12px;text-align:center;font-size:10px;letter-spacing:.38em;color:${C.gold}">CHASING GREATNESS</div></div></div>`;
const app = sheet('PRODUCT · CONCEPT', 'IN THE HAND', 'APP ICON · SPLASH · FIRST SCREEN', `
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:44px">
  <div class="card">${tile(phone(homeScreen), 680)}<div class="cap">HOME SCREEN · APP ICON, GLOW ON INK</div></div>
  <div class="card">${tile(phone(splash), 680)}<div class="cap">LAUNCH SPLASH · STACKED LOCKUP</div></div>
  <div class="card">${tile(phone(signIn), 680)}<div class="cap">FIRST SCREEN · HORIZONTAL LOCKUP</div></div>
</div>
<div class="lab">ICON SIZES</div>
<div class="card" style="display:flex;align-items:flex-end;gap:44px;padding:30px 36px">
  ${[180, 120, 87, 60, 40].map(s => `<div style="text-align:center">${appIcon(s)}<div style="margin-top:10px;font-size:10px;letter-spacing:.2em;color:rgba(242,239,250,.5)">${s}PX</div></div>`).join('')}
  <div style="margin-left:auto;font-size:11px;color:rgba(242,239,250,.45);line-height:1.6;max-width:260px">Screens are illustrations of the brand in place. The first screen copy matches the live landing page.</div>
</div>`);

const bannerSmall = `<div style="width:100%;aspect-ratio:1584/396;${glowWide.replace(/22%/, '22%')};display:flex;align-items:center;justify-content:space-between;padding:0 6% 0 27%">
  <div style="width:24%">${svg('horiz', { style: 'width:100%' })}</div>
  <div style="text-align:right;color:${C.paper}"><div style="font-size:15px;font-weight:500">Know yourself. Build yourself. Prove yourself.</div><div style="margin-top:6px;font-size:8px;letter-spacing:.42em;color:${C.gold}">CHASING GREATNESS</div></div></div>`;
const linkedin = sheet('WEB · CONCEPT', 'IN THE WILD', 'LINKEDIN · LINK PREVIEW · BUSINESS CARD', `
<div class="lab">LINKEDIN PROFILE HEADER</div>
<div style="background:#fff;border-radius:6px;overflow:hidden;color:#111">
  ${bannerSmall}
  <div style="padding:0 24px 22px;position:relative">
    <div style="width:118px;height:118px;border-radius:50%;background:#C9C4D6;border:4px solid #fff;margin-top:-62px;display:flex;align-items:center;justify-content:center;font-size:12px;color:#555">photo</div>
    <div style="margin-top:12px;font-size:22px;font-weight:500">Kenneth Lionel</div>
    <div style="font-size:14px;color:#444;margin-top:4px">Founder, Alt. Ego · Chasing Greatness</div>
  </div>
</div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:20px">
  <div><div class="lab">LINK PREVIEW (LIVE)</div>
    <div style="background:#fff;border-radius:6px;overflow:hidden;color:#111">
      <div style="background:#06070b;aspect-ratio:1200/630;display:flex;align-items:center;justify-content:center"><div style="height:80%">${svg('stack', { style: 'height:100%;width:auto' })}</div></div>
      <div style="padding:12px 14px"><div style="font-size:14px;font-weight:500">Alt. Ego: Chasing Greatness</div><div style="font-size:12px;color:#666;margin-top:3px">alt-ego.org</div></div>
    </div></div>
  <div><div class="lab">BUSINESS CARD · 3.5 × 2IN</div>
    <div style="display:flex;flex-direction:column;gap:14px">
      <div class="glow" style="aspect-ratio:3.5/2;border-radius:6px;display:flex;align-items:center;justify-content:center;box-shadow:0 12px 30px rgba(0,0,0,.5)"><div style="width:44%">${svg('horiz', { style: 'width:100%' })}</div></div>
      <div style="background:${C.paper};color:${C.ink};aspect-ratio:3.5/2;border-radius:6px;padding:24px 26px;display:flex;flex-direction:column;justify-content:space-between;box-shadow:0 12px 30px rgba(0,0,0,.5)">
        <div style="width:30px">${svg('mark', { color: C.ink, style: 'width:100%' })}</div>
        <div><div style="font-size:17px;font-weight:500">Kenneth Lionel</div><div style="font-size:11px;color:#555;margin-top:3px">Founder</div>
        <div style="margin-top:12px;font-size:11px">alt-ego.org</div>
        <div style="margin-top:8px;font-size:7.5px;letter-spacing:.42em;color:${C.goldOnPaper}">CHASING GREATNESS</div></div>
      </div>
    </div></div>
</div>`);

// logo overview sheet (the "board")
const sw = (bg, inner, label, border = false) => `<div><div style="background:${bg};height:190px;border-radius:4px;display:flex;align-items:center;justify-content:center;${border ? 'border:1px solid #23222C' : ''}">${inner}</div><div style="margin-top:10px;font-size:10px;letter-spacing:.22em;color:rgba(242,239,250,.5)">${label}</div></div>`;
const checker = `repeating-conic-gradient(#1E1D26 0 25%,#16151D 0 50%) 50%/20px 20px`;
const board = sheet('BRAND · v0 · 2026-10-05', 'THE MARK', 'LEAP FIGURE · INTER TIGHT · INK / PAPER / GOLD', `
<div class="lab">LOCKUPS</div>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:18px">
  ${sw(C.ink, `<div style="height:150px">${svg('stack', { style: 'height:100%;width:auto' })}</div>`, 'STACKED · ON INK', true)}
  ${sw(C.paper, `<div style="height:150px">${svg('stack', { color: C.ink, tag: C.goldOnPaper, style: 'height:100%;width:auto' })}</div>`, 'STACKED · ON PAPER')}
  ${sw('', `<div style="height:150px">${svg('stack', { style: 'height:100%;width:auto' })}</div>`, 'STACKED · ON GLOW').replace('background:;', 'background:radial-gradient(60% 60% at 50% 45%,rgba(157,127,255,.32),transparent 75%),#0B0A12;')}
  ${sw(C.ink, `<div style="width:76%">${svg('horiz', { style: 'width:100%' })}</div>`, 'HORIZONTAL · ON INK', true)}
  ${sw(C.paper, `<div style="width:76%">${svg('horiz', { color: C.ink, style: 'width:100%' })}</div>`, 'HORIZONTAL · ON PAPER')}
  ${sw(checker, `<div style="width:76%">${svg('horiz', { style: 'width:100%' })}</div>`, 'HORIZONTAL · TRANSPARENT')}
</div>
<div class="lab">MARK + AVATARS</div>
<div style="display:grid;grid-template-columns:repeat(6,1fr);gap:14px">
  ${[[C.ink, C.paper, 'PAPER'], [C.paper, C.ink, 'INK'], [C.ink, C.violet, 'VIOLET'], [C.ink, C.gold, 'GOLD']].map(([b, c, l]) => sw(b, `<div style="width:56%">${svg('mark', { color: c, style: 'width:100%' })}</div>`, 'MARK · ' + l, b === C.ink)).join('')}
  ${sw('#14131B', `<div class="glow" style="width:120px;height:120px;border-radius:50%;display:flex;align-items:center;justify-content:center"><div style="width:52%">${svg('mark', { style: 'width:100%' })}</div></div>`, 'AVATAR · GLOW', true)}
  ${sw('#14131B', appIcon(110), 'APP ICON', true)}
</div>
<div class="lab">COLOUR</div>
<div style="display:grid;grid-template-columns:repeat(6,1fr);gap:14px">
  ${[['INK', C.ink], ['PAPER', C.paper], ['VIOLET', C.violet], ['VIOLET DEEP', C.violetDeep], ['CYAN', C.cyan], ['GOLD', C.gold]].map(([n, h]) => `<div><div style="height:70px;border-radius:4px;background:${h};border:1px solid #23222C"></div><div style="margin-top:8px;font-size:10px;letter-spacing:.2em;color:rgba(242,239,250,.6)">${n}<br>${h}</div></div>`).join('')}
</div>
<div class="note">Gold once per composition, on the tagline. Clear space = 1 head diameter on every side. Stacked lockup no smaller than 160px wide; mark no smaller than 16px.</div>`);

const SHEETS = [['00-the-mark', board], ['01-apparel', apparel], ['02-instagram', instagram], ['03-in-the-hand', app], ['04-in-the-wild', linkedin]];

// =====================================================================
// RENDER
// =====================================================================
fs.rmSync(OUT, { recursive: true, force: true });
for (const d of ['logos', 'social', 'mockups']) fs.mkdirSync(path.join(OUT, d), { recursive: true });
fs.mkdirSync(BUILD, { recursive: true });

const browser = await chromium.launch();
async function shot(html, file, w, h, { transparent = false, scale = 1, fullPage = false } = {}) {
  const tmp = path.join(BUILD, path.basename(file, '.png') + '.html');
  fs.writeFileSync(tmp, html);
  const ctx = await browser.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: scale });
  const p = await ctx.newPage();
  await p.goto(pathToFileURL(tmp).href);
  await p.evaluate(() => document.fonts.ready);
  await p.screenshot({ path: file, omitBackground: transparent, fullPage });
  await ctx.close();
}
for (const l of LOGOS) await shot(l.html, path.join(OUT, l.dir, `altego-${l.name}.png`), l.w, l.h, { transparent: l.transparent });
for (const s of SOCIAL) await shot(s.html, path.join(OUT, 'social', `altego-${s.name}.png`), s.w, s.h);
for (const [n, html] of SHEETS) await shot(html, path.join(OUT, 'mockups', `altego-mockup-${n}.png`), 1100, 900, { scale: 2, fullPage: true });

// one PDF of every sheet
const pdfHtml = page(SHEETS.map(([, h]) => `<div style="page-break-after:always">${h.replace(/^[\s\S]*?<body>/, '').replace(/<\/body>[\s\S]*$/, '')}</div>`).join(''), SHEET_CSS + '@page{size:1100px 1500px;margin:0}', '#0A0A0F');
const pdfTmp = path.join(BUILD, 'all.html'); fs.writeFileSync(pdfTmp, pdfHtml);
{ const p = await browser.newPage(); await p.goto(pathToFileURL(pdfTmp).href); await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: path.join(OUT, 'altego-brand-kit.pdf'), printBackground: true, preferCSSPageSize: true }); await p.close(); }
await browser.close();
fs.rmSync(BUILD, { recursive: true, force: true });

// copy to Downloads
if (COPY_TO) { fs.rmSync(COPY_TO, { recursive: true, force: true }); fs.cpSync(OUT, COPY_TO, { recursive: true }); }
const count = d => fs.readdirSync(path.join(OUT, d)).length;
console.log(`logos ${count('logos')} · social ${count('social')} · mockups ${count('mockups')} · pdf 1 -> ${OUT}${COPY_TO ? ' + ' + COPY_TO : ''}`);
