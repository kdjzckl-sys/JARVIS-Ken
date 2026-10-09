// Reel: "you're a Sage if you've watched more videos about starting than days you've actually started" (identity, Higher-Self).
// Format change from 10-08: a COUNTER beat. "Hours researched" runs up while "days started" sits at 0, then the Sage cards,
// then "days started" finally ticks 0 -> 1 on the pathway card. End card is the Sage's own nightly reflection prompt.
// reveal_line, shadow_watch (the Cynic: "hiding from feeling behind frameworks"), pathway (The Seeker: "Less reading,
// more applying.") and reflection_prompt are verbatim from the live engine. The 41 hours is an illustrative vignette,
// like the 10-08 receipt rows, not a statistic about users. LIGHT grade (PLAYBOOK rule #4).
import { END_HTML } from './common.mjs';

export const SEGS = [['hook', 105], ['count', 90], ['card', 72], ['card', 72], ['card', 84], ['end', 81]]; // 504f = 16.8s

export const DATA = {
  hours: 41,
  cards: [
    ['THE SAGE', 'You see beneath the surface.'],
    ['THE SHADOW · THE CYNIC', 'Hiding from feeling behind frameworks.'],
    ['YOUR PATHWAY · THE SEEKER', 'Less reading, more applying.'],
  ],
};

export const css = `
:root{--bg:#EEF1F0}
#bg{position:absolute;inset:0;background:radial-gradient(ellipse 900px 1100px at 50% 40%,#F6F8F7,#E2E8E7 80%)}
#hook .hw{top:640px}
#hook .cap{background:#111015;color:#fff}
.ct{position:absolute;left:90px;right:90px;text-align:center;display:none}
.ct .k{font:400 30px/1 'Mi';letter-spacing:.2em;color:#1F7F96}
.ct .v{font:500 220px/1 'IT';color:#1a1820;margin-top:24px;font-variant-numeric:tabular-nums}
#c1{top:440px}
#c2{top:880px}
#c2 .v{color:rgba(26,24,32,.35)}
#c2.small{top:1080px}
#c2.small .v{font-size:150px}
#c2.lit .v{color:#1F7F96}
#card .kick{position:absolute;top:560px;width:100%;text-align:center;color:#1F7F96;font-size:26px;letter-spacing:.14em;white-space:nowrap}
#card .l{position:absolute;top:630px;left:100px;right:100px;text-align:center;font:500 80px/1.15 'IT';color:#1a1820}
#end{color:#1a1820;background:#EEF1F0}
#end .endq{font-size:56px}
`;

export const body = `<div id="bg"></div>
<div class="ct" id="c1"><div class="k">HOURS OF RESEARCH</div><div class="v" id="v1">0</div></div>
<div class="ct" id="c2"><div class="k">DAYS STARTED</div><div class="v" id="v2">0</div></div>
<div id="card" class="layer"><div class="kick"></div><div class="l"></div></div>
<div id="hook" class="layer"><div class="hw"><span class="cap">you’re a Sage if you’ve watched more videos about starting than days you’ve actually started.</span></div></div>
${END_HTML('What did you understand today<br>that you have not yet acted on?')}`;

export function apply(st, D) {
  show(st.id === 'count' ? '__none' : st.id);
  const c1 = document.getElementById('c1'), c2 = document.getElementById('c2');
  c1.style.display = st.id === 'count' ? 'block' : 'none';
  const pathway = st.id === 'card' && st.s === 4;
  c2.style.display = st.id === 'count' || pathway ? 'block' : 'none';
  c2.className = 'ct' + (pathway ? ' small' : '') + (pathway && st.k >= 30 ? ' lit' : '');
  if (st.id === 'count') {
    document.getElementById('v1').textContent = String(Math.round(D.hours * E(st.k / 60)));
    document.getElementById('v2').textContent = '0';
  }
  if (pathway) {
    const v2 = document.getElementById('v2');
    v2.textContent = st.k >= 30 ? '1' : '0';
    v2.style.transform = `scale(${st.k >= 30 ? 1 + 0.15 * (1 - E((st.k - 30) / 8)) : 1})`;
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
