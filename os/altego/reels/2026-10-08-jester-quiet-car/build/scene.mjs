// Reel: "Jesters: funniest in the room, quietest in the car after" (hook bank #6, Astra / pattern read).
// Visual: a faceless night drive drawn in CSS (perspective road, dashes rushing in, streetlights passing, dash glow).
// Card copy from the live engine's Jester: reveal_line, shadow (the Fool) and essence.
import { END_HTML } from './common.mjs';

export const DATA = {
  cards: [
    ['11:40PM', 'You kept the whole table laughing for three hours.'],
    ['11:52PM', 'Nobody got close enough to ask what it costs you.'],
    ['THE SHADOW · THE FOOL', 'A joke, right on time, so nobody asks.'],
    ['THE JESTER', 'Levity is a form of intelligence. It just isn’t the whole story.'],
  ],
};

const dashes = Array.from({ length: 10 }, (_, i) => `<div class="ds" id="d${i}"></div>`).join('');
const lamps = Array.from({ length: 6 }, (_, i) => `<div class="lp" id="p${i}"></div>`).join('');
export const css = `
:root{--bg:#0b0d1c}
#sky{position:absolute;inset:0;background:linear-gradient(180deg,#141838 0%,#1b1f44 40%,#0d0f22 62%,#090a16 100%)}
#road{position:absolute;left:0;right:0;top:1150px;bottom:0;background:linear-gradient(180deg,#15172c,#0b0c18);clip-path:polygon(47% 0,53% 0,100% 100%,0 100%)}
.ds{position:absolute;left:50%;width:12px;background:rgba(255,230,170,.75);border-radius:4px}
.lp{position:absolute;width:180px;height:180px;border-radius:50%;background:radial-gradient(circle,rgba(255,190,110,.55),rgba(255,190,110,0) 70%)}
#dash{position:absolute;left:0;right:0;bottom:0;height:300px;background:linear-gradient(180deg,rgba(9,10,22,0),#06070f 55%)}
#dash i{position:absolute;bottom:120px;left:50%;width:260px;height:26px;margin-left:-130px;border-radius:13px;background:rgba(92,200,224,.35);filter:blur(10px)}
#hook .hw{top:520px}
#card .h{position:absolute;top:520px;width:100%;text-align:center;font:400 30px/1 'Mi';letter-spacing:.2em;color:#8B7CF6}
#card .l{position:absolute;top:600px;left:100px;right:100px;text-align:center;font:500 68px/1.18 'IT';color:#fff;text-shadow:0 2px 24px rgba(0,0,0,.5)}
#end{color:#fff;background:rgba(8,9,20,.88)}
`;

export const body = `<div id="sky"></div>${lamps}<div id="road"></div>${dashes}<div id="dash"><i></i></div>
<div id="hook" class="layer"><div class="hw"><span class="cap">Jesters: funniest in the room, quietest in the car after. if that’s you, there’s a name for it.</span></div></div>
<div id="card" class="layer"><div class="h"></div><div class="l"></div></div>
${END_HTML('Astra reads the pattern,<br>not the label you’d pick.')}`;

export function apply(st, D) {
  show(st.L);
  const f = st.f, HZ = 1150, H = 1920 - HZ;
  // road dashes: depth z in (0,1], perspective y = HZ + H*z^2, size scales with z
  for (let i = 0; i < 10; i++) {
    const z = ((i / 10 + f / 70) % 1);
    const y = HZ + H * z * z, s = z * z;
    const d = document.getElementById('d' + i);
    d.style.top = `${y}px`; d.style.height = `${8 + 120 * s}px`; d.style.width = `${3 + 16 * s}px`;
    d.style.marginLeft = `${-(3 + 16 * s) / 2}px`; d.style.opacity = String(0.2 + 0.8 * z);
  }
  // streetlights sweep outward along both road edges
  for (let i = 0; i < 6; i++) {
    const z = ((i / 6 + f / 95) % 1), side = i % 2 ? 1 : -1;
    const p = document.getElementById('p' + i);
    const x = 540 + side * (40 + 760 * z * z), y = HZ - 60 - 900 * z * z, sz = 40 + 420 * z * z;
    p.style.left = `${x - sz / 2}px`; p.style.top = `${y - sz / 2}px`; p.style.width = p.style.height = `${sz}px`;
    p.style.opacity = String(Math.min(1, z * 3) * (1 - z));
  }
  if (st.L === 'card') {
    const [h, l] = D.cards[st.i];
    const c = document.getElementById('card');
    c.querySelector('.h').textContent = h;
    const le = c.querySelector('.l'); le.textContent = l; le.style.transform = `translateY(${(1 - E(st.k / 6)) * 20}px)`;
  } else if (st.L === 'end') {
    document.querySelector('#end .endmk').style.transform = `scale(${0.92 + 0.08 * E(st.k / 10)})`;
  }
}
