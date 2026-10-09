// Reel: "you're a Creator if your camera roll is 4,000 unfinished ideas" (hook bank #4, Higher-Self).
// Visual: a wall of half-finished idea tiles (progress bars stuck short of 100%), then one tile finishes,
// then a 30-day line fills. Creator shadow (Perfectionist) and pathway (The Maker) are from the live engine.
import { END_HTML } from './common.mjs';

const COLS = 8, ROWS = 14;
// deterministic pseudo-random fill levels, all short of done
const lv = Array.from({ length: COLS * ROWS }, (_, i) => 0.12 + 0.7 * ((Math.sin(i * 12.9898) * 43758.5453) % 1 + 1) % 1);
export const DATA = {
  COLS, ROWS, lv, hero: 59,
  cards: [
    ['HIGHER-SELF', '4,000 ideas started.<br>Zero finished.'],
    ['THE SHADOW', 'It has a name:<br>the Perfectionist.'],
    ['YOUR PATHWAY · THE MAKER', 'Day 1: finish one small thing.'],
    ['30-DAY TRAJECTORY', 'Day 30: a body of work,<br>with dates on it.'],
  ],
};

const tiles = Array.from({ length: COLS * ROWS }, (_, i) => `<div class="t" id="t${i}"><i></i></div>`).join('');
export const css = `
:root{--bg:#070a0e}
#bg{position:absolute;inset:0;background:radial-gradient(ellipse 900px 1000px at 50% 48%,rgba(92,200,224,.18),rgba(7,10,14,0) 70%),#070a0e}
#grid{position:absolute;left:60px;top:150px;width:960px;display:grid;grid-template-columns:repeat(${COLS},1fr);gap:14px}
.t{height:100px;border-radius:10px;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.08);position:relative;overflow:hidden}
.t i{position:absolute;left:10px;right:10px;bottom:12px;height:6px;border-radius:3px;background:rgba(255,255,255,.08)}
.t i:after{content:'';position:absolute;left:0;top:0;bottom:0;width:var(--w);border-radius:3px;background:var(--c,rgba(92,200,224,.55))}
#scrim{position:absolute;left:0;right:0;top:520px;height:760px;background:linear-gradient(180deg,rgba(7,10,14,0),rgba(7,10,14,.86) 22%,rgba(7,10,14,.86) 78%,rgba(7,10,14,0));display:none}
#hook .hw{top:700px}
#card .kick{position:absolute;top:700px;width:100%;text-align:center;color:#5CC8E0}
#card .l{position:absolute;top:790px;left:100px;right:100px;text-align:center;font:500 72px/1.18 'IT';color:#fff}
#days{position:absolute;top:1080px;left:150px;right:150px;height:24px;display:none;justify-content:space-between}
#days b{width:18px;height:18px;border-radius:50%;background:rgba(255,255,255,.12)}
#end{color:#fff;background:#070a0e}
`;

export const body = `<div id="bg"></div><div id="grid">${tiles}</div><div id="scrim"></div>
<div id="hook" class="layer"><div class="hw"><span class="cap">you’re a Creator if your camera roll is 4,000 unfinished ideas and you’re starting a new one tonight.</span></div></div>
<div id="card" class="layer"><div class="kick"></div><div class="l"></div><div id="days">${'<b></b>'.repeat(30)}</div></div>
${END_HTML('Who you want to become,<br>as a week-by-week plan.')}`;

export function apply(st, D) {
  show(st.L);
  const n = D.COLS * D.ROWS, f = st.f;
  // tiles: slow drift of fill (never reaching 100%), dim down on the shadow card, the hero tile completes on card 3
  for (let i = 0; i < n; i++) {
    const t = document.getElementById('t' + i);
    let w = D.lv[i] + 0.04 * Math.sin(f / 18 + i);
    let op = 1, col = 'rgba(92,200,224,.55)';
    if (st.L === 'card' && st.i === 1) op = 0.35;
    if (st.L === 'card' && st.i >= 2) op = i === D.hero ? 1 : 0.18;
    if (i === D.hero && st.L === 'card' && st.i >= 2) { w = st.i === 2 ? D.lv[i] + (1 - D.lv[i]) * E(st.k / 30) : 1; col = '#5CC8E0'; t.style.borderColor = '#5CC8E0'; }
    else t.style.borderColor = 'rgba(255,255,255,.08)';
    t.style.opacity = String(op);
    t.firstChild.style.setProperty('--w', (Math.min(w, 1) * 100).toFixed(1) + '%');
    t.firstChild.style.setProperty('--c', col);
  }
  document.getElementById('grid').style.transform = `translateY(${-f * 0.35}px)`;
  document.getElementById('scrim').style.display = st.L === 'end' ? 'none' : 'block';
  if (st.L === 'card') {
    const [kick, line] = D.cards[st.i];
    const c = document.getElementById('card');
    c.querySelector('.kick').textContent = kick;
    const l = c.querySelector('.l'); l.innerHTML = line; l.style.transform = `translateY(${(1 - E(st.k / 6)) * 20}px)`;
    const days = document.getElementById('days');
    days.style.display = st.i === 3 ? 'flex' : 'none';
    if (st.i === 3) [...days.children].forEach((b, j) => { b.style.background = j < Math.round(30 * E(st.k / 50)) ? '#5CC8E0' : 'rgba(255,255,255,.12)'; });
  } else if (st.L === 'end') {
    document.querySelector('#end .endmk').style.transform = `scale(${0.92 + 0.08 * E(st.k / 10)})`;
  }
}
