# Sonner · Vaul · cmdk — the "feels native" micro-library trio: toast, drawer, ⌘K, each one job done with physics-grade detail
> Verified 2026-10-16 against npm registry, GitHub API, and the `main`-branch source.
> **Sonner 2.0.8** (published 2026-08-09) · MIT · Emil Kowalski · **ACTIVE** (repo pushed 2026-08-10, not archived, ~13k stars).
> **Vaul 1.1.2** (published 2024-12-14, no release since) · MIT · Emil Kowalski · **UNMAINTAINED**, README verbatim: "This repo is unmaintained. I might come back to it at some point, but not in the near future." Repo not archived; 163 open issues.
> **cmdk 1.1.1** (published 2025-03-14) · MIT · **Paco Coursey** (npm `author: Paco`, written 2019, rewritten 2022 "with ideas and help from Shu" Ding). Repo now lives at `dip/cmdk` (`pacocoursey/cmdk` redirects); npm maintainers `paco` + `dipnpm`. So "by Dip" = the org that owns the repo, Paco = the author. **SLOW-MAINTAINED** (last push 2025-10-29, no release in 19 months).

## What it is (each, with deps)
**Sonner**: opinionated toast for React. `<Toaster />` once, `toast()` from anywhere. **Zero runtime deps**; peers `react`/`react-dom` 18 or 19. State is an observer (`ToastState`) that `<Toaster />` subscribes to, not React Context, so `toast()` works outside the tree. Ships `'use client'` and injects its own CSS at runtime (`__insertCSS` in dist). Promise API: pass a promise with `loading`/`success`/`error`.

**Vaul**: drawer / bottom sheet for React, built on **`@radix-ui/react-dialog` ^1.1.1** (only dep), so focus trap, Esc and aria come from Radix. Exports `Drawer.{Root, NestedRoot, Trigger, Portal, Overlay, Content, Handle, Title, Description}`. Props confirmed in source with defaults: `direction` ('top'|'bottom'|'left'|'right'), `snapPoints`, `fadeFromIndex` (= last snap index), `dismissible`, `modal`, `shouldScaleBackground=false`, `setBackgroundColorOnScale=true`, `closeThreshold=0.25`, `scrollLockTimeout=100`, `handleOnly=false`, `noBodyStyles=false`, `disablePreventScroll=true`, `snapToSequentialPoint=false`, `preventScrollRestoration=false`, `repositionInputs=true`. Opt an element out of dragging with `data-vaul-no-drag`. Also ships `'use client'` and injects CSS.

**cmdk**: unstyled, composable command menu. Deps: `@radix-ui/react-dialog`, `react-id`, `react-primitive`, `react-compose-refs`. Parts: `Command` `[cmdk-root]`, `.Input` (role=combobox), `.List` (role=listbox), `.Item` (role=option, `aria-selected`, `data-selected`, `data-disabled`), `.Group` (`heading`), `.Separator`, `.Empty`, `.Loading`, `.Dialog` (Radix Dialog), plus `useCommandState(selector)`. Props: `value`/`onValueChange`, `shouldFilter`, `filter(value, search, keywords)`, `keywords`, `loop`, `forceMount`, `vimBindings=true`, `disablePointerSelection=false`. README perf note: "Good performance up to 2,000-3,000 items"; no built-in virtualization.

## Setup in Next.js App Router + Tailwind v4
```tsx
// app/layout.tsx (server component is fine: sonner's dist starts with 'use client')
import { Toaster } from 'sonner';
export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (<html lang="en"><body>
    {/* Vaul's shouldScaleBackground scales this element */}
    <div data-vaul-drawer-wrapper="" className="min-h-dvh bg-neutral-950">{children}</div>
    <Toaster position="bottom-center" visibleToasts={3} />
  </body></html>);
}
// any 'use client' component: onClick={() => toast.promise(save(), { loading: 'Saving', success: 'Saved', error: 'Failed' })}
```
Tailwind v4: Sonner exposes `unstyled` and `classNames` (both on `<Toaster toastOptions>` and per toast; `classNames.default` keys untyped `toast()` calls), so you can style with utilities instead of fighting injected CSS. Vaul: style `Drawer.Content`/`Drawer.Overlay` with utilities; motion lives on `[data-vaul-drawer]` in Vaul's injected CSS, so don't add Tailwind `transition-*` to it. cmdk is unstyled; target `[cmdk-item][data-selected=true]` with a Tailwind v4 arbitrary variant (`data-[selected=true]:bg-white/10`). Animate list height with `h-[var(--cmdk-list-height)] transition-[height]`.

## Signature behaviors worth stealing
- **Interruptible stack: toasts move on CSS transitions, never keyframes** (Sonner). Emil: keyframes aren't interruptible; transitions "can be interrupted and retargeted." [CSS-only possible]
- **Collapsed stack with depth**: each older toast lifts by `gap` and shrinks by 0.05 per step; stacked toasts are forced to the front toast's height. [CSS-only possible, given an index var]
- **Hover-to-expand with gap filler**: an `::after` of height `gap + 1px` bridges the space between expanded toasts so hover doesn't flicker off. [CSS-only possible] Offsets need measured heights. [needs JS]
- **Timer pauses when hovered, interacting, or tab hidden** (`visibilitychange`). [needs JS]
- **Swipe dismiss on distance OR velocity, with rubber-band in disallowed directions** (Sonner and Vaul). [needs JS]
- **iOS sheet curve**: `transform 0.5s cubic-bezier(0.32, 0.72, 0, 1)` (Vaul). [CSS-only possible]
- **Overscroll filler**: `::after` on the drawer, `top:100%; height:200%; background:inherit`, so a spring past the edge never shows a gap. [CSS-only possible]
- **Scroll-then-drag guard**: content only drags when scrolled to top, and not within 100ms of a scroll. [needs JS]
- **Background scale** to `(innerWidth - 26) / innerWidth`, 8px radius, pushed down `env(safe-area-inset-top) + 14px`, interpolated by drag progress. [needs JS for the progress]
- **Keyboard-sited drawer**: listens to `visualViewport` resize and sets height/bottom so inputs sit above the keyboard. [needs JS]
- **⌘K ranking**: items re-sorted by score, groups sorted by best item; pointer hover moves selection; `scrollIntoView({block:'nearest'})`; Ctrl+N/J and Ctrl+P/K vim bindings; Home/End. [needs JS]
- **Animated list height** through a CSS var (`--cmdk-list-height`) that JS writes and CSS transitions. [CSS transition, JS measures]

## Craft details (as the author explains them, or as the source shows)
**Sonner stack math** (source `styles.css`, constants in `index.tsx`): `VISIBLE_TOASTS_AMOUNT=3`, `GAP=14`, `TOAST_WIDTH=356`, `TOAST_LIFETIME=4000`, `VIEWPORT_OFFSET='24px'`, `MOBILE_VIEWPORT_OFFSET='16px'`, `SWIPE_THRESHOLD=45`, `TIME_BEFORE_UNMOUNT=200`. Collapsed rule, verbatim:
```css
[data-sonner-toast][data-expanded='false'][data-front='false'] {
  --scale: var(--toasts-before) * 0.05 + 1;
  --y: translateY(calc(var(--lift-amount) * var(--toasts-before))) scale(calc(-1 * var(--scale)));
  height: var(--front-toast-height); }
```
The trick: `--scale` is substituted as raw tokens, so `calc(-1 * 2 * 0.05 + 1)` = 0.9, not -1.1. `--lift-amount = calc(var(--lift) * var(--gap))`, `--lift` = -1 for bottom toasts, 1 for top. Expanded: `translateY(calc(var(--lift) * var(--offset)))` where JS computes `offset = heightIndex * gap + toastsHeightBefore`. Toasts past the visible count get `data-visible=false` → `opacity:0; pointer-events:none`. Base transition: `transform 400ms, opacity 400ms, height 400ms, box-shadow 200ms` (the article shows `transform 400ms ease`). Enter: start `translateY(100%)`, flip `data-mounted` after first render; Emil notes `@starting-style` could replace this. Non-front toast removed while collapsed: `translateY(40%)`, `transition: transform 500ms, opacity 200ms`. Swipe-out keyframes: 200ms ease-out. Reduced motion, verbatim: `@media (prefers-reduced-motion)` sets `transition: none !important; animation: none !important` on toasts.

**Sonner swipe**: pointer capture on drag start; `velocity = Math.abs(swipeAmount) / timeTaken` (px/ms over the whole gesture); dismiss if `Math.abs(swipeAmount) >= SWIPE_THRESHOLD || velocity > 0.11` and the direction is allowed ("0.11 was found by trial and error"). Disallowed direction is dampened, not blocked: `getDampening = d => 1 / (1.5 + Math.abs(d) / 20)`. While swiping, a `::before` 3× taller than the toast keeps the pointer "on" it.

**Vaul drag physics** (source `constants.ts`, `index.tsx`, `helpers.ts`): `TRANSITIONS = { DURATION: 0.5, EASE: [0.32, 0.72, 0, 1] }` (Emil: the Ionic curve, closely matching iOS; 500ms "mimics iOS's Sheet"). `VELOCITY_THRESHOLD = 0.4`, `CLOSE_THRESHOLD = 0.25`, `SCROLL_LOCK_TIMEOUT = 100`, `BORDER_RADIUS = 8`, `NESTED_DISPLACEMENT = 16`, `WINDOW_TOP_OFFSET = 26`. On release: moved toward open → reset; else `velocity = |distMoved| / timeTaken` > 0.4 → close; else `|swipe| >= visibleHeight * closeThreshold` → close; else reset. Over-drag rubber band: `dampenValue(v) = 8 * (Math.log(v + 1) - 2)`, applied as `Math.min(dampened * -1, 0)`, so nothing moves for the first ~6px, then it grows logarithmically. Velocity > 0.05 sets `justReleased` for 200ms so a flick doesn't focus an input. Ignores drags within 500ms of opening, when text is selected, and extra touches until release. Emil: setting a `--swipe-amount` CSS var on drag caused style recalc across children and lagged past ~20 items; the fix was writing `transform` directly on the element. Note: current source uses keyframe animations (`slideFromBottom` etc.) for open/close when there are no snap points, and transitions during drag/snap.

**Vaul Safari theme bar** (article, "not in Vaul yet"): precompute the solid color a translucent overlay would produce, interpolate 50 steps along the bezier, update `<meta name="theme-color">` every 10ms.

**cmdk ranking** (source `command-score.ts`): default `filter` is `commandScore(value, search, keywords)`. Constants: `SCORE_CONTINUE_MATCH=1`, `SCORE_SPACE_WORD_JUMP=0.9`, `SCORE_NON_SPACE_WORD_JUMP=0.8`, `SCORE_CHARACTER_JUMP=0.17`, `SCORE_TRANSPOSITION=0.1`, `PENALTY_SKIPPED=0.999`, `PENALTY_CASE_MISMATCH=0.9999`, `PENALTY_DISTANCE_FROM_START=0.9`, `PENALTY_NOT_COMPLETE=0.99`; word-gap chars `/[\\\/_+.#"@\[\(\{&]/`. "A continuous match of characters will result in a total score of 1." Scores multiply per matched char; items with score 0 hide; items sorted desc; groups re-appended by their best score.

## Replicate without the dependency
Clean-room recipes. Numbers marked *(src)* come from the sources above; all others are my defaults, not the author's. All tap targets are 48px. Each recipe has a `@media (prefers-reduced-motion: reduce)` branch that drops transforms and keeps short opacity fades. All three JS blocks pass `node --check`; none has been run on a device.

**1. Toast stack with hover-expand** (vanilla, ~40 lines JS)
```html
<section aria-label="Notifications"><ol class="toaster" aria-live="polite"></ol></section>
```
```css
.toaster{--gap:14px;position:fixed;left:16px;right:16px;bottom:calc(16px + env(safe-area-inset-bottom));max-width:356px;margin:0 auto;list-style:none;padding:0}
.toast{position:absolute;left:0;right:0;bottom:0;min-height:48px;box-sizing:border-box;padding:14px 16px;border-radius:12px;background:#18181b;color:#fafafa;
  z-index:var(--z);opacity:0;transform:translateY(100%);height:var(--h);overflow:hidden;
  transition:transform 400ms ease,opacity 400ms ease,height 400ms ease} /* 400ms (src) */
.toast[data-mounted]{opacity:1;transform:translateY(0)}
.toaster:not([data-expanded]) .toast[data-mounted]:not([data-front]){height:var(--front-h);
  transform:translateY(calc(var(--i) * var(--gap) * -1)) scale(calc(1 - var(--i) * .05))} /* 0.05/step (src) */
.toaster[data-expanded] .toast[data-mounted]{transform:translateY(calc(var(--offset) * -1))}
.toaster[data-expanded] .toast::after{content:"";position:absolute;left:0;right:0;bottom:100%;height:calc(var(--gap) + 1px)} /* gap filler (src) */
.toast[data-hidden]{opacity:0;pointer-events:none}
@media (prefers-reduced-motion:reduce){.toast{transition:opacity 150ms linear}.toast,.toast[data-mounted]{transform:none!important}}
```
Reduced-motion note: removing transforms there also flattens the stack; show only `[data-front]` (`.toast:not([data-front]){display:none}`) in that branch if overlap reads badly.
```js
const T=document.querySelector('.toaster'),GAP=14,LIFE=4000,VISIBLE=3;let list=[];
const pause=t=>{clearTimeout(t.timer);if(t.start){t.left-=Date.now()-t.start;t.start=0}};
const resume=t=>{pause(t);t.start=Date.now();t.timer=setTimeout(()=>dismiss(t),Math.max(0,t.left))};
const sync=()=>{const run=!T.hasAttribute('data-expanded')&&!document.hidden;list.forEach(t=>run?resume(t):pause(t))};
function layout(){let before=0;list.forEach((t,i)=>{const s=t.el.style;s.setProperty('--i',i);s.setProperty('--z',list.length-i);
  s.setProperty('--offset',i*GAP+before+'px');before+=t.h;t.el.toggleAttribute('data-front',i===0);t.el.toggleAttribute('data-hidden',i>=VISIBLE)});
  T.style.setProperty('--front-h',(list[0]?.h||0)+'px')}
function toast(msg){const el=document.createElement('li');el.className='toast';el.textContent=msg;T.prepend(el);
  const t={el,h:el.offsetHeight,left:LIFE,start:0};el.style.setProperty('--h',t.h+'px');list.unshift(t);layout();
  requestAnimationFrame(()=>requestAnimationFrame(()=>el.setAttribute('data-mounted','')));sync();return t}
function dismiss(t){pause(t);list=list.filter(x=>x!==t);t.el.removeAttribute('data-mounted');layout();setTimeout(()=>t.el.remove(),400)}
const exp=on=>{T.toggleAttribute('data-expanded',on);sync()};
T.addEventListener('pointerenter',()=>exp(true));T.addEventListener('pointerleave',()=>exp(false));
T.addEventListener('focusin',()=>exp(true));T.addEventListener('focusout',()=>exp(false));
document.addEventListener('visibilitychange',sync); // pause when tab hidden (src)
```
Measure `offsetHeight` before `--h` is set (done above), or text wraps lie.

**2. Bottom sheet, drag-to-dismiss with velocity** (vanilla; Vaul numbers)
```html
<div class="scrim" data-open="false"></div>
<div class="sheet" role="dialog" aria-modal="true" aria-labelledby="st" data-open="false" inert>
  <div class="grab" aria-hidden="true"><span></span></div><h2 id="st">Title</h2><div class="body">…</div></div>
```
```css
.sheet{position:fixed;left:0;right:0;bottom:0;max-height:calc(100dvh - 40px);display:flex;flex-direction:column;background:#111;border-radius:16px 16px 0 0;
  padding-bottom:env(safe-area-inset-bottom);transform:translate3d(0,100%,0);will-change:transform;
  transition:transform .5s cubic-bezier(.32,.72,0,1)} /* (src) */
.sheet[data-open=true]{transform:translate3d(0,0,0)}
.sheet.dragging{transition:none}
.sheet::after{content:"";position:absolute;top:100%;left:0;right:0;height:200%;background:inherit} /* overscroll filler (src) */
.grab{height:48px;display:grid;place-items:center;touch-action:none;cursor:grab}.grab span{width:40px;height:5px;border-radius:3px;background:#555}
.body{overflow-y:auto;overscroll-behavior:contain}
.scrim{position:fixed;inset:0;background:rgb(0 0 0/.4);opacity:0;pointer-events:none;transition:opacity .5s cubic-bezier(.32,.72,0,1)}
.scrim[data-open=true]{opacity:1;pointer-events:auto}
@media (prefers-reduced-motion:reduce){.sheet,.scrim{transition:opacity 150ms linear}
  .sheet{transform:none;opacity:0}.sheet[data-open=true]{opacity:1}}
```
```js
const S=document.querySelector('.sheet'),M=document.querySelector('.scrim'),B=S.querySelector('.body');
const VEL=0.4,CLOSE=0.25,LOCK=100,damp=v=>8*(Math.log(v+1)-2); // (src)
let y0=null,t0=0,dy=0,lastScroll=0;B.addEventListener('scroll',()=>lastScroll=Date.now(),{passive:true});
function setOpen(o){[S,M].forEach(e=>e.dataset.open=o);S.inert=!o;S.style.transform='';if(o)S.focus?.()}
function start(y){if(Date.now()-lastScroll<LOCK)return false;y0=y;t0=Date.now();dy=0;S.classList.add('dragging');return true}
function move(y){if(y0===null)return;dy=y-y0;const tr=dy>=0?dy:Math.min(-damp(-dy),0); // rubber band upward (src)
  S.style.transform=`translate3d(0,${tr}px,0)`}
function end(){if(y0===null)return;S.classList.remove('dragging');const v=Math.abs(dy)/Math.max(1,Date.now()-t0);y0=null;
  if(dy<=0)return setOpen(true);if(v>VEL||dy>=S.getBoundingClientRect().height*CLOSE)return setOpen(false);setOpen(true)}
const G=S.querySelector('.grab');
G.addEventListener('pointerdown',e=>{if(start(e.clientY))G.setPointerCapture(e.pointerId)});
G.addEventListener('pointermove',e=>move(e.clientY));G.addEventListener('pointerup',end);G.addEventListener('pointercancel',end);
// body: drag only when scrolled to top and pulling down; non-passive so we can stop the native scroll
B.addEventListener('touchstart',e=>{B._y=e.touches[0].clientY},{passive:true});
B.addEventListener('touchmove',e=>{const y=e.touches[0].clientY;
  if(y0===null&&B.scrollTop<=0&&y>B._y&&e.touches.length===1)start(B._y);
  if(y0!==null){e.preventDefault();move(y)}},{passive:false});
B.addEventListener('touchend',end);M.addEventListener('click',()=>setOpen(false));
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&S.dataset.open==='true')setOpen(false)});
```
Velocity here is Vaul's: average px/ms over the whole gesture, not instantaneous. Not included: focus trap and returning focus to the trigger (use `<dialog>` as in recipe 3, or trap manually).

**3. ⌘K palette with fuzzy filter + keyboard nav** (`<dialog>` gives modality, Esc, inert background)
```html
<dialog class="pal" aria-label="Command menu"><input role="combobox" aria-expanded="true" aria-controls="pl" aria-autocomplete="list" placeholder="Type a command">
  <div class="wrap"><ul id="pl" role="listbox"></ul></div><p class="empty" hidden>No results.</p></dialog>
```
```css
.pal{width:min(640px,calc(100% - 32px));padding:0;border:0;border-radius:14px;background:#111;color:#eee}
.pal::backdrop{background:rgb(0 0 0/.5)}
.pal input{width:100%;height:56px;padding:0 16px;font:inherit;font-size:16px;background:none;border:0;color:inherit} /* 16px stops iOS zoom */
.wrap{height:var(--list-h,auto);max-height:min(400px,60dvh);overflow:auto;transition:height 120ms ease;scroll-padding-block:8px}
.pal li{min-height:48px;display:flex;align-items:center;padding:0 16px;list-style:none;border-radius:8px}
.pal li[aria-selected=true]{background:rgb(255 255 255/.08)}
.pal[open]{animation:pal-in 150ms ease-out}@keyframes pal-in{from{opacity:0;transform:scale(.98)}}
@media (prefers-reduced-motion:reduce){.pal[open]{animation:none}.wrap{transition:none}}
```
```js
// Clean-room scorer. Weights borrowed from command-score (1 / 0.9 / 0.17); greedy, no backtracking or transpositions.
function score(text,q){text=text.toLowerCase();q=q.toLowerCase().trim();if(!q)return 1;let s=0,from=0,prev=-1;
  for(const ch of q){const i=text.indexOf(ch,from);if(i<0)return 0;
    s+=i===prev+1?1:/[\s\-_/.]/.test(text[i-1]??' ')?0.9:0.17;prev=i;from=i+1}
  return s/q.length*(text.startsWith(q)?1:0.99)}
const D=document.querySelector('.pal'),I=D.querySelector('input'),L=D.querySelector('ul'),W=D.querySelector('.wrap'),E=D.querySelector('.empty');
const CMDS=[{id:'new',label:'New entry',keywords:['create']},{id:'set',label:'Settings',keywords:['prefs']}]; // + run fns
let shown=[],active=0;
function render(){const q=I.value;shown=CMDS.map(c=>({c,s:Math.max(score(c.label,q),...(c.keywords||[]).map(k=>score(k,q)))}))
  .filter(x=>x.s>0).sort((a,b)=>b.s-a.s).map(x=>x.c);active=0;
  L.replaceChildren(...shown.map((c,i)=>{const li=document.createElement('li');li.id='o-'+c.id;li.role='option';li.textContent=c.label;
    li.onpointermove=()=>select(i);li.onclick=()=>run(c);return li}));
  E.hidden=shown.length>0;select(0);W.style.setProperty('--list-h',Math.min(L.scrollHeight,400)+'px')}
function select(i){if(!shown.length){I.removeAttribute('aria-activedescendant');return}
  active=(i+shown.length)%shown.length; // loop
  [...L.children].forEach((li,j)=>li.setAttribute('aria-selected',j===active));
  I.setAttribute('aria-activedescendant',L.children[active].id);L.children[active].scrollIntoView({block:'nearest'})}
function run(c){D.close();console.log('run',c.id)}
I.addEventListener('input',render);
I.addEventListener('keydown',e=>{const k=e.key,v=e.ctrlKey;
  if(k==='ArrowDown'||(v&&(k==='n'||k==='j'))){e.preventDefault();select(active+1)}
  else if(k==='ArrowUp'||(v&&(k==='p'||k==='k'))){e.preventDefault();select(active-1)}
  else if(k==='Home'){e.preventDefault();select(0)}else if(k==='End'){e.preventDefault();select(-1)}
  else if(k==='Enter'&&shown[active]){e.preventDefault();run(shown[active])}});
document.addEventListener('keydown',e=>{if((e.metaKey||e.ctrlKey)&&e.key.toLowerCase()==='k'){e.preventDefault();
  if(D.open)D.close();else{D.showModal();I.value='';render();I.focus()}}});
```
`li.role=` needs Safari 16+; use `setAttribute('role','option')` for older WebViews. On phones, give ⌘K a visible 48px trigger button; there is no hardware keyboard.

**4. Background scale behind the sheet** (Vaul's numbers, CSS with one JS var)
```css
.app{transition:transform .5s cubic-bezier(.32,.72,0,1),border-radius .5s cubic-bezier(.32,.72,0,1);transform-origin:top center}
body[data-sheet-open] .app{border-radius:8px;overflow:hidden;
  transform:scale(var(--bg-scale)) translate3d(0,calc(env(safe-area-inset-top) + 14px),0)}
@media (prefers-reduced-motion:reduce){body[data-sheet-open] .app{transform:none;border-radius:0}}
```
`document.body.style.setProperty('--bg-scale',(innerWidth-26)/innerWidth)` *(src formula)*; toggle `data-sheet-open` in `setOpen`. `transform-origin` is my choice. Vaul also sets body background black behind the wrapper (`setBackgroundColorOnScale`).

## Gotchas (WebKit/iOS, Capacitor keyboard, scroll lock)
- **Pointer vs native scroll**: once WebKit claims a touch as a pan it fires `pointercancel`, which ends your drag. That's why recipe 2 drives the scroll area with non-passive `touchmove` + `preventDefault`, and keeps `touch-action:none` on the handle only.
- **Keyboard**: Vaul turns off the browser's focus auto-scroll and resizes from `visualViewport` (height = viewport − offset, bottom = max(diff, 0)). Emil's trade-off: a short delay, because the new height only arrives after the keyboard is fully shown. In Capacitor, the Keyboard plugin's resize mode decides whether the WebView, body or nothing resizes, and that changes whether `visualViewport` or `100dvh` moves. UNVERIFIED: test per mode on device. A desktop browser cannot reproduce this; see the `webview-ui` skill.
- **Scroll lock**: Vaul ships `disablePreventScroll` (default `true`) and `noBodyStyles`. iOS ignores `overflow:hidden` on `body` for touch scroll in some versions, the usual workaround being `position:fixed` on body plus restoring `scrollY` (UNVERIFIED for current WKWebView). `<dialog>.showModal()` makes the rest of the page inert but does not stop scroll chaining; add `overscroll-behavior:contain` on inner scrollers.
- **Input zoom**: inputs under 16px font trigger iOS zoom-on-focus (widely documented, not checked this run).
- **Safe areas**: add `env(safe-area-inset-bottom)` to the sheet padding and toaster offset; Vaul's background push uses `env(safe-area-inset-top) + 14px`.
- **Runtime CSS injection** (Sonner/Vaul `__insertCSS`): a strict CSP without `'unsafe-inline'` style allowance will block it. UNVERIFIED whether a nonce option exists.
- **Vaul is frozen at React-19-RC-era peers**; any Radix Dialog breaking change won't be patched upstream.

## Use / don't use (for Kenneth's stack)
- **Prototypes (React/TS/Tailwind v4/Framer)**: use **Sonner** freely (active, zero deps, MIT). Use **cmdk** for any ⌘K. It's stable, unstyled, and pairs with shadcn's `Command`. Vaul: fine for a throwaway prototype, but it's unmaintained and you'd own any bug. For anything that lives, prefer the shadcn Drawer (which wraps Vaul; same risk), a Radix Dialog + Framer `drag="y"` with `dragElastic`, or recipe 2.
- **Alt. Ego production (vanilla, Capacitor, CSS-only motion, no WebGL)**: none of the three can ship there, since all are React. Use recipes 1–3 and keep the stolen *numbers*: 400ms ease stack, 0.05 scale step, 14px gap, 4000ms lifetime, `cubic-bezier(.32,.72,0,1)` at 500ms, velocity 0.4 px/ms or 25% height, 100ms scroll lock. Recipe 4 is optional; it's heavy on low-end Android WebViews, so measure first.
- **Don't** copy Sonner's reduced-motion branch blindly (it kills all transitions, including opacity); keep short opacity fades.
- **Don't** set a CSS variable per drag frame on a large subtree (Emil's own lag finding); write `transform` on the one element.

## Sources (URLs actually fetched)
- https://emilkowal.ski/ui/building-a-toast-component
- https://emilkowal.ski/ui/building-a-drawer-component
- https://github.com/emilkowalski/vaul (unmaintained notice) · https://raw.githubusercontent.com/emilkowalski/vaul/main/README.md
- https://raw.githubusercontent.com/emilkowalski/vaul/main/src/constants.ts · …/src/index.tsx · …/src/helpers.ts · …/src/style.css
- https://raw.githubusercontent.com/emilkowalski/sonner/main/README.md · …/src/index.tsx · …/src/styles.css · …/src/types.ts
- https://github.com/pacocoursey/cmdk · https://raw.githubusercontent.com/dip/cmdk/main/cmdk/src/index.tsx · …/cmdk/src/command-score.ts
- https://registry.npmjs.org/sonner · /vaul · /cmdk (versions, licenses, deps, maintainers)
- https://api.github.com/repos/emilkowalski/sonner · /emilkowalski/vaul · /pacocoursey/cmdk → dip/cmdk · /dip/cmdk/releases/latest
- https://unpkg.com/sonner@2.0.8/dist/index.mjs · vaul@1.1.2 · cmdk@1.1.1 (checked the `'use client'` banner and CSS injection)
