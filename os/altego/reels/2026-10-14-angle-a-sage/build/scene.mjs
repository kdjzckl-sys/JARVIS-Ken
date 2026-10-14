// Reel A (2026-10-14, angle "a move for one type", keyword shipone): "if you're a Sage, your next move isn't another answer.
// it's shipping the one you already have." Rebuilt in the os/altego/reels family after Kenneth rejected the Reel Studio
// card version ("they look like auctus"). Scene: the PHONE MOCK. A generic saved-for-later list fills (SAVED climbs,
// SHIPPED sits at 0), the screen turns into the Sage archetype card, the Seeker pathway card, then one saved answer ships
// (SHIPPED 0 -> 1). LIGHT cool grade, cyan accent (Higher-Self). Sage name, reveal ("You see beneath the surface."),
// pathway The Seeker ("Less reading, more applying."), House of the Open Eye and the pathway_line on the end card are
// verbatim from ARCHETYPES in Alt.-Ego-/alt-ego-app.html. The saved rows and the 38 are an illustrative vignette, not data.
// No contrarian "stop being X" opener (ferrari les-00004): identity first, the move second.
import { END_HTML, MARK } from './common.mjs';

export const SEGS = [['hook', 105], ['saved', 96], ['reveal', 72], ['card', 63], ['ship', 57], ['end', 57]]; // 450f = 15.0s

const ROWS = ['how to actually start', 'the perfect routine', '5 books to read first', 'pick the right idea',
  'why people never ship', 'the one framework', 'start monday (notes)', 'how to stop overthinking'];
const SHIP = 6;
const ROW_AT = (i) => 4 + i * 11; // frame within 'saved' where row i lands
export const DATA = { n: ROWS.length, at: ROWS.map((_, i) => ROW_AT(i)), ship: SHIP, saved: 38 };
const T_SHIP = 105 + 96 + 72 + 63; // start of the 'ship' segment
export const SFX = [...ROWS.map((_, i) => [(105 + ROW_AT(i)) / 30, 1760, 0.05, 45]), [(T_SHIP + 10) / 30, 1318.5, 0.12, 14]];

export const css = `
:root{--bg:#EEF1F0}
#bg{position:absolute;inset:0;background:radial-gradient(ellipse 900px 1100px at 50% 42%,#F7F9F8,#E1E7E6 80%)}
#hook .hw{top:640px}
#hook .cap{background:#111015;color:#fff}
#ph{position:absolute;left:270px;top:380px;width:540px;height:1060px;border-radius:66px;background:#111015;
  box-shadow:0 50px 110px rgba(18,30,40,.28),0 0 0 2px rgba(255,255,255,.06) inset}
#scr{position:absolute;inset:14px;border-radius:54px;overflow:hidden;background:#F9FAFA}
#lv,#av{position:absolute;inset:0}
#lv{padding:64px 34px 0}
#lv .hd{font:400 19px/1 'Mi';letter-spacing:.2em;color:rgba(26,24,32,.45);text-align:center}
#cnt{display:flex;justify-content:space-around;margin:30px 0 30px;text-align:center}
#cnt .k{font:400 17px/1 'Mi';letter-spacing:.2em;color:rgba(26,24,32,.45)}
#cnt .v{font:500 92px/1 'IT';color:#1a1820;margin-top:12px;font-variant-numeric:tabular-nums}
#cnt .z .v{color:rgba(26,24,32,.25)}
#cnt .z.lit .v{color:#1F7F96}
#cnt .z.lit .k{color:#1F7F96}
.r{position:relative;height:80px;margin-bottom:14px;border-radius:22px;background:#fff;border:2px solid rgba(26,24,32,.06);
  box-shadow:0 6px 18px rgba(18,30,40,.06)}
.r i{position:absolute;left:24px;top:26px;width:20px;height:26px;background:rgba(26,24,32,.18);
  clip-path:polygon(0 0,100% 0,100% 100%,50% 72%,0 100%)}
.r span{position:absolute;left:64px;right:20px;top:24px;font:500 28px/1.15 'IT';color:#1a1820;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.r.done{border-color:#1F7F96;background:#EAF6F8}
.r.done i{background:#1F7F96;clip-path:polygon(14% 52%,38% 76%,88% 18%,100% 30%,38% 100%,2% 64%)}
#av{background:radial-gradient(ellipse 520px 620px at 50% 40%,rgba(157,127,255,.32),rgba(111,226,255,.10) 45%,rgba(11,10,18,0) 75%),#0B0A12;
  color:#F2EFFA;text-align:center}
#av .mk{position:absolute;top:150px;left:50%;width:84px;margin-left:-42px;color:#F2EFFA}
#av .k{position:absolute;top:300px;width:100%;font:400 19px/1 'Mi';letter-spacing:.22em;color:#6FE2FF}
#av .nm{position:absolute;top:350px;width:100%;font-size:120px;line-height:1}
#av .rl{position:absolute;top:530px;left:44px;right:44px;font:500 38px/1.25 'IT';color:rgba(242,239,250,.92)}
#av .hr{position:absolute;top:500px;left:50%;width:80px;margin-left:-40px;height:2px;background:rgba(242,239,250,.25)}
#av .pw{position:absolute;top:700px;width:100%;font:400 18px/1 'Mi';letter-spacing:.2em;color:rgba(242,239,250,.6)}
#av .hs{position:absolute;top:750px;width:100%;font:400 18px/1 'Mi';letter-spacing:.2em;color:#E8B84B}
#card .kick{position:absolute;top:640px;width:100%;text-align:center;color:#1F7F96;font-size:28px;letter-spacing:.16em;white-space:nowrap}
#card .l{position:absolute;top:720px;left:100px;right:100px;text-align:center;font:500 92px/1.12 'IT';color:#1a1820}
#end{color:#1a1820;background:#EEF1F0}
#end .endq{top:520px;font-size:60px;line-height:1.2}
#end .hk{color:#1F7F96}
`;

export const body = `<div id="bg"></div>
<div id="ph"><div id="scr">
  <div id="lv"><div class="hd">SAVED FOR LATER</div>
    <div id="cnt"><div class="s"><div class="k">SAVED</div><div class="v" id="vs">0</div></div>
      <div class="z" id="zz"><div class="k">SHIPPED</div><div class="v" id="vz">0</div></div></div>
    ${ROWS.map((t, i) => `<div class="r" id="r${i}"><i></i><span>${t}</span></div>`).join('')}
  </div>
  <div id="av">${MARK('mk')}<div class="k">YOUR ARCHETYPE</div><div class="nm serif">The Sage</div><div class="hr"></div>
    <div class="rl">You see beneath the surface.</div><div class="pw">PATHWAY · THE SEEKER</div><div class="hs">HOUSE OF THE OPEN EYE</div></div>
</div></div>
<div id="card" class="layer"><div class="kick kick2">YOUR PATHWAY · THE SEEKER</div><div class="l">Less reading,<br>more applying.</div></div>
<div id="hook" class="layer"><div class="hw"><span class="cap">if you’re a Sage, your next move isn’t another answer. it’s shipping the one you already have.</span></div></div>
${END_HTML('<span class="hk">THE SEEKER</span><em>To turn knowledge into wisdom,<br>and wisdom into a way of living.</em>')}`;

export function apply(st, D) {
  show(st.id === 'hook' || st.id === 'card' || st.id === 'end' ? st.id : '__none');
  const ph = document.getElementById('ph');
  const phoneOn = st.id === 'hook' || st.id === 'saved' || st.id === 'reveal' || st.id === 'ship';
  ph.style.display = phoneOn ? 'block' : 'none';
  ph.style.opacity = st.id === 'hook' ? '0.12' : '1'; // hook: phone is only a ghost behind the caption (0.22 read as clutter)
  ph.style.transform = `translateY(${Math.sin(st.f / 28) * 7}px) rotate(${Math.sin(st.f / 41) * 0.6}deg)`;
  const lv = document.getElementById('lv'), av = document.getElementById('av');
  lv.style.display = st.id === 'reveal' ? 'none' : 'block';
  av.style.display = st.id === 'reveal' ? 'block' : 'none';
  const zz = document.getElementById('zz'), vz = document.getElementById('vz'), vs = document.getElementById('vs');
  // rows: hidden in the hook, land one by one in 'saved', all present in 'ship'
  for (let i = 0; i < D.n; i++) {
    const r = document.getElementById('r' + i);
    const age = st.id === 'saved' ? st.k - D.at[i] : st.id === 'ship' ? 99 : -1;
    r.style.visibility = age >= 0 ? 'visible' : 'hidden';
    r.style.transform = `translateY(${(1 - E(age / 6)) * 18}px)`;
    const shipped = st.id === 'ship' && i === D.ship && st.k >= 10;
    r.className = 'r' + (shipped ? ' done' : '');
    r.style.opacity = st.id === 'ship' && i !== D.ship ? '0.35' : '1';
  }
  if (st.id === 'hook') vs.textContent = '0';
  if (st.id === 'saved') vs.textContent = String(Math.round(D.saved * E(st.k / 84)));
  if (st.id === 'ship') vs.textContent = String(D.saved);
  const lit = st.id === 'ship' && st.k >= 10;
  vz.textContent = lit ? '1' : '0';
  zz.className = 'z' + (lit ? ' lit' : '');
  vz.style.transform = `scale(${lit ? 1 + 0.25 * (1 - E((st.k - 10) / 8)) : 1})`;
  if (st.id === 'reveal') {
    av.style.transform = `scale(${0.94 + 0.06 * E(st.k / 10)})`;
    av.style.opacity = String(C(st.k / 5));
  }
  if (st.id === 'card') {
    document.querySelector('#card .l').style.transform = `translateY(${(1 - E(st.k / 6)) * 20}px)`;
  } else if (st.id === 'end') {
    document.querySelector('#end .endmk').style.transform = `scale(${0.92 + 0.08 * E(st.k / 10)})`;
  }
}
