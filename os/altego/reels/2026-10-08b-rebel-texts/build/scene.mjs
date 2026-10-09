// Reel: "you're a Rebel if 'you should really start lifting' is the exact reason you never started" (identity, Astra / pattern read).
// Format change from 10-08: a TEXT THREAD that types in bubble by bubble (generic chat bubbles, no app trade dress),
// then two cards over the dimmed thread. Rebel reveal_line and shadow (the Outlaw, "opposing things you secretly need")
// are from the live engine's ARCHETYPES. LIGHT grade (PLAYBOOK rule #4). Each bubble gets a pop in the audio (SFX).
import { END_HTML, FPS } from './common.mjs';

export const SEGS = [['hook', 105], ['chat', 195], ['card', 72], ['card', 72], ['end', 66]]; // 510f = 17.0s

const MSGS = [
  ['t', 'you should really start lifting'],
  ['m', 'maybe'],
  ['t', 'i’ll send you a program'],
  ['m', 'don’t'],
  ['s', '3 WEEKS LATER'],
  ['m', 'started lifting btw'],
  ['t', 'wait whose program??'],
  ['m', 'mine'],
];
const AT = (i) => 6 + i * 22; // frame within the chat segment where item i appears

export const DATA = {
  n: MSGS.length, at: MSGS.map((_, i) => AT(i)),
  cards: [
    ['THE REBEL', 'You see the cage others don’t.'],
    ['THE SHADOW · THE OUTLAW', 'Opposing things you secretly need.'],
  ],
};
export const SFX = MSGS.map(([w], i) => w === 's' ? null : [(105 + AT(i)) / FPS, w === 'm' ? 1568 : 1175, 0.07, 38]).filter(Boolean);

export const css = `
:root{--bg:#EEEAE2}
#bg{position:absolute;inset:0;background:radial-gradient(ellipse 900px 1100px at 50% 40%,#F7F4EE,#E6E1D7 80%)}
#hook .hw{top:640px}
#hook .cap{background:#111015;color:#fff}
#thread{position:absolute;left:90px;right:90px;top:380px;display:none;flex-direction:column;gap:22px}
.b{max-width:700px;font:500 46px/1.22 'IT';padding:22px 32px;border-radius:36px}
.b.t{align-self:flex-start;background:#DDD8E4;color:#1a1820;border-bottom-left-radius:10px}
.b.m{align-self:flex-end;background:#5B4BC4;color:#fff;border-bottom-right-radius:10px}
.b.s{align-self:center;background:none;font:400 24px/1 'Mi';letter-spacing:.2em;color:rgba(26,24,32,.5);padding:26px 0}
#dim{position:absolute;inset:0;background:rgba(238,234,226,.975);display:none}
#card .kick{position:absolute;top:700px;width:100%;text-align:center;color:#5B4BC4}
#card .l{position:absolute;top:770px;left:100px;right:100px;text-align:center;font:500 80px/1.15 'IT';color:#1a1820}
#end{color:#1a1820;background:#EEEAE2}
`;

export const body = `<div id="bg"></div>
<div id="thread">${MSGS.map(([w, t], i) => `<div class="b ${w}" id="m${i}">${t}</div>`).join('')}</div>
<div id="dim"></div>
<div id="card" class="layer"><div class="kick"></div><div class="l"></div></div>
<div id="hook" class="layer"><div class="hw"><span class="cap">you’re a Rebel if “you should really start lifting” is the exact reason you never started lifting.</span></div></div>
${END_HTML('You’ll start.<br>Just not because someone told you to.')}`;

export function apply(st, D) {
  show(st.id === 'chat' ? '__none' : st.id);
  const th = document.getElementById('thread');
  const inThread = st.id === 'chat'; // cards sit on a clean field (a dimmed thread under them read as clutter in the still check)
  th.style.display = inThread ? 'flex' : 'none';
  document.getElementById('dim').style.display = st.id === 'card' ? 'block' : 'none';
  if (inThread) {
    for (let i = 0; i < D.n; i++) {
      const el = document.getElementById('m' + i);
      const age = st.id === 'card' ? 99 : st.k - D.at[i];
      el.style.visibility = age >= 0 ? 'visible' : 'hidden';
      const s = 0.8 + 0.2 * E(age / 5);
      el.style.transform = `scale(${s})`;
      el.style.transformOrigin = el.classList.contains('m') ? '100% 100%' : el.classList.contains('t') ? '0 100%' : '50% 50%';
    }
  }
  if (st.id === 'card') {
    const [k, l] = D.cards[st.s - 2];
    const c = document.getElementById('card');
    c.querySelector('.kick').textContent = k;
    const le = c.querySelector('.l'); le.textContent = l; le.style.transform = `translateY(${(1 - E(st.k / 6)) * 20}px)`;
  } else if (st.id === 'end') {
    document.querySelector('#end .endmk').style.transform = `scale(${0.92 + 0.08 * E(st.k / 10)})`;
  }
}
