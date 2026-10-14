// Reel B (2026-10-14, angle "what a type gets hired for", keyword lever): "what a Magician actually gets hired to do."
// Rebuilt in the os/altego/reels family after Kenneth rejected the Reel Studio card version ("they look like auctus").
// Scene: a SYSTEMS NETWORK drawn in SVG. One node is pressed and the lit state spreads through the whole graph (the lever),
// then three rings light in turn: STRATEGY, SYSTEMS, TECHNOLOGY (ARCHETYPE_CAREER_TRACKS.magician.areas, verbatim), then
// the network goes cold for the shadow (the Manipulator), end card = House of the Hidden Lever + motto. DARK grade, violet
// accent (Astra). Copy sources (alt-ego-app.html, read-only): house_desc "not through force but by pressing the right
// point at the right moment"; career blurb "Magicians look for leverage points others miss"; reveal_line "The people inside
// them have started to look like variables"; house + house_motto verbatim. No $ figures, no job-feed claim.
import { END_HTML } from './common.mjs';

export const SEGS = [['hook', 105], ['net', 90], ['hired', 90], ['shadow', 72], ['end', 93]]; // 450f = 15.0s

const COLS = 6, ROWS = 10;
const rnd = (i) => ((Math.sin(i * 12.9898) * 43758.5453) % 1 + 1) % 1; // deterministic
const nodes = [];
for (let r = 0; r < ROWS; r++) for (let c = 0; c < COLS; c++) {
  const i = r * COLS + c;
  nodes.push([150 + c * 156 + (rnd(i) - 0.5) * 80, 300 + r * 145 + (rnd(i + 99) - 0.5) * 70]);
}
const edges = [];
for (let r = 0; r < ROWS; r++) for (let c = 0; c < COLS; c++) {
  const i = r * COLS + c;
  if (c < COLS - 1) edges.push([i, i + 1]);
  if (r < ROWS - 1) edges.push([i, i + COLS]);
  if (c < COLS - 1 && r < ROWS - 1 && rnd(i + 7) > 0.55) edges.push([i, i + COLS + 1]);
}
const LEVER = 4 * COLS + 2; // row 4, col 2: sits below the text band
const PRESS = 18;            // frame within 'net' where the lever is pressed
const RING_AT = [8, 26, 44]; // frames within 'hired' where each ring lights
export const DATA = { nodes, edges, lever: LEVER, press: PRESS, ringAt: RING_AT };
export const SFX = [[(105 + PRESS) / 30, 987.77, 0.13, 10], ...RING_AT.map((k, j) => [(195 + k) / 30, [587.33, 739.99, 880.0][j], 0.1, 12])];

const svg = `<svg id="net" width="1080" height="1920" viewBox="0 0 1080 1920">
${edges.map(([a, b], j) => `<line id="e${j}" x1="${nodes[a][0].toFixed(1)}" y1="${nodes[a][1].toFixed(1)}" x2="${nodes[b][0].toFixed(1)}" y2="${nodes[b][1].toFixed(1)}"/>`).join('')}
${nodes.map(([x, y], i) => `<circle id="n${i}" cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="6"/>`).join('')}
<circle id="halo" cx="${nodes[LEVER][0].toFixed(1)}" cy="${nodes[LEVER][1].toFixed(1)}" r="60"/>
</svg>`;

export const css = `
:root{--bg:#0B0A12}
#bg{position:absolute;inset:0;background:radial-gradient(ellipse 900px 1100px at 50% 52%,rgba(157,127,255,.16),rgba(11,10,18,0) 70%),#0B0A12}
#net{position:absolute;left:0;top:0}
#net line{stroke:rgba(242,239,250,.10);stroke-width:2}
#net circle{fill:rgba(242,239,250,.35)}
#net #halo{fill:none;stroke:#9D7FFF;stroke-width:3;opacity:0}
#scrim{position:absolute;left:0;right:0;top:360px;height:470px;display:none;
  background:linear-gradient(180deg,rgba(11,10,18,0),rgba(11,10,18,.88) 22%,rgba(11,10,18,.88) 78%,rgba(11,10,18,0))}
#hook .hw{top:640px}
#txt{position:absolute;inset:0;display:none}
#txt .kick{position:absolute;top:470px;left:90px;right:90px;text-align:center;color:#9D7FFF;font-size:26px;letter-spacing:.14em;white-space:nowrap}
#txt .l{position:absolute;top:540px;left:100px;right:100px;text-align:center;font:500 66px/1.18 'IT';color:#fff}
#rings{position:absolute;inset:0;display:none}
#rings .rg{position:absolute;top:1000px;width:200px;height:200px;margin-left:-100px;border-radius:50%;
  border:3px solid rgba(242,239,250,.28)}
#rings .rg.on{border-color:#9D7FFF;background:radial-gradient(circle,rgba(157,127,255,.30),rgba(157,127,255,.06) 70%);
  box-shadow:0 0 60px rgba(157,127,255,.55)}
#rings .lb{position:absolute;top:1240px;width:300px;margin-left:-150px;text-align:center;font:400 24px/1 'Mi';letter-spacing:.14em;color:rgba(242,239,250,.4)}
#rings .lb.on{color:#F2EFFA}
#rings .ln{position:absolute;top:1100px;left:350px;width:380px;height:2px;background:rgba(242,239,250,.15)}
#end{color:#F2EFFA;background:rgba(11,10,18,.9)}
#end .endq{top:560px}
#end .hk{color:#9D7FFF}
#end em{font-size:92px;line-height:1.05}
`;

export const body = `<div id="bg"></div>${svg}<div id="scrim"></div>
<div id="txt"><div class="kick"></div><div class="l"></div></div>
<div id="rings"><div class="ln"></div>
  ${['STRATEGY', 'SYSTEMS', 'TECHNOLOGY'].map((t, j) => `<div class="rg" id="g${j}" style="left:${250 + j * 290}px"></div><div class="lb" id="b${j}" style="left:${250 + j * 290}px">${t}</div>`).join('')}
</div>
<div id="hook" class="layer"><div class="hw"><span class="cap">what a Magician actually gets hired to do. if you always spot the lever everyone else walks past, read this.</span></div></div>
${END_HTML('<span class="hk">HOUSE OF THE HIDDEN LEVER</span><em>Transform the rules.</em>')}`;

export function apply(st, D) {
  show(st.id === 'hook' || st.id === 'end' ? st.id : '__none');
  const f = st.f, [lx, ly] = D.nodes[D.lever];
  // lit radius: grows from the lever after the press; stays fully lit through hired + end; cold in the shadow
  let R = -1;
  if (st.id === 'net') R = st.k < D.press ? -1 : 1700 * E((st.k - D.press) / 55);
  if (st.id === 'hired' || st.id === 'end') R = 9999;
  const lit = (i) => Math.hypot(D.nodes[i][0] - lx, D.nodes[i][1] - ly) <= R;
  const net = document.getElementById('net');
  net.style.opacity = st.id === 'hook' ? '0.55' : st.id === 'hired' ? '0.22' : st.id === 'end' ? '0.5' : '1';
  for (let i = 0; i < D.nodes.length; i++) {
    const n = document.getElementById('n' + i), on = lit(i);
    const dx = Math.sin(f / 37 + i) * 5, dy = Math.cos(f / 43 + i * 1.7) * 5;
    n.setAttribute('transform', `translate(${dx.toFixed(1)},${dy.toFixed(1)})`);
    n.setAttribute('r', i === D.lever && st.id === 'net' ? '12' : on ? '9' : '6');
    n.style.fill = i === D.lever && st.id === 'net' ? '#F2EFFA' : on ? '#9D7FFF' : st.id === 'shadow' ? 'rgba(242,239,250,.18)' : 'rgba(242,239,250,.35)';
  }
  for (let j = 0; j < D.edges.length; j++) {
    const [a, b] = D.edges[j], e = document.getElementById('e' + j);
    e.style.stroke = lit(a) && lit(b) ? 'rgba(157,127,255,.55)' : st.id === 'shadow' ? 'rgba(242,239,250,.05)' : 'rgba(242,239,250,.10)';
  }
  const halo = document.getElementById('halo');
  if (st.id === 'net') {
    // a ring closes onto the lever, then rings out once on the press
    const pre = st.k < D.press, q = pre ? E(st.k / D.press) : E((st.k - D.press) / 20);
    halo.setAttribute('r', pre ? (90 - 70 * q).toFixed(1) : (20 + 160 * q).toFixed(1));
    halo.style.opacity = String(pre ? 0.4 + 0.6 * q : 1 - q);
  } else halo.style.opacity = '0';
  document.getElementById('scrim').style.display = st.id === 'net' || st.id === 'hired' || st.id === 'shadow' ? 'block' : 'none';
  const txt = document.getElementById('txt'), kick = txt.querySelector('.kick'), l = txt.querySelector('.l');
  txt.style.display = st.id === 'net' || st.id === 'hired' || st.id === 'shadow' ? 'block' : 'none';
  if (st.id === 'net') { kick.textContent = 'THE MAGICIAN'; l.innerHTML = 'Not through force.<br>The right point, at the right moment.'; }
  if (st.id === 'hired') { kick.textContent = 'WHAT A MAGICIAN GETS HIRED FOR'; l.innerHTML = 'The leverage points<br>others miss.'; }
  if (st.id === 'shadow') { kick.textContent = 'THE SHADOW · THE MANIPULATOR'; l.innerHTML = 'Until the people inside the system<br>start to look like variables.'; }
  if (st.id === 'net' || st.id === 'hired' || st.id === 'shadow') l.style.transform = `translateY(${(1 - E(st.k / 6)) * 20}px)`;
  const rings = document.getElementById('rings');
  rings.style.display = st.id === 'hired' ? 'block' : 'none';
  if (st.id === 'hired') for (let j = 0; j < 3; j++) {
    const on = st.k >= D.ringAt[j];
    const g = document.getElementById('g' + j);
    g.className = 'rg' + (on ? ' on' : '');
    g.style.transform = `scale(${on ? 1 + 0.12 * (1 - E((st.k - D.ringAt[j]) / 8)) : 0.92})`;
    document.getElementById('b' + j).className = 'lb' + (on ? ' on' : '');
  }
  if (st.id === 'end') document.querySelector('#end .endmk').style.transform = `scale(${0.92 + 0.08 * E(st.k / 10)})`;
}
