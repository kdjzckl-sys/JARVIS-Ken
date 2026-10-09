// Reel: "every archetype has a shadow" (Astra / shadow map). Shadow names + lines from the live engine's
// ARCHETYPES (shadow_pair / shadow_watch in alt-ego-app.html). Visual: the archetype name with its mirrored shadow below.
import { END_HTML } from './common.mjs';

export const DATA = {
  cards: [
    ['Sovereign', 'the Tyrant', 'Stops asking for input. Calls it efficiency.', '#E3B65C'],
    ['Sage', 'the Cynic', 'Uses clarity as a weapon. Calls it wisdom.', '#5CC8E0'],
    ['Creator', 'the Perfectionist', '“Not ready yet.” For two years.', '#8B7CF6'],
    ['Caregiver', 'the Martyr', 'Helps everyone. Keeps score.', '#E3B65C'],
  ],
};

export const css = `
:root{--bg:#07070c}
#bg{position:absolute;inset:0;background:radial-gradient(ellipse 620px 1300px at 50% -8%,rgba(150,130,255,.30),rgba(7,7,12,0) 72%),#07070c}
#hook .hw{top:600px}
#card .kick{position:absolute;top:400px;width:100%;text-align:center;color:rgba(255,255,255,.5)}
#card .a{position:absolute;top:560px;width:100%;text-align:center;font:400 100px/1 'Mi';letter-spacing:.04em;color:#fff;white-space:nowrap}
#card .sh{position:absolute;top:672px;width:100%;text-align:center;font:400 100px/1 'Mi';letter-spacing:.04em;white-space:nowrap;
  transform-origin:50% 0;filter:blur(2.5px)}
#card .sn{position:absolute;top:880px;width:100%;text-align:center;font:400 40px/1 'Mi';letter-spacing:.16em}
#card .l{position:absolute;top:990px;left:110px;right:110px;text-align:center;font:500 62px/1.2 'IT';color:#fff}
#end{color:#fff}
#grain{position:absolute;inset:0;opacity:.045;background-image:repeating-linear-gradient(0deg,#fff 0 1px,transparent 1px 3px)}
`;

export const body = `<div id="bg"></div>
<div id="hook" class="layer"><div class="hw"><span class="cap">every archetype has a shadow. it’s who you become when you’re tired, stressed, or losing. here are four.</span></div></div>
<div id="card" class="layer"><div class="kick">ASTRA · SHADOW MAP</div><div class="a"></div><div class="sh"></div><div class="sn"></div><div class="l"></div></div>
${END_HTML('Astra maps your shadow<br>before it runs you.')}
<div id="grain"></div>`;

export function apply(st, D) {
  show(st.L);
  const bg = document.getElementById('bg');
  bg.style.transform = `scale(${1 + 0.04 * Math.sin(st.f / 40)})`;
  if (st.L === 'card') {
    const [name, shadow, line, acc] = D.cards[st.i];
    const c = document.getElementById('card');
    const sz = name.length > 8 ? '86px' : '100px';
    const a = c.querySelector('.a'); a.textContent = name.toUpperCase(); a.style.fontSize = sz;
    a.style.transform = `translateY(${(1 - E(st.k / 6)) * 22}px)`;
    // shadow grows out of the name from frame 6 to 26
    const g = E((st.k - 6) / 20);
    const sh = c.querySelector('.sh'); sh.textContent = name.toUpperCase(); sh.style.fontSize = sz;
    sh.style.color = acc; sh.style.opacity = String(0.42 * g);
    sh.style.transform = `translateY(${100 * (0.15 + 0.85 * g)}px) scaleY(${-0.15 - 0.85 * g}) skewX(${-18 * g}deg)`;
    const sn = c.querySelector('.sn'); sn.textContent = ('shadow: ' + shadow).toUpperCase();
    sn.style.color = acc; sn.style.opacity = String(C((st.k - 14) / 6));
    c.querySelector('.l').textContent = line;
  } else if (st.L === 'end') {
    document.querySelector('#end .endmk').style.transform = `scale(${0.92 + 0.08 * E(st.k / 10)})`;
  }
}
