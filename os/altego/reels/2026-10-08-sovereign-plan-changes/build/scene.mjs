// Reel: "how it feels to be a Sovereign when the plan changes" (hook bank #1, Brotherhood / Houses).
// Visual: a 5-day schedule of gold time blocks that jumps out of order on the hook, then re-orders itself.
// House name + motto (House of the Iron Throne, "Govern yourself first.") and reveal line are from the live engine.
import { END_HTML } from './common.mjs';

// [day, startHour, lengthHours] for 14 blocks; "scrambled" offsets applied when the plan changes.
const B = [[0,8,2],[0,11,1],[0,14,3],[1,7,1],[1,9,3],[1,15,2],[2,8,1],[2,10,2],[2,13,2],[3,9,2],[3,12,1],[3,15,2],[4,8,3],[4,13,2]];
const S = B.map((b, i) => [(b[0] + 1 + (i % 3)) % 5, Math.min(7 + ((b[1] * 7 + i * 3) % 10), 17 - b[2])]);
export const DATA = {
  B, S,
  cards: [
    ['The plan changed at 9:04am.', 'You’ve already rebuilt the whole week in your head.'],
    ['You say “it’s fine.”', 'It’s not fine.'],
    ['Order is your strength.', 'Needing nobody is what it costs you.'],
    ['YOUR HOUSE · THE IRON THRONE', 'Govern yourself first.'],
  ],
};

const cols = ['MON', 'TUE', 'WED', 'THU', 'FRI'].map((d) => `<div class="dh">${d}</div>`).join('');
const blocks = B.map((_, i) => `<div class="blk" id="b${i}"></div>`).join('');
export const css = `
:root{--bg:#0a0907}
#bg{position:absolute;inset:0;background:radial-gradient(ellipse 900px 900px at 50% 30%,rgba(227,182,92,.16),rgba(10,9,7,0) 70%),#0a0907}
#cal{position:absolute;left:140px;top:360px;width:800px;height:620px}
#dhs{position:absolute;left:0;right:0;top:0;display:grid;grid-template-columns:repeat(5,1fr);font:400 24px/1 'Mi';letter-spacing:.16em;color:rgba(255,255,255,.4);text-align:center}
.gl{position:absolute;left:0;right:0;height:1px;background:rgba(255,255,255,.06)}
.blk{position:absolute;width:140px;border-radius:10px;background:rgba(227,182,92,.82);border:1px solid rgba(255,230,180,.6)}
#hook .hw{top:1080px}
#card .h{position:absolute;top:1060px;left:100px;right:100px;text-align:center;font:400 34px/1.3 'Mi';letter-spacing:.08em;color:#E3B65C}
#card .l{position:absolute;top:1140px;left:100px;right:100px;text-align:center;font:500 66px/1.18 'IT';color:#fff}
#end{color:#fff;background:#0a0907}
#grain{position:absolute;inset:0;opacity:.04;background-image:repeating-linear-gradient(0deg,#fff 0 1px,transparent 1px 3px)}
`;
const lines = Array.from({ length: 11 }, (_, i) => `<div class="gl" style="top:${60 + i * 56}px"></div>`).join('');
export const body = `<div id="bg"></div><div id="cal"><div id="dhs">${cols}</div>${lines}${blocks}</div>
<div id="hook" class="layer"><div class="hw"><span class="cap">how it feels to be a Sovereign when the plan changes and nobody asked you first.</span></div></div>
<div id="card" class="layer"><div class="h"></div><div class="l"></div></div>
${END_HTML('Your archetype has a House.<br>Standing there is earned.')}
<div id="grain"></div>`;

export function apply(st, D) {
  show(st.L);
  document.getElementById('cal').style.display = st.L === 'end' ? 'none' : 'block';
  // mix: 0 = ordered, 1 = scrambled. Scrambled with a jolt at frame 30 of the hook, re-orders across cards 0-2.
  let mix = 0, shake = 0;
  if (st.L === 'hook') { mix = E((st.k - 30) / 8); shake = st.k >= 30 && st.k < 42 ? (42 - st.k) / 12 : 0; }
  else if (st.L === 'card') mix = st.i === 0 ? 1 - 0.35 * E(st.k / 72) : st.i === 1 ? 0.65 : st.i === 2 ? 0.65 * (1 - E(st.k / 40)) : 0;
  D.B.forEach((b, i) => {
    const el = document.getElementById('b' + i);
    const day = b[0] + (D.S[i][0] - b[0]) * mix, hr = b[1] + (D.S[i][1] - b[1]) * mix;
    const jx = shake * 14 * Math.sin(st.f * 2.1 + i), jy = shake * 10 * Math.cos(st.f * 1.7 + i * 2);
    el.style.left = `${day * 160 + 10 + jx}px`;
    el.style.top = `${60 + (hr - 7) * 56 + 2 + jy}px`;
    el.style.height = `${b[2] * 56 - 6}px`;
    el.style.opacity = st.L === 'card' && st.i === 3 ? '1' : String(0.55 + 0.45 * (1 - mix));
  });
  if (st.L === 'card') {
    const [h, l] = D.cards[st.i];
    const c = document.getElementById('card');
    c.querySelector('.h').textContent = h;
    const le = c.querySelector('.l'); le.textContent = l; le.style.transform = `translateY(${(1 - E(st.k / 6)) * 20}px)`;
    le.style.fontSize = st.i === 3 ? '80px' : '66px';
  } else if (st.L === 'end') {
    document.querySelector('#end .endmk').style.transform = `scale(${0.92 + 0.08 * E(st.k / 10)})`;
  }
}
