// Reel: "you're the friend who says 'starting Monday' every Sunday night" (identity, Brotherhood / the proof Feed).
// LIGHT grade on purpose: PLAYBOOK rule #4 (dark grade 0.37x, n=12/6, P 0.038) vs the brand's dark look. This is the test.
// Card copy is the landing page's own Brotherhood lines (wish / debt, receipts, standing you can't fake).
import { END_HTML } from './common.mjs';

export const DATA = {
  cards: [
    ['A promise you make in private', 'is a wish.', 0],
    ['A promise in front of your House', 'is a debt.', 0],
    ['THE FEED', 'Doing the thing counts. Talking about it doesn’t.', 4],
    ['STANDING', 'Comes from follow-through. Posting more doesn’t move it.', 5],
  ],
  rows: [['MON', 'trained, 6:10am'], ['TUE', 'read 30 pages'], ['WED', 'trained, 6:05am'], ['THU', 'shipped the draft'], ['FRI', 'trained, 6:12am']],
};

export const css = `
:root{--bg:#EEEAE2}
#bg{position:absolute;inset:0;background:radial-gradient(ellipse 900px 1100px at 50% 40%,#F7F4EE,#E6E1D7 80%)}
#hook .hw{top:620px}
#hook .cap{background:#111015;color:#fff}
#rc{position:absolute;left:240px;width:600px;top:330px;background:#fff;border-radius:6px;box-shadow:0 18px 50px rgba(40,30,20,.14);padding:34px 40px 30px;display:none}
#rc .rh{font:400 24px/1 'Mi';letter-spacing:.2em;color:#5B4BC4;text-align:center;margin-bottom:22px}
#rc .rr{display:flex;justify-content:space-between;font:500 30px/1 'IT';color:#1a1820;padding:13px 0;border-top:1px dashed rgba(0,0,0,.16)}
#rc .rr b{font-weight:500;color:#5B4BC4}
#rc .tot{display:flex;justify-content:space-between;font:400 26px/1 'Mi';letter-spacing:.1em;color:#1a1820;padding-top:18px;border-top:2px solid #1a1820;margin-top:6px}
#card .h{position:absolute;top:740px;left:100px;right:100px;text-align:center;font:500 54px/1.2 'IT';color:rgba(26,24,32,.62)}
#card .l{position:absolute;top:830px;left:90px;right:90px;text-align:center;font:500 104px/1.1 'IT';color:#1a1820}
#card.low .h{top:1060px;font:400 30px/1 'Mi';letter-spacing:.2em;color:#5B4BC4}
#card.low .l{top:1120px;font:500 60px/1.2 'IT'}
#end{color:#1a1820}
`;

const rows = (R) => R.map(([d, t]) => `<div class="rr"><span>${d}  ${t}</span><b>✓</b></div>`).join('');
export const body = `<div id="bg"></div>
<div id="rc"><div class="rh">ALT. EGO · RECEIPT</div>${rows(DATA.rows)}<div class="tot"><span>STANDING</span><span id="sc">0</span></div></div>
<div id="hook" class="layer"><div class="hw"><span class="cap">you’re the friend who says “starting Monday” every Sunday night. this is what happens when your House can see it.</span></div></div>
<div id="card" class="layer"><div class="h"></div><div class="l"></div></div>
${END_HTML('You don’t post highlights.<br>You post receipts.')}`;

export function apply(st, D) {
  show(st.L);
  const rc = document.getElementById('rc');
  const low = st.L === 'card' && st.i >= 2;
  rc.style.display = low ? 'block' : 'none';
  if (low) {
    // receipt prints in on card 2 (one row per ~8 frames), standing ticks up on card 3
    const rws = rc.querySelectorAll('.rr');
    const shown = st.i === 2 ? Math.min(5, Math.floor(st.k / 8) + 1) : 5;
    rws.forEach((r, j) => { r.style.visibility = j < shown ? 'visible' : 'hidden'; });
    rc.style.transform = `translateY(${st.i === 2 ? (1 - E(st.k / 10)) * 30 : 0}px)`;
    document.getElementById('sc').textContent = st.i === 3 ? String(Math.round(412 + 36 * E(st.k / 40))) : '412';
  }
  if (st.L === 'card') {
    const [h, l] = D.cards[st.i];
    const c = document.getElementById('card');
    c.className = 'layer' + (low ? ' low' : '');
    c.style.display = 'block';
    c.querySelector('.h').textContent = h;
    const le = c.querySelector('.l'); le.textContent = l; le.style.transform = `translateY(${(1 - E(st.k / 6)) * 20}px)`;
  } else if (st.L === 'end') {
    document.querySelector('#end .endmk').style.transform = `scale(${0.92 + 0.08 * E(st.k / 10)})`;
  }
}
