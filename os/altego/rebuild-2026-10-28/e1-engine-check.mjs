// E1 (rebuild 2026-10-28): engine-level checks for the birth-first rebuild, no browser.
// Usage: node os/altego/rebuild-2026-10-28/e1-engine-check.mjs [ALTEGO_ROOT=C:/Users/lionelke/Downloads/altego-wt/birth]
// Loads the real ENGINE from alt-ego-app.html in a Node vm (same slicing as benchmark/r3vm.mjs),
// with an optional preset so the CHART_IN_SCORING switch can be tested both ways.
import fs from 'node:fs';
import vm from 'node:vm';

const ROOT = (process.argv[2] || 'C:/Users/lionelke/Downloads/altego-wt/birth').replace(/\\/g, '/').replace(/\/$/, '');
function load(preset = {}) {
  const html = fs.readFileSync(ROOT + '/alt-ego-app.html', 'utf8');
  const a = html.indexOf('const ENGINE = (function () {'), b = html.indexOf('\n})();', a);
  const c = html.indexOf('const ARCHETYPES = {', b), d = html.indexOf('const SHADOWS = {', c), e = html.indexOf('\n', d);
  const src = html.slice(a, b + 6) + '\n' + html.slice(c, e) + '\n;globalThis.ENGINE = ENGINE;';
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
    addEventListener() {}, crypto: globalThis.crypto, TextEncoder, TextDecoder, URL, URLSearchParams, ...preset };
  ctx.window = ctx; ctx.self = ctx; ctx.globalThis = ctx;
  vm.createContext(ctx);
  for (const v of ['/assets/vendor/luxon-3.4.4.min.js', '/assets/vendor/astronomy-engine-2.1.19.min.js']) vm.runInContext(fs.readFileSync(ROOT + v, 'utf8'), ctx, { filename: v });
  vm.runInContext(src, ctx, { filename: 'alt-ego-app.html#ENGINE' });
  return ctx.ENGINE;
}

const results = [];
const ok = (name, pass, detail) => { results.push(pass); console.log(`${pass ? 'PASS' : 'FAIL'}  ${name}${detail ? '  ' + detail : ''}`); };
const NY = { canonical: 'New York, NY, United States', lat: 40.71, lon: -74.01, tz: 'America/New_York' };

const E = load();
const birth = (raw, resolved) => { E.reset(); E.newSession('', ''); return E.intakeBirth(raw, resolved); };
const chart = () => { E.computeChart(); E.buildTraitGraph(); E.computeChartSignature(); return E.store.get(E.KEYS.chart); };

// 1. Date + exact time + place, no name.
let v = birth({ rawName: '', rawDate: '2004-03-09', rawTime: '06:45', birthTimeConfidence: 'exact', rawPlaceText: 'New York', placeUnknown: false }, NY);
let ch = v.ok ? chart() : null;
ok('1 name optional, full birth -> chart with ascendant', v.ok && ch.placements.some(p => p.planet === 'ascendant') && ch.confidenceMetadata.ascendant === 'high' && ch.computedSettings.houseSystem === 'Whole Sign', JSON.stringify(v.errors || ch.computedSettings.houseSystem));

// 2. Time unknown, place known: midday, ascendant kept but low confidence.
v = birth({ rawName: '', rawDate: '2004-03-09', rawTime: '', birthTimeConfidence: 'unknown', rawPlaceText: 'New York', placeUnknown: false }, NY);
ch = v.ok ? chart() : null;
ok('2 time unknown -> noon local, ascendant confidence low', v.ok && E.store.get(E.KEYS.normInput).normalizedDateTimeLocal.endsWith('T12:00:00') && ch.confidenceMetadata.ascendant === 'low');

// 3. Place unknown + time unknown: solar houses, no ascendant, no coordinates, nothing invented.
v = birth({ rawName: '', rawDate: '2004-03-09', rawTime: '', birthTimeConfidence: 'unknown', rawPlaceText: '', placeUnknown: true }, null);
ch = v.ok ? chart() : null;
const norm = E.store.get(E.KEYS.normInput) || {};
const sun = ch && ch.placements.find(p => p.planet === 'sun');
ok('3 place unknown -> ok, no lat/lon/tz invented', v.ok && norm.lat === null && norm.lon === null && norm.timezone === null && norm.placeUnknown === true, JSON.stringify(v.errors || { lat: norm.lat, tz: norm.timezone }));
ok('3 place unknown -> no ascendant placement, solar whole-sign, Sun in house 1', !!ch && !ch.placements.some(p => p.planet === 'ascendant') && /Solar/.test(ch.computedSettings.houseSystem) && sun && sun.house === 1 && ch.confidenceMetadata.ascendant === 'none',
  ch ? JSON.stringify({ hs: ch.computedSettings.houseSystem, sunHouse: sun && sun.house, asc: ch.confidenceMetadata.ascendant }) : '');
let rep = null; try { rep = E.api.phase1Report().report; } catch (e) { rep = { err: String(e) }; }
ok('3 place unknown -> Origin Report builds', rep && Array.isArray(rep.sections) && rep.sections.filter(Boolean).length >= 6, rep && rep.err ? rep.err : 'sections=' + (rep.sections || []).length);
const tg3 = E.store.get(E.KEYS.traitGraph);
ok('3 trait graph is from the chart', tg3 && tg3.source === 'chart');

// 4. Place unknown + time known.
v = birth({ rawName: 'Sam', rawDate: '1999-12-31', rawTime: '23:30', birthTimeConfidence: 'approximate', rawPlaceText: '', placeUnknown: true }, null);
ch = v.ok ? chart() : null;
ok('4 place unknown + time known -> chart, time read as UTC (stated)', v.ok && !!ch && /no birthplace/.test(E.store.get(E.KEYS.normInput).timezoneSource));

// 5. Validation.
const err = raw => { const r = birth(raw, null); return r.ok ? null : r.errors.join(' | '); };
ok('5a no date -> error', !!err({ rawDate: '', birthTimeConfidence: 'unknown', placeUnknown: true }));
ok('5b future date -> error', !!err({ rawDate: '2099-01-01', birthTimeConfidence: 'unknown', placeUnknown: true }));
ok('5c no place and not ticked -> error', !!err({ rawDate: '2004-03-09', birthTimeConfidence: 'unknown', rawPlaceText: '', placeUnknown: false }));
ok('5d no time and not ticked -> error', !!err({ rawDate: '2004-03-09', rawTime: '', birthTimeConfidence: 'approximate', placeUnknown: true }));
ok('5e unresolvable place -> place_unresolved, no chart', (() => { const r = birth({ rawDate: '2004-03-09', birthTimeConfidence: 'unknown', rawPlaceText: 'Nowhereville Q', placeUnknown: false }, null); return !r.ok && r.code === 'place_unresolved'; })());

// 6. One quick check before the test.
birth({ rawName: '', rawDate: '2004-03-09', rawTime: '06:45', birthTimeConfidence: 'exact', rawPlaceText: 'New York' }, NY); chart();
const p1 = E.composePhase1Reveal();
ok('6 Phase 1 payload has exactly one reconfirm prompt', p1.reconfirmationPrompts.length === 1 && /Does that sound like you\?$/.test(p1.reconfirmationPrompts[0]), p1.reconfirmationPrompts[0]);

// 7. CHART_IN_SCORING: true (default) lets the chart move scores; false scores exactly like no chart.
async function scores(eng, mode, answers) {
  await eng.loadPhilosophy();
  eng.reset(); eng.newSession('', '');
  if (mode === 'none') eng.buildTraitGraph();
  else { eng.intakeBirth(mode, mode.resolved); eng.computeChart(); eng.buildTraitGraph(); eng.composePhase1Reveal(); }
  for (let i = 0; i < 8; i++) eng.captureAnswer(eng.PHASE2_PROMPTS[i].id, answers[i]);
  eng.commitPhilosophy({});
  const o = eng.runScoringPipeline();
  if (!o.ok) throw new Error(o.error);
  return o.scoreCard.ranked.map(([k, s]) => k + ':' + (+s).toFixed(4)).join(',');
}
const ANS = ['I lead the room when nobody else will.', 'I build plans and run them.', 'I want control of my own time.', 'I protect my people.',
  'I take charge under pressure.', 'I keep standards high.', 'I decide fast.', 'I want to be respected for what I build.'];
const B = { rawName: '', rawDate: '1990-07-20', rawTime: '03:10', birthTimeConfidence: 'exact', rawPlaceText: 'New York', resolved: NY };
const on = await scores(E, B, ANS), none = await scores(E, 'none', ANS);
const Eoff = load({ ALTEGO_CHART_SCORE: 'off' });
const off = await scores(Eoff, B, ANS), offNone = await scores(Eoff, 'none', ANS);
ok('7a default (prior mode) with a chart differs from no chart', on !== none);
ok('7b ALTEGO_CHART_SCORE=off (legacy) scores exactly like no chart', off === offNone);
const E25 = load({ ALTEGO_CHART_SCORE: '0.25' }); const w25 = await scores(E25, B, ANS);
ok('7c 0.25 is not an accepted value (falls back to the prior default)', w25 === on);
// prior mode bookkeeping: the score card says which mode and carries the margin in hits
E.reset(); E.newSession('', ''); E.intakeBirth(B, B.resolved); E.computeChart(); E.buildTraitGraph(); E.composePhase1Reveal();
for (let i = 0; i < 8; i++) E.captureAnswer(E.PHASE2_PROMPTS[i].id, ANS[i]);
E.commitPhilosophy({}); const o7 = E.runScoringPipeline();
ok('7d prior mode: scoreMode prior, marginHits = ranked[0]-ranked[1], scoring version prior-v1-p1', o7.ok && o7.scoreCard.scoreMode === 'prior'
  && Math.abs(o7.scoreCard.marginHits - (o7.scoreCard.ranked[0][1] - o7.scoreCard.ranked[1][1])) < 1e-6 && /^prior-v1-p1-/.test(E.V.scoring), JSON.stringify({ m: o7.scoreCard && o7.scoreCard.marginHits, v: E.V.scoring }));

// 8. Starting read: present with a chart (a real archetype id), null without one.
birth({ rawName: '', rawDate: '2004-03-09', rawTime: '06:45', birthTimeConfidence: 'exact', rawPlaceText: 'New York' }, NY); chart();
const p8 = E.composePhase1Reveal();
ok('8a Phase 1 payload carries a starting read (archetype id)', !!(p8.startingRead && /^[a-z]+$/.test(p8.startingRead.key)), JSON.stringify(p8.startingRead));
E.reset(); E.newSession('', ''); E.buildTraitGraph();
ok('8b no chart -> no starting read', E.chartStartingRead() === null);

const pass = results.filter(Boolean).length;
console.log(`\n${pass}/${results.length} passed`);
process.exit(pass === results.length ? 0 : 1);
