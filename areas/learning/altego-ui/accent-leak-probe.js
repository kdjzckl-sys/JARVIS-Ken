/* Alt. Ego UI — accent-leak probe.
 *
 * Paste into the console (or run through browser_evaluate) with a world surface
 * on screen. Answers one question: is this world wearing another world's accent?
 *
 * Why a runtime probe and not a grep. The leaks that matter are INHERITED --
 * `.dash-card-label` is magenta because of a rule three files away scoped to
 * `.world-content[data-world="higher"]`, and a component-level stylesheet read
 * will never show it. Walking computed styles is the only way to see what the
 * pixel actually is. Every leak found on 2026-08-29 was of this kind; none were
 * visible in the rules for the component itself.
 *
 * Usage:  accentLeaks('.hs-instrument')
 *         accentLeaks('.hs-instrument', 'cyan')   // also flag anything NOT the world accent
 */
function accentLeaks(rootSel, ownAccent) {
  const NAMED = {
    '157, 127, 255': 'violet  (Astra)',
    '199, 125, 255': 'magenta (currently Higher-Self in the app)',
    '111, 226, 255': 'cyan    (currently Brotherhood in the app)',
    '232, 184, 75':  'gold    (Brotherhood per principles.md)'
  };
  const PROPS = ['color', 'borderLeftColor', 'borderRightColor', 'borderTopColor',
                 'borderBottomColor', 'backgroundColor', 'outlineColor', 'fill', 'stroke'];
  const root = document.querySelector(rootSel);
  if (!root) return { error: 'no element for ' + rootSel };

  const hits = [];
  [root, ...root.querySelectorAll('*')].forEach(el => {
    const cs = getComputedStyle(el);
    PROPS.forEach(prop => {
      const v = cs[prop];
      if (!v) return;
      const m = v.match(/(\d+, \d+, \d+)/);
      if (!m || !NAMED[m[1]]) return;
      // A near-transparent wash is not a leak worth reporting; 0.05 is the
      // floor below which the hue is not perceptible over the void.
      const a = v.match(/rgba?\([^)]*?([\d.]+)\)$/);
      const alpha = v.startsWith('rgba') && a ? parseFloat(a[1]) : 1;
      if (alpha <= 0.05) return;
      const hue = NAMED[m[1]];
      if (ownAccent && hue.indexOf(ownAccent) === 0) return;   // its own accent is not a leak
      hits.push({
        el: (el.id ? '#' + el.id : '') + '.' + (el.className || el.tagName).toString().trim().slice(0, 44),
        prop, value: v, hue,
        text: (el.textContent || '').trim().slice(0, 40)
      });
    });
  });
  return { root: rootSel, leaks: hits.length, hits };
}

/* Companion: nothing in a fixed-canvas world may clip its own text. Run after
 * any type or width change -- a register that reads correctly and truncates is
 * still broken. */
function clippedText(rootSel) {
  const root = document.querySelector(rootSel);
  if (!root) return { error: 'no element for ' + rootSel };
  const out = [];
  root.querySelectorAll('*').forEach(el => {
    if (el.children.length) return;
    if (!el.textContent.trim()) return;
    if (el.scrollWidth > el.clientWidth + 1) {
      out.push({ el: (el.className || el.tagName).toString().slice(0, 44),
                 text: el.textContent.trim().slice(0, 50),
                 scrollW: el.scrollWidth, clientW: el.clientWidth });
    }
  });
  return { root: rootSel, clipped: out.length, out,
           docOverflowX: document.documentElement.scrollWidth > document.documentElement.clientWidth };
}
