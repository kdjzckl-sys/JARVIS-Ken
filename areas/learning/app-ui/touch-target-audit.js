/* App UI — touch-target audit.
 *
 * Paste into the console (or run through browser_evaluate) with the app on
 * screen AT PHONE WIDTH. Answers one question: which tappable things are
 * smaller than a finger.
 *
 * WHY A RUNTIME AUDIT AND NOT A GREP. The hit area is the BOX, not the ink, and
 * the box is the product of padding, line-height, flex sizing and whatever the
 * parent did. No stylesheet read tells you how big a button actually is. Every
 * layout claim this repo's UI lanes got wrong was wrong because someone looked
 * at a render instead of measuring a rect.
 *
 * THE NUMBER. 48 CSS px, not 44. iOS HIG says 44pt, Material 3 says 48dp; 48
 * satisfies both and removes a decision. Targets should also be >= 8px apart.
 *
 * KNOWN LIMITS, so nobody over-trusts the output:
 *   - It only sees what is CURRENTLY RENDERED (offsetParent non-null). Drive
 *     every world and sub-screen, or it silently under-reports. auditAllScreens()
 *     below does that for the Alt. Ego shell specifically.
 *   - A small element inside a larger tappable parent is a false positive. The
 *     `parentHit` column is there so you can spot those rather than chase them.
 *   - It cannot see a target that is large but OVERLAPPED by something fixed.
 *     That is a different bug; use elementsFromPoint for it.
 *
 * Usage:  touchTargets()                 // current screen
 *         auditAllScreens()              // Alt. Ego: every world + sub-screen
 */
function touchTargets(min = 48, label = 'current') {
  const SEL = 'button, a[href], input, select, textarea, [onclick], [role="button"], [role="tab"], [role="switch"]';
  const out = [];
  document.querySelectorAll(SEL).forEach(el => {
    if (!el.offsetParent) return;                        // not rendered
    const r = el.getBoundingClientRect();
    if (!r.width || !r.height) return;
    if (r.height >= min && r.width >= min) return;
    // Is it inside a bigger tappable thing? Then the finger has somewhere to land.
    let p = el.parentElement, parentHit = null;
    while (p && p !== document.body) {
      if (p.matches(SEL)) { const pr = p.getBoundingClientRect();
        if (pr.height >= min && pr.width >= min) { parentHit = Math.round(pr.height); }
        break; }
      p = p.parentElement;
    }
    out.push({
      where: label,
      sel: (el.id ? '#' + el.id : '') + '.' + String(el.className || el.tagName).trim().split(/\s+/).slice(0, 2).join('.'),
      w: Math.round(r.width), h: Math.round(r.height),
      shortBy: Math.max(0, min - Math.round(r.height)),
      parentHit,
      text: (el.textContent || el.value || el.placeholder || '').trim().slice(0, 30)
    });
  });
  return out;
}

/* Alt. Ego shell: walk every world and sub-screen, de-duplicated by selector.
   A single-screen audit under-reports by roughly 5x on this app. */
async function auditAllScreens(min = 48) {
  const seen = new Map();
  const take = (label) => touchTargets(min, label).forEach(h => { if (!seen.has(h.sel)) seen.set(h.sel, h); });
  const wait = (ms) => new Promise(r => setTimeout(r, ms));

  _applyWorld('home'); await wait(150); take('home');

  _applyWorld('astra'); await wait(150);
  for (const t of document.querySelectorAll('.world-subnav-tab[data-astra]')) {
    switchAstraScreen(t.dataset.astra); await wait(60); take('astra/' + t.dataset.astra);
  }
  _applyWorld('higher'); await wait(150);
  for (const t of document.querySelectorAll('.world-subnav-tab[data-higher]')) {
    switchHigherScreen(t.dataset.higher); await wait(60); take('higher/' + t.dataset.higher);
  }
  _applyWorld('brotherhood'); await wait(150);
  for (const n of ['roll', 'house']) { switchBrotherhoodScreen(n); await wait(80); take('bro/' + n); }

  const hits = [...seen.values()].sort((a, b) => (a.h * a.w) - (b.h * b.w));
  return {
    viewport: [innerWidth, innerHeight],
    min,
    total: hits.length,
    noParentRescue: hits.filter(h => !h.parentHit).length,
    hits
  };
}

/* Companion: does anything FIXED sit on top of a tappable thing? A target can be
   a perfect 48px and still be unreachable. This is how the event-log pill
   covering the Roll's docked row was found on 2026-08-30. */
function coveredTargets() {
  const SEL = 'button, a[href], input, select, textarea, [onclick], [role="button"], [role="tab"]';
  const out = [];
  document.querySelectorAll(SEL).forEach(el => {
    if (!el.offsetParent) return;
    const r = el.getBoundingClientRect();
    if (!r.width || !r.height) return;
    const x = r.left + r.width / 2, y = r.top + r.height / 2;
    if (x < 0 || y < 0 || x > innerWidth || y > innerHeight) return;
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
