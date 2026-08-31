/* App UI — touch-target audit.
 *
 * Paste into the console (or run through browser_evaluate) with the app on
 * screen AT PHONE WIDTH. Answers one question: which tappable things are
 * smaller than a finger.
 *
 * WHY A RUNTIME AUDIT AND NOT A GREP. The hit area is the BOX, not the ink, and
 * the box is the product of padding, line-height, flex sizing and whatever the
 * parent did. No stylesheet read tells you how big a button actually is.
 *
 * THE NUMBER. 48 CSS px, not 44. iOS HIG says 44pt, Material 3 says 48dp; 48
 * satisfies both and removes a decision. Targets should also be >= 8px apart.
 *
 * -------------------------------------------------------------------------
 * v2 (2026-08-30). v1 measured `getBoundingClientRect()` alone and was WRONG
 * in a way that mattered: a control can have a small visible box and a large
 * hit area, via a transparent absolutely-positioned pseudo-element. v1 kept
 * reporting two already-fixed controls as defects, which is how a tool trains
 * people to ignore it. v2 probes the EFFECTIVE hit area with elementFromPoint
 * and reports both numbers.
 *
 * THE TRAP THAT COST THE MOST TIME, now handled: elementFromPoint works in
 * VIEWPORT coordinates, so an off-screen element returns null — which reads
 * exactly like "covered by something". Every probe below scrolls the element
 * into view first and refuses to report on one it could not place on screen.
 * -------------------------------------------------------------------------
 *
 * Usage:  await touchTargets()        // current screen
 *         await auditAllScreens()     // Alt. Ego: every world + sub-screen
 *         coveredTargets()            // what is hidden under fixed chrome
 */
const _TT_SEL = 'button, a[href], input, select, textarea, [onclick], [role="button"], [role="tab"], [role="switch"]';
const _ttWait = (ms) => new Promise(r => setTimeout(r, ms));

/* THREE different visibility tests exist and they are not interchangeable:
     - offsetParent  -> is it in LAYOUT
     - opacity / visibility -> is it PAINTED
     - pointer-events -> can it be TAPPED
   A touch-target audit cares about the third, and v2 initially used only the
   first. That reported the Field Map's CLOSED detail panel -- which hides with
   `opacity: 0; pointer-events: none` rather than `display: none`, so it stays
   in layout -- as an unreachable close button. It is not a bug; it is a panel
   that is shut. Anything inside a non-interactive ancestor is skipped. */
function _ttInteractive(el) {
  let n = el;
  while (n && n !== document.body) {
    const cs = getComputedStyle(n);
    if (cs.pointerEvents === 'none') return false;
    if (cs.visibility === 'hidden' || cs.visibility === 'collapse') return false;
    if (parseFloat(cs.opacity) === 0) return false;
    n = n.parentElement;
  }
  return true;
}

/* Effective hit radius: walk outward from the centre until the point stops
   resolving to this element. Catches pseudo-element hit expansion, which is the
   correct way to give a small control a big target. Returns null when the
   element could not be brought on screen — null means UNKNOWN, never PASS. */
async function _effectiveHit(el) {
  const abs = el.getBoundingClientRect().top + window.scrollY;
  const prevY = window.scrollY;
  window.scrollTo(0, Math.max(0, abs - innerHeight / 2));
  await _ttWait(60);
  const r = el.getBoundingClientRect();
  const cx = r.left + r.width / 2, cy = r.top + r.height / 2;
  if (cy < 0 || cy > innerHeight || cx < 0 || cx > innerWidth) { window.scrollTo(0, prevY); return null; }
  const owns = (dx, dy) => { const e = document.elementFromPoint(cx + dx, cy + dy); return e === el || el.contains(e); };
  if (!owns(0, 0)) { window.scrollTo(0, prevY); return { h: 0, w: 0, covered: true }; }
  let up = 0, down = 0, left = 0, right = 0;
  for (let d = 1; d <= 30; d++) { if (owns(0, -d)) up = d; else break; }
  for (let d = 1; d <= 30; d++) { if (owns(0, d)) down = d; else break; }
  for (let d = 1; d <= 30; d++) { if (owns(-d, 0)) left = d; else break; }
  for (let d = 1; d <= 30; d++) { if (owns(d, 0)) right = d; else break; }
  window.scrollTo(0, prevY);
  return { h: up + down + 1, w: left + right + 1, covered: false };
}

async function touchTargets(min = 48, label = 'current', probe = true) {
  const out = [];
  for (const el of document.querySelectorAll(_TT_SEL)) {
    if (!el.offsetParent) continue;                       // not in layout
    if (!_ttInteractive(el)) continue;                    // painted-but-untappable
    const r = el.getBoundingClientRect();
    if (!r.width || !r.height) continue;
    if (r.height >= min && r.width >= min) continue;
    // Inside a bigger tappable thing? Then the finger has somewhere to land.
    let p = el.parentElement, parentHit = null;
    while (p && p !== document.body) {
      if (p.matches(_TT_SEL)) { const pr = p.getBoundingClientRect();
        if (pr.height >= min && pr.width >= min) parentHit = Math.round(pr.height) + 'x' + Math.round(pr.width);
        break; }
      p = p.parentElement;
    }
    const hit = probe ? await _effectiveHit(el) : null;
    out.push({
      where: label,
      sel: (el.id ? '#' + el.id : '') + '.' + String(el.className || el.tagName).trim().split(/\s+/).slice(0, 2).join('.'),
      boxW: Math.round(r.width), boxH: Math.round(r.height),
      hitW: hit ? hit.w : null, hitH: hit ? hit.h : null,
      // A control PASSES if its effective hit clears the floor, even when the
      // visible box does not. That is the intended shape for small affordances.
      verdict: !hit ? 'UNKNOWN — could not place on screen'
             : hit.covered ? 'COVERED — something is on top'
             : (hit.h >= min && hit.w >= min) ? 'ok (hit area expanded)'
             : 'UNDER',
      parentHit,
      text: (el.textContent || el.value || el.placeholder || '').trim().slice(0, 30)
    });
  }
  return out;
}

/* Alt. Ego shell: walk every world and sub-screen, de-duplicated by selector.
   A single-screen audit under-reports this app by roughly 5x — hidden
   sub-screens stay in the DOM, so offsetParent filtering plus driving every
   screen are both mandatory. */
async function auditAllScreens(min = 48) {
  const seen = new Map();
  const take = async (label) => (await touchTargets(min, label)).forEach(h => { if (!seen.has(h.sel)) seen.set(h.sel, h); });

  _applyWorld('home'); await _ttWait(150); await take('home');
  _applyWorld('astra'); await _ttWait(150);
  for (const t of document.querySelectorAll('.world-subnav-tab[data-astra]')) {
    switchAstraScreen(t.dataset.astra); await _ttWait(60); await take('astra/' + t.dataset.astra);
  }
  _applyWorld('higher'); await _ttWait(150);
  for (const t of document.querySelectorAll('.world-subnav-tab[data-higher]')) {
    switchHigherScreen(t.dataset.higher); await _ttWait(60); await take('higher/' + t.dataset.higher);
  }
  _applyWorld('brotherhood'); await _ttWait(150);
  for (const n of ['roll', 'house']) { switchBrotherhoodScreen(n); await _ttWait(80); await take('bro/' + n); }

  const hits = [...seen.values()];
  const real = hits.filter(h => h.verdict === 'UNDER' || h.verdict === 'COVERED — something is on top');
  return {
    viewport: [innerWidth, innerHeight], min,
    flagged: hits.length,
    realDefects: real.length,
    rescuedByHitArea: hits.filter(h => h.verdict.startsWith('ok')).length,
    unknown: hits.filter(h => h.verdict.startsWith('UNKNOWN')).length,
    defects: real.sort((a, b) => a.hitH - b.hitH),
    all: hits
  };
}

/* Companion: does anything FIXED sit on top of a tappable thing? A target can be
   a perfect 48px and still be unreachable. This is how the event-log pill
   covering the Roll's docked row was found on 2026-08-30. */
function coveredTargets() {
  const out = [];
  document.querySelectorAll(_TT_SEL).forEach(el => {
    if (!el.offsetParent || !_ttInteractive(el)) return;
    const r = el.getBoundingClientRect();
    if (!r.width || !r.height) return;
    const x = r.left + r.width / 2, y = r.top + r.height / 2;
    if (x < 0 || y < 0 || x > innerWidth || y > innerHeight) return;   // off-screen != covered
    const top = document.elementsFromPoint(x, y)[0];
    if (top && top !== el && !el.contains(top) && !top.contains(el)) {
      out.push({
        target: (el.id ? '#' + el.id : '') + '.' + String(el.className || '').trim().slice(0, 34),
        coveredBy: (top.id ? '#' + top.id : '') + '.' + String(top.className || top.tagName).trim().slice(0, 34),
        text: (el.textContent || '').trim().slice(0, 24)
      });
    }
  });
  return out;
}
