// R3 2026-10-28: the app's real ENGINE in a Node vm, for when the box can't spare a Chromium.
// Slices `const ENGINE = (function () {` .. `})();` out of alt-ego-app.html, loads the vendored
// luxon + astronomy-engine into the same context, and shims localStorage + fetch (files under ROOT).
// Parity with the browser path is checked against a stored earlystop run (r3parity.mjs) before use.
import fs from 'node:fs';
import vm from 'node:vm';

export function loadEngine(ROOT) {
  ROOT = ROOT.replace(/\\/g, '/').replace(/\/$/, '');
  const html = fs.readFileSync(ROOT + '/alt-ego-app.html', 'utf8');
  const a = html.indexOf('const ENGINE = (function () {');
  const b = html.indexOf('\n})();', a);
  if (a < 0 || b < 0) throw new Error('ENGINE IIFE not found');
  // ARCHETYPES + SHADOWS live after the IIFE in the same <script> and are read lazily by the engine.
  const c = html.indexOf('const ARCHETYPES = {', b), d = html.indexOf('const SHADOWS = {', c), e = html.indexOf('\n', d);
  if (c < 0 || d < 0) throw new Error('ARCHETYPES / SHADOWS not found');
  let src = html.slice(a, b + 6) + '\n' + html.slice(c, e) + '\n;globalThis.ENGINE = ENGINE; globalThis.__ARCH = Object.keys(ARCHETYPES);';
  // R3_CHART_W overrides CHART_PRIOR_WEIGHT (sweep only; the app file is never touched).
  // R3_PATCH=scalefix: size the dilemma nudge from the WRITTEN signal only (floor = one keyword hit,
  // 0.8 x 1.4), so the chart term can no longer set its own scale. Keyword bases are 0 or >= 1.12,
  // so chart-off results are unchanged by construction. Sim only.
  if (process.env.R3_PATCH === 'scalefix') {
    const before = 'const scale = Math.max(...Object.keys(ARCHETYPES).map(base), 1e-9);';
    if (!src.includes(before)) throw new Error('scale line not found');
    src = src.replace(before, 'const scale = Math.max(...Object.keys(ARCHETYPES).map(k => (ex.archetypeUpdates[k] || 0) * 1.4), 1.12);');
  }
  if (process.env.R3_CHART_W != null) {
    const before = 'const CHART_PRIOR_WEIGHT = 0.25;';
    if (!src.includes(before)) throw new Error('CHART_PRIOR_WEIGHT line not found');
    src = src.replace(before, 'const CHART_PRIOR_WEIGHT = ' + (+process.env.R3_CHART_W) + ';');
  }
  const mem = new Map();
  const localStorage = { getItem: k => (mem.has(k) ? mem.get(k) : null), setItem: (k, v) => mem.set(k, String(v)), removeItem: k => mem.delete(k), clear: () => mem.clear(), key: i => [...mem.keys()][i] ?? null, get length() { return mem.size; } };
  const fetch = async (url) => {
    const p = ROOT + decodeURIComponent(String(url).split('?')[0]);
    if (!p.startsWith(ROOT + '/assets/') || !fs.existsSync(p)) return { ok: false, status: 404, json: async () => null };
    const t = fs.readFileSync(p, 'utf8');
    return { ok: true, status: 200, json: async () => JSON.parse(t), text: async () => t };
  };
  const ctx = { console: { log() {}, warn() {}, info() {}, error: console.error, debug() {} }, localStorage, fetch, setTimeout, clearTimeout, Date, Math, JSON, Intl,
    location: { search: '', hostname: 'localhost', origin: 'http://localhost', href: 'http://localhost/app' },
    navigator: { userAgent: 'node-vm' }, document: { addEventListener() {}, querySelector: () => null, getElementById: () => null, documentElement: { classList: { add() {}, contains: () => false } } },
    addEventListener() {}, crypto: globalThis.crypto, TextEncoder, TextDecoder, URL, URLSearchParams };
  ctx.window = ctx; ctx.self = ctx; ctx.globalThis = ctx;
  // E3 2026-10-28: the app reads globalThis.ALTEGO_CHART_SCORE ('prior' | '0.05' | 'off') on engines
  // from 674916f on; unset = the app's own default. Lets r3prior's chart-off live replication run there.
  if (process.env.ALTEGO_CHART_SCORE) ctx.ALTEGO_CHART_SCORE = process.env.ALTEGO_CHART_SCORE;
  // Secondary/shadow wheel (feat/secondary-shadow-wheel-2026-10-28 on): a JSON override of the app's
  // SECONDARY_SHADOW config, e.g. {"mode":"on","lambda":1,"mu":0.25}. Unset = the app's own default.
  if (process.env.ALTEGO_SECONDARY_SHADOW) ctx.ALTEGO_SECONDARY_SHADOW = process.env.ALTEGO_SECONDARY_SHADOW;
  vm.createContext(ctx);
  for (const v of ['/assets/vendor/luxon-3.4.4.min.js', '/assets/vendor/astronomy-engine-2.1.19.min.js']) vm.runInContext(fs.readFileSync(ROOT + v, 'utf8'), ctx, { filename: v });
  if (typeof ctx.Astronomy !== 'object') throw new Error('Astronomy did not load in vm');
  vm.runInContext(src, ctx, { filename: 'alt-ego-app.html#ENGINE' });
  return { ENGINE: ctx.ENGINE, ctx };
}
