# Raycast (studied product) — a search-first launcher whose extension API forces one interaction grammar on thousands of third-party commands

> Studied 2026-10-16 · `@raycast/api` **2.8.2** (npm `latest`, MIT, fetched 2026-10-16) · Evidence: developers.raycast.com API reference + store guidelines (HTML and `.md` variants), raycast.com shipped CSS (6 Next.js chunks), Raycast blog "A fresh look and feel" (Thomas Paul Mann, 2022-07-19), npm registry. No login. Product not run on this box: anything about live app behaviour that the docs do not state is marked **INFERRED** or **UNVERIFIED**.

Raycast is not a component library to install. It is the reference for a *grammar*: search bar → filtered list → one primary verb on Enter → every other verb behind ⌘K. For the cmdk component itself see `emil-kowalski-libs.md`. This file is about the rules that make a palette feel like Raycast.

## The interaction grammar

**Search-first root.** The blog states it plainly: "The search bar is at the center of Raycast. Almost every interaction goes through it." The 2022 redesign made the bar bigger "to reflect its importance" and enlarged the leading result icon "making it quicker to scan" (blog). The typical flow is "open Raycast and type in what you're looking for until you press enter" (blog, Compact Mode section). Three stated design principles: **fast, simple, delightful**.

**Four view types, nothing else.** Top-level views are `List`, `Grid`, `Detail` (markdown), `Form` (docs: every one takes `isLoading` and `actions`). An extension cannot draw arbitrary UI; it picks one of these four and fills it. `List` can split into list + detail pane via `isShowingDetail` (List docs).

**Filtering is the platform's job by default.** "Use built-in filtering for best performance"; built-in filtering indexes item `title` plus `keywords` (List docs). Setting `onSearchTextChange` implicitly turns built-in filtering off; `throttle` is recommended for async filtering. A second filter dimension goes in `searchBarAccessory` (a `List.Dropdown` on the right of the search bar, opened with **⌘P**) (List docs). Pagination is built in: `pagination={{onLoadMore, hasMore, pageSize}}` and Raycast renders `pageSize` placeholder rows while loading (List docs, API ≥1.69.0).

**Push/pop navigation, owned by the platform.** `useNavigation()` returns `push(component, onPop)` and `pop()`; "When a user presses ESC, we automatically pop to the previous component" (Navigation docs). Store guidelines: "Avoid introducing your own navigation stack. Extensions that just replace the view's content when it's expected to push a new screen will be rejected."

**ActionPanel: primary, secondary, everything else.** Verbatim (ActionPanel docs): "The first and second action become the primary and secondary action. They automatically get the default keyboard shortcuts assigned. In List, Grid, and Detail, this is ↵ for the primary and ⌘ ↵ for the secondary action. In Form it's ⌘ ↵ for the primary and ⌘ ⇧ ↵ for the secondary." A custom shortcut on the primary/secondary "won't be displayed in the Action Panel". Panels group with `ActionPanel.Section`; `ActionPanel.Submenu` "replaces the current ActionPanel with its children" (e.g. pick a label), can auto-focus and has its own filtering.

**⌘K action bar.** Blog: "Pressing ⌘K in Raycast lets you find and take any action in the app." The 2022 redesign moved actions, toasts and navigation titles into one bottom bar: left = navigation title or the active toast; right = "actions available in the current context, along with their keyboard shortcut. This lets users learn action shortcuts." That footer is the teaching surface: every visit shows the verb and its key.

**Errors stay in flow.** Best Practices: "aim not to disrupt the user's flow just because something went wrong"; if the network fails but cache exists, "show the cache"; surface the error as a `Toast` (`Toast.Style.Failure`). Toasts live inside the window, not as OS notifications (blog).

## Conventions the API enforces (why 1,000s of extensions feel like one app)

The consistency comes from three layers, strongest first.

1. **Structural (cannot be broken).** Only four view types; the action order *is* the shortcut binding (first = ↵, second = ⌘↵), so an author cannot invent a different "default"; navigation is only push/pop with Esc handled by the host; loading is one boolean prop; the empty state is a slot (`List.EmptyView`, `Grid.EmptyView`). Authors supply data and verbs; the host owns layout, focus, keys and motion.
2. **Vocabulary (opt-in, nudged).** `Keyboard.Shortcut.Common` is a shared table "to keep a consistent user experience throughout Raycast" and "preserve muscle memory" (Keyboard docs). macOS / Windows values from that table:

| Name | macOS | Windows | Name | macOS | Windows |
|---|---|---|---|---|---|
| Copy | ⌘⇧C | ctrl+shift+C | New | ⌘N | ctrl+N |
| CopyName | ⌘⌥C | ctrl+alt+C | Open | ⌘O | ctrl+O |
| CopyPath | ⌘⌃C | alt+shift+C | OpenWith | ⌘⇧O | ctrl+shift+O |
| Save | ⌘S | ctrl+S | Pin | ⌘. | ctrl+. |
| Duplicate | ⌘D | ctrl+shift+S | Refresh | ⌘R | ctrl+R |
| Edit | ⌘E | ctrl+E | Remove | ⌃X | ctrl+D |
| MoveUp / MoveDown | ⌘⌥↑ / ⌘⌥↓ | ctrl+alt+↑/↓ | RemoveAll | ⌃⇧X | ctrl+alt+D |
| ToggleQuickLook | ⌘Y | ctrl+Y | CopyDeeplink | ⌘⇧C | ctrl+shift+C |

   Note Remove is ⌃X (not ⌘⌫) and the destructive verbs sit on the control key, away from ⌘ muscle memory. Ambiguous modifiers (`cmd`/`ctrl`/`windows`) must be specified per platform.
3. **Editorial (enforced by store review)** — `basics/prepare-an-extension-for-store`: command titles are `<verb> <noun>` or `<noun>`, no articles (`Search Emoji`, not `Search an Emoji`); extension titles prefer nouns (`Emoji Search`); action titles in Title Case (`Copy to Clipboard`, not `Copy url`); icons on all actions or none; a submenu action ends in `…` and children do not repeat the parent (`Set Priority…` → `Low`, `Medium`, `High`); never leave the search bar without a placeholder; don't set `navigationTitle` on the root (it is the command name), keep nested titles short (Jira uses the issue key); no "flickering empty state" — never render an empty list before data arrives, show `isLoading` instead.

Why it works: the host renders everything, so the visual layer is free; the *grammar* is cheap to learn once and transfers to every command. Review catches what the types cannot.

## Visual tokens extracted from shipped CSS

Fetched from `https://www.raycast.com/_next/static/immutable/chunks/<hash>.css` on 2026-10-16. Hashes rotate per deploy; re-fetch before trusting. These are the **marketing site's** tokens, not the macOS app's. Treat as reference for a dark launcher palette, not an exact app spec (**UNVERIFIED** against the app).

| Token | Value | File |
|---|---|---|
| `--grey-50…900` | `#e6e6e6 #cdcece #9c9c9d #6a6b6c #434345 #2f3031 #1b1c1e #111214 #0c0d0f #07080a` | `3-szg5v00r-3v.css` |
| `--color-bg` / `-100…400` | `var(--grey-900)` / `#101111 #18191a #313133 #494b4d` | `3-szg5v00r-3v.css` |
| `--color-fg` / `-200…400` | `#f4f4f6` / `#c2c7ca #78787c #5e6366` | `3-szg5v00r-3v.css` |
| `--color-border` | `#242728` | `3-szg5v00r-3v.css` |
| status | red `#ff6161`, green `#59d499`, yellow `#ffc533`, blue `#57c1ff`; each with a `…26` (15% alpha) "transparent" twin | `3-szg5v00r-3v.css` |
| brand red | `--red-dark:#ff6363` (hover `#ff6363d9`) | `3-szg5v00r-3v.css` |
| button | bg `#ffffffd0`, hover `#fff`, fg `#18191a` | `3-szg5v00r-3v.css` |
| spacing | `4 8 12 16 20 24 32 40 48 56 64 80 96 112 168 224` px (`--spacing-0-5…13`) | `3-szg5v00r-3v.css` |
| radius | `--radius-md:6px`; `--radius:8px` (grid item in `AppWindow-module`) | `3-szg5v00r-3v.css`, `36itj4davfnhf.css` |
| app-window mock | macOS `--window-radius:26px; --window-background:#111217`; `[data-platform=windows]` `8px; #262626; font "Segoe UI Variable","Segoe UI",Inter` | `3sbjjo5vohbfz.css` |
| keycap gradient | `--key-bg-start-color` `#121212/#151515/#161616` → `--key-bg-end-color` `#0d0d0d/#222` (**INFERRED**: rendered keycaps) | `36itj4davfnhf.css` |
| fonts | `--font-inter`, `--font-geist-mono`, `--font-jetbrains-mono` (= `--monospace-font`), `--font-instrument-serif`, `--font-vt323` | `3sbjjo5vohbfz.css` et al. |
| easing | `cubic-bezier(.23,1,.32,1)` ×15 and `(.4,0,.22,.96)` ×4 in `36itj4davfnhf.css`; `(.16,1,.3,1)` ×7 across `0osfq-buv3--h.css`/`3sbjjo5vohbfz.css`; `(.4,0,.2,1)` ×3 | as listed |
| navbar | `--navbar-height` 58px / 76px (breakpoint pair, **INFERRED**) | `3-szg5v00r-3v.css` |

Readable lesson: near-black neutrals stepped in tiny increments (`#07080a` → `#111214` → `#1b1c1e`), one warm brand red, status colours always paired with a 15%-alpha fill, and a strong ease-out (`.23,1,.32,1` is an expo-ish out curve). The platform switch (26px rounded macOS window vs 8px Windows window with Segoe) shows they theme *per OS*, not one look everywhere.

## Replicate without the dependency (clean-room vanilla)

Original code, no Raycast assets. One file: root list → push detail → ↵ primary, ⌘/Ctrl+↵ secondary, ⌘/Ctrl+K action menu with its own search, Esc pops in a fixed order, 48px rows, tap = primary, `⋯` = actions on touch.

```html
<div class="pal" role="dialog" aria-label="Command palette">
  <div class="top"><button id="back" hidden aria-label="Back">‹</button>
    <input id="q" role="combobox" aria-controls="list" aria-expanded="true" autocomplete="off"></div>
  <ul id="list" role="listbox"></ul>
  <footer><span id="crumb"></span><span id="hint"></span></footer>
  <div id="sheet" hidden><input id="aq" placeholder="Search actions…" autocomplete="off"><ul id="alist" role="listbox"></ul></div>
</div>
<style>
:root{--bg:#101111;--panel:#18191a;--line:#242728;--fg:#f4f4f6;--mut:#78787c;--sel:#ffffff14;--accent:#ff6363;--ease:cubic-bezier(.23,1,.32,1)}
.pal{position:relative;width:min(720px,100vw - 32px);margin:10vh auto;background:var(--bg);color:var(--fg);border:1px solid var(--line);border-radius:12px;overflow:hidden;font:15px/1.3 Inter,system-ui,sans-serif}
.top{display:flex;border-bottom:1px solid var(--line)} #q,#aq{flex:1;font-size:18px;padding:16px;background:none;border:0;color:inherit;outline:none}
#back{background:none;border:0;color:var(--mut);font-size:22px;min-width:48px}
ul{list-style:none;margin:0;padding:6px;max-height:min(420px,60vh);overflow:auto}
li{display:flex;align-items:center;gap:12px;min-height:48px;padding:0 12px;border-radius:8px;cursor:default}
li[aria-selected=true]{background:var(--sel)} li small{color:var(--mut);margin-left:auto} li .more{display:none}
@media (pointer:coarse){li .more{display:block;min-width:44px;min-height:44px;background:none;border:0;color:var(--mut)}}
footer{display:flex;justify-content:space-between;padding:8px 14px;border-top:1px solid var(--line);color:var(--mut);font-size:12px}
kbd{border:1px solid var(--line);border-radius:4px;padding:0 4px;font:11px ui-monospace,monospace}
#sheet{position:absolute;right:8px;bottom:44px;width:320px;max-width:calc(100% - 16px);background:var(--panel);border:1px solid var(--line);border-radius:10px;box-shadow:0 12px 40px #000a;transition:opacity .18s var(--ease),transform .18s var(--ease),visibility .18s}
#sheet[hidden]{display:block;visibility:hidden;opacity:0;transform:translateY(6px);pointer-events:none}
@media (prefers-reduced-motion:reduce){#sheet{transition:none}}
</style>
<script>
const MAC=/Mac|iP(hone|ad)/.test(navigator.platform), MOD=MAC?'⌘':'Ctrl+';
const isMod=e=>MAC?e.metaKey:e.ctrlKey, $=id=>document.getElementById(id);
const copy=t=>navigator.clipboard?.writeText(t);
const detail=it=>({title:it.title,placeholder:'Filter fields…',items:[
  {title:'Name',sub:it.title,actions:[{title:'Copy Name',run:()=>copy(it.title)}]},
  {title:'Area',sub:it.sub,actions:[{title:'Copy Area',run:()=>copy(it.sub)}]}]});
const items=[['Open Pipeline Board','auctus'],['Search Leads','auctus'],['Today’s Brief','kernel']].map(([title,sub])=>{
  const it={title,sub,keywords:[sub]}; it.actions=[
  {title:'Show Details',run:()=>push(detail(it))},
  {title:'Copy Title',run:()=>copy(title)},
  {title:'Pin',key:'mod+.',run:()=>toast('Pinned '+title)}]; return it;});
const stack=[{title:'JARVIS',placeholder:'Search commands…',items}];
let sel=0, shown=[], aSel=0, aShown=[];
const view=()=>stack[stack.length-1];
function match(it,q){const h=(it.title+' '+(it.keywords||[]).join(' ')).toLowerCase();return q.toLowerCase().split(/ +/).every(w=>h.includes(w));}
function row(it,i,cur,sc){return `<li role="option" id="o${sc}${i}" aria-selected="${i===cur}" data-i="${i}"><span>${it.title}</span><small>${it.sub||(it.key?it.key.replace('mod+',MOD):'')}</small>${sc?'':'<button class="more" aria-label="Actions">⋯</button>'}</li>`;}
function render(){const q=$('q').value; shown=view().items.filter(it=>match(it,q)); sel=Math.min(sel,Math.max(0,shown.length-1));
  $('list').innerHTML=shown.length?shown.map((it,i)=>row(it,i,sel,'')).join(''):'<li>No results</li>';
  $('q').setAttribute('aria-activedescendant',shown.length?'o'+sel:''); $('back').hidden=stack.length<2;
  $('crumb').textContent=view().title; const a=shown[sel]?.actions||[];
  $('hint').innerHTML=(a[0]?`${a[0].title} <kbd>↵</kbd> · `:'')+`Actions <kbd>${MOD}K</kbd>`;
  document.getElementById('o'+sel)?.scrollIntoView({block:'nearest'});}
function push(v){stack.push(v);closeSheet();$('q').value='';$('q').placeholder=v.placeholder;sel=0;render();$('q').focus();}
function pop(){if(stack.length>1){stack.pop();$('q').value='';$('q').placeholder=view().placeholder;sel=0;render();}}
function run(a){if(!a)return;closeSheet();a.run();}
function openSheet(){if(!shown[sel])return;$('sheet').hidden=false;$('aq').value='';aSel=0;renderSheet();$('aq').focus();}
function closeSheet(){if($('sheet').hidden)return;$('sheet').hidden=true;$('q').focus();}
function renderSheet(){aShown=shown[sel].actions.filter(a=>match(a,$('aq').value));
  $('alist').innerHTML=aShown.map((a,i)=>row({title:a.title,key:i===0?'↵':i===1?MOD+'↵':a.key},i,aSel,'a')).join('');}
function toast(m){$('crumb').textContent=m;setTimeout(render,1600);}
function keyOf(e){return (isMod(e)?'mod+':'')+(e.shiftKey?'shift+':'')+e.key.toLowerCase();}
document.addEventListener('keydown',e=>{const sheet=!$('sheet').hidden, n=sheet?aShown.length:shown.length;
  if(e.key==='ArrowDown'||e.key==='ArrowUp'){e.preventDefault();const d=e.key==='ArrowDown'?1:-1;
    if(sheet){aSel=(aSel+d+n)%n;renderSheet();}else if(n){sel=(sel+d+n)%n;render();}return;}
  if(isMod(e)&&e.key.toLowerCase()==='k'){e.preventDefault();sheet?closeSheet():openSheet();return;}
  if(e.key==='Enter'){e.preventDefault();if(sheet)return run(aShown[aSel]);const a=shown[sel]?.actions||[];return run(isMod(e)?a[1]:a[0]);}
  if(e.key==='Escape'){e.preventDefault();if(sheet)return closeSheet();if($('q').value){$('q').value='';return render();}return pop();}
  const hit=(shown[sel]?.actions||[]).find(a=>a.key&&a.key===keyOf(e)); if(hit){e.preventDefault();run(hit);}});
$('q').addEventListener('input',()=>{sel=0;render();}); $('aq').addEventListener('input',()=>{aSel=0;renderSheet();});
$('back').onclick=pop;
$('list').addEventListener('click',e=>{const li=e.target.closest('li[data-i]');if(!li)return;sel=+li.dataset.i;
  if(e.target.closest('.more')){render();return openSheet();} run(shown[sel].actions[0]);});
$('alist').addEventListener('click',e=>{const li=e.target.closest('li[data-i]');if(li)run(aShown[+li.dataset.i]);});
$('q').placeholder=view().placeholder; render(); $('q').focus();
</script>
```

Keyboard model notes. Focus never leaves the input: selection is `aria-activedescendant`, so typing always filters (the ARIA combobox pattern; **INFERRED** that Raycast behaves this way, since the bar never loses the caret in its marketing captures). Esc order is sheet → clear query → pop. Only "Esc pops" is documented; the clear-query-first step is **INFERRED** from common launcher practice, **UNVERIFIED** for Raycast. Mod maps to ⌘ on Mac and Ctrl elsewhere, mirroring the Common table. In production, escape `it.title` before putting it in `innerHTML`; the demo data is static.

## What transfers to Kenneth's surfaces

**JARVIS cockpit command bar (Next.js + Tailwind v4, dark).** Take all of it. One registry of commands `{title, keywords, os, actions[]}`, where `actions[0]` is the ↵ verb by construction. That is the single rule that makes 30 cockpits feel like one app. Adopt the Common shortcut table as-is (⌘R refresh, ⌘E edit, ⌘. pin, ⌃X remove) so there is one keymap across `/dash`, `/os/<id>`, `/network`. Put a persistent footer bar showing the view title, the primary verb with ↵ and "Actions ⌘K": the blog's argument that the footer *teaches* shortcuts is the cheapest onboarding there is. Naming rules carry over directly: `<Verb> <Noun>` commands, Title Case actions, `…` on submenus. Use cmdk (see `emil-kowalski-libs.md`) for the list mechanics and this file for the rules on top.

**WSO (Wall Street OS).** Deal rows are a `List` with `isShowingDetail`: list on the left, deal detail on the right, ↵ = open deal, ⌘↵ = secondary (copy deal ID or open source doc), ⌘K for the long tail (stage moves as a `Set Stage…` submenu). `searchBarAccessory` maps to a sector/stage dropdown on ⌘P. Destructive verbs go on ⌃, not ⌘, as Raycast does. Never render "No results" before the book loads (the flicker rule). That matters on a live book.

**Alt. Ego (vanilla on Capacitor, touch).** Transfers: search-first entry; one primary verb per row (tap = `actions[0]`); actions as a bottom sheet (the `⋯` button plus long-press **INFERRED** as the touch equivalent of ⌘K); push/pop navigation with a visible back button (hardware/gesture back = Esc); in-flow error toasts with cache fallback; skeleton rows instead of empty-state flicker; 48px rows (code above). Does **not** transfer: modifier shortcuts (⌘↵ has no touch equivalent, so the secondary action must be visible in the sheet), the shortcut-teaching footer (hide it on `pointer:coarse`), hover states, and the dense 4px-step type scale. The bottom sheet must sit above `env(safe-area-inset-bottom)` and the keyboard inset: see the `webview-ui` skill. Do not reuse Raycast's red `#ff6363` or the keycap motif as brand. Alt. Ego's accents are violet/cyan/gold (ratified).

## Sources (URLs actually fetched 2026-10-16)

- https://registry.npmjs.org/@raycast/api/latest (version 2.8.2, MIT)
- https://developers.raycast.com/api-reference/user-interface/action-panel
- https://developers.raycast.com/api-reference/user-interface/navigation
- https://developers.raycast.com/api-reference/keyboard
- https://developers.raycast.com/information/best-practices
- https://developers.raycast.com/api-reference/user-interface/list.md
- https://developers.raycast.com/basics/prepare-an-extension-for-store.md
- https://www.raycast.com/ and its stylesheets `/_next/static/immutable/chunks/{3sbjjo5vohbfz,0osfq-buv3--h,3-szg5v00r-3v,36itj4davfnhf,17q9r34jpyg60,19m2tvm6su3-r}.css`
- https://www.raycast.com/blog (index) and https://www.raycast.com/blog/a-fresh-look-and-feel
- Tried and failed: `developers.raycast.com/api-reference/user-interface/raycast-window-search-bar.md` (404, page moved; not used).
