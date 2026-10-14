// Reel C (2026-10-14, angle "a type takes a side", keyword steadyhand): "Caregivers run out first. not because they're
// weak. because they carry everyone and let nobody carry them." Rebuilt in the os/altego/reels family after Kenneth
// rejected the Reel Studio quote card ("they look like auctus"). The angle brief's "burn out" became "run out": no
// clinical or medical claim. Scene: a GROUP-CHAT TEXT THREAD (generic bubbles, no app trade dress). Everyone asks, the
// Caregiver says yes to all of it, then their own 1am message gets "Seen by 4" and no reply. Then the Caregiver card,
// the shadow (the Martyr), end card = House of the Steady Hand + motto. LIGHT warm grade, gold accent (Brotherhood).
// essence "You hold others up. Your strength is felt, not announced." is verbatim; the shadow line paraphrases
// reveal_line / shadow_watch ("keeping score, and using their weight to avoid your own"); house + house_motto verbatim.
// Names and messages are an illustrative vignette.
import { END_HTML, FPS } from './common.mjs';

export const SEGS = [['hook', 105], ['chat', 156], ['card', 66], ['card', 66], ['end', 57]]; // 450f = 15.0s

const MSGS = [
  ['t', 'can you do the 6am pickup tmrw', 'mom'],
  ['m', 'of course'],
  ['t', 'need to vent. you free?', 'jess'],
  ['m', 'always. call me'],
  ['t', 'can you check my thing before 9', 'dan'],
  ['m', 'on it'],
  ['s', '1:14 AM'],
  ['m', 'anyone up?'],
  ['r', 'Seen by 4'],
];
const AT = (i) => 6 + i * 17; // frame within 'chat' where item i appears (last at 142)

export const DATA = {
  n: MSGS.length, at: MSGS.map((_, i) => AT(i)),
  cards: [
    ['THE CAREGIVER', 'You hold others up.<br>Your strength is felt,<br>not announced.'],
    ['THE SHADOW · THE MARTYR', 'Keeping score.<br>Using their weight<br>to avoid your own.'],
  ],
};
export const SFX = MSGS.map(([w], i) => (w === 't' || w === 'm') ? [(105 + AT(i)) / FPS, w === 'm' ? 1568 : 1175, 0.07, 38] : null).filter(Boolean);

export const css = `
:root{--bg:#EEEAE2}
#bg{position:absolute;inset:0;background:radial-gradient(ellipse 900px 1100px at 50% 40%,#F8F4EC,#E7E0D2 80%)}
#hook .hw{top:640px}
#hook .cap{background:#111015;color:#fff}
#thread{position:absolute;left:90px;right:90px;top:360px;display:none;flex-direction:column;gap:22px}
.w{display:flex;flex-direction:column}
.w.t{align-items:flex-start}.w.m,.w.r{align-items:flex-end}.w.s{align-items:center}
.w .fr{font:400 25px/1 'IT';color:rgba(26,24,32,.5);margin:0 0 9px 20px}
.b{max-width:860px;font:500 46px/1.22 'IT';padding:22px 32px;border-radius:36px}
.t .b{background:#DED8CC;color:#1a1820;border-bottom-left-radius:10px}
.m .b{background:#9A6B12;color:#fff;border-bottom-right-radius:10px}
.s .b{background:none;font:400 24px/1 'Mi';letter-spacing:.2em;color:rgba(26,24,32,.5);padding:20px 0}
.r .b{background:none;font:400 28px/1 'IT';color:rgba(26,24,32,.55);padding:0 12px}
#dim{position:absolute;inset:0;background:rgba(238,234,226,.975);display:none}
#card .kick{position:absolute;top:640px;width:100%;text-align:center;color:#9A6B12;font-size:28px;letter-spacing:.16em;white-space:nowrap}
#card .l{position:absolute;top:720px;left:100px;right:100px;text-align:center;font:500 74px/1.16 'IT';color:#1a1820}
#end{color:#1a1820;background:#EEEAE2}
#end .endq{top:560px}
#end .hk{color:#9A6B12}
#end em{font-size:92px;line-height:1.05}
`;

export const body = `<div id="bg"></div>
<div id="thread">${MSGS.map(([w, t, fr], i) => `<div class="w ${w}" id="m${i}">${fr ? `<div class="fr">${fr}</div>` : ''}<div class="b">${t}</div></div>`).join('')}</div>
<div id="dim"></div>
<div id="card" class="layer"><div class="kick"></div><div class="l"></div></div>
<div id="hook" class="layer"><div class="hw"><span class="cap">Caregivers run out first.<br>not because they’re weak.<br>because they carry everyone<br>and let nobody carry them.</span></div></div>
${END_HTML('<span class="hk">HOUSE OF THE STEADY HAND</span><em>Hold without breaking.</em>')}`;

export function apply(st, D) {
  show(st.id === 'chat' ? '__none' : st.id);
  const th = document.getElementById('thread');
  th.style.display = st.id === 'chat' ? 'flex' : 'none';
  document.getElementById('dim').style.display = st.id === 'card' ? 'block' : 'none';
  if (st.id === 'chat') {
    for (let i = 0; i < D.n; i++) {
      const el = document.getElementById('m' + i);
      const age = st.k - D.at[i];
      el.style.visibility = age >= 0 ? 'visible' : 'hidden';
      el.style.transform = `scale(${0.8 + 0.2 * E(age / 5)})`;
      el.style.transformOrigin = el.classList.contains('t') ? '0 100%' : el.classList.contains('s') ? '50% 50%' : '100% 100%';
    }
  }
  if (st.id === 'card') {
    const [k, l] = D.cards[st.s - 2];
    const c = document.getElementById('card');
    c.querySelector('.kick').textContent = k;
    const le = c.querySelector('.l'); le.innerHTML = l; le.style.transform = `translateY(${(1 - E(st.k / 6)) * 20}px)`;
  } else if (st.id === 'end') {
    document.querySelector('#end .endmk').style.transform = `scale(${0.92 + 0.08 * E(st.k / 10)})`;
  }
}
