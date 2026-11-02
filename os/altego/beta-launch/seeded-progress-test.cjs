// Behavioural test for fix/seeded-progress-2026-11-02. Loads the REAL function
// source out of alt-ego-app.html (new vs old) and runs it in a vm with stubs.
// usage: node os/altego/beta-launch/seeded-progress-test.cjs <new alt-ego-app.html> <old alt-ego-app.html>
'use strict';
const fs = require('fs');
const vm = require('vm');
const NEW = fs.readFileSync(process.argv[2], 'utf8');
const OLD = fs.readFileSync(process.argv[3], 'utf8');

// Pull one top-level declaration out by brace matching (skips quoted text).
// The app's declarations close with a brace at the header's own indent, so cut
// there (a brace counter trips on template-literal ${...}).
function extract(src, header) {
  const NL = String.fromCharCode(10);
  const i = src.indexOf(header);
  if (i < 0) throw new Error('missing ' + header);
  const lineStart = src.lastIndexOf(NL, i) + 1;
  const indent = src.slice(lineStart, i);
  const lineEnd = src.indexOf(NL, i);
  const first = src.slice(i, lineEnd).replace(/\r$/, '');
  if (/;\s*$/.test(first)) return first;
  const re = new RegExp(NL + indent.replace(/ /g, ' ') + '[}\\]];?', 'g');
  re.lastIndex = lineEnd;
  const m = re.exec(src);
  if (!m) throw new Error('no close for ' + header);
  const out = src.slice(i, m.index + m[0].length);
  if (out.split(NL).length > 400) throw new Error('overrun on ' + header);
  return out;
}

let pass = 0, fail = 0;
function check(name, got, want) {
  const ok = JSON.stringify(got) === JSON.stringify(want);
  if (ok) pass++; else fail++;
  console.log((ok ? 'PASS ' : 'FAIL ') + name + (ok ? '' : '  got=' + JSON.stringify(got) + ' want=' + JSON.stringify(want)));
}

// ---- 1. the seed itself ----
function seed(src, arch) {
  const store = {};
  const ctx = { store: { get: k => store[k], put: (k, v) => { store[k] = v; } },
    HS_KEYS: { courses: 'c', trainingBlock: 't', hobbies: 'h', trajectory: 'j', archive: 'a' },
    window: {} };
  vm.createContext(ctx);
  vm.runInContext(extract(src, 'function seedHigherDomain(') + '; this.seedHigherDomain = seedHigherDomain;', ctx);
  ctx.seedHigherDomain(arch);
  return store.c;
}
const doneCount = cs => cs.reduce((n, c) => n + c.modules.filter(m => m.status === 'done').length, 0);
const oldSeed = seed(OLD, 'warrior');
const newSeed = seed(NEW, 'warrior');
check('old seed hands a new profile 6 done modules (the bug)', doneCount(oldSeed), 6);
check('new seed starts with 0 done modules', doneCount(newSeed), 0);
check('new seed: module 1 current, the rest locked', newSeed[0].modules.map(m => m.status), ['current', 'locked', 'locked', 'locked', 'locked']);
check('new seed keeps ids and titles', [newSeed.map(c => c.id), newSeed[0].title], [['c_0', 'c_1', 'c_2'], 'Sustainable Discipline']);

// ---- 2. counting, completing, and the ETA card ----
function world(src, courses, opts) {
  opts = opts || {};
  const higher = { courses: JSON.parse(JSON.stringify(courses)) };
  const list = { innerHTML: '' };
  const stub = new Proxy(function () {}, {
    get: (t, p) => p === Symbol.toPrimitive ? (() => 0) : (p === 'length' ? 0 : stub),
    apply: () => stub
  });
  const ctx = {
    localStorage: { getItem: () => null },
    ENGINE: { getHigher: k => higher[k], putHigher: (k, v) => { higher[k] = v; }, getHexagonHistory: () => [] },
    state: { pathwayPhase: opts.phase || 1, hexagon: {}, chronicle: [] },
    window: {},
    document: {
      getElementById: id => (id === 'hs-trajectory-list' ? list : null),
      createElement: () => { let t = ''; return {
        set textContent(v) { t = String(v); },
        get innerHTML() { return t.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); } }; }
    },
    EventBus: { emit() {} }, EVENTS: { MODULE_COMPLETED: 'module_completed' },
    renderHigherCourses() {}, updateHexagonFromAction() {}, showToast() {}, saveState() {},
    currentActionStreakDays: () => opts.streak || 0,
    hexagonFloorValue: () => (opts.floor == null ? 2 : opts.floor),
    console
  };
  vm.createContext(ctx);
  const parts = [
    'const PATHWAY_PHASE_NAMES', 'const PATHWAY_PHASE_TOTAL', 'const PHASE_REQUIREMENTS',
    'function phaseUnlockStatus(', 'function totalModuleCompletions(', 'function _moduleVelocityPerDay(',
    'function _formatEtaDays(', 'function escapeHtml(', 'function completeCurrentModule(', 'function renderHigherTrajectory('
  ];
  let code = '';
  for (const p of parts) {
    if (p === 'const PATHWAY_PHASE_TOTAL') { const i = src.indexOf(p); code += src.slice(i, src.indexOf(';', i) + 1) + String.fromCharCode(10); continue; }
    let body = extract(src, p);
    if (p === 'function renderHigherTrajectory(') {
      // Only card 1 (Next-phase ETA) is under test: keep its code verbatim and
      // the real render tail; drop cards 2-4, which read unrelated globals.
      const c2 = body.indexOf('// ---- Card 2'), r = body.indexOf('// ---- Render ----');
      if (c2 < 0 || r < 0) throw new Error('card markers moved');
      body = body.slice(0, c2) + body.slice(r);
    }
    code += body + String.fromCharCode(10);
  }
  if (src.indexOf('function _isLegacySeedDone(') >= 0) code += extract(src, 'function _isLegacySeedDone(') + String.fromCharCode(10);
  code += 'this.__api = { totalModuleCompletions, completeCurrentModule, renderHigherTrajectory };';
  vm.runInContext(code, ctx);
  // Cards 2-4 read globals this test doesn't care about: stub them on demand.
  function trajectory() {
    for (let tries = 0; tries < 40; tries++) {
      try { ctx.__api.renderHigherTrajectory(); break; }
      catch (e) {
        const m = /^(\w+) is not defined/.exec(e.message);
        if (!m) throw e;
        ctx[m[1]] = stub;
      }
    }
    const h = /font-size: 22px[^>]*>([^<]*)</.exec(list.innerHTML);
    const b = /font-size: 13px[^>]*>([^<]*)</.exec(list.innerHTML);
    return [h && h[1], b && b[1]];
  }
  return { api: ctx.__api, higher, trajectory };
}

const decode = s => String(s).replace(/&#039;/g, "'").replace(/&amp;/g, '&');

// legacy profile (seeded by the OLD code), nothing done by the user
let w = world(OLD, oldSeed);
check('OLD code, legacy seed: 6 modules completed', w.api.totalModuleCompletions(), 6);
check('OLD code, legacy seed: ETA card claims All gates met', decode(w.trajectory()[0]), 'All gates met');
w = world(NEW, oldSeed);
check('NEW code, legacy seed: 0 modules completed', w.api.totalModuleCompletions(), 0);
check('NEW code, legacy seed: ETA card asks for momentum', decode(w.trajectory()[0]), 'Pick up momentum');

// legacy profile where the user really finished m_0_3 with the OLD completer (no stamp)
w = world(OLD, oldSeed);
w.api.completeCurrentModule('c_0');
const legacyDone = w.higher.courses;
check('old completer leaves no completed_at (why velocity missed it)', legacyDone[0].modules[2].completed_at, undefined);
w = world(NEW, legacyDone);
check('NEW count keeps a real unstamped legacy completion (m_0_3)', w.api.totalModuleCompletions(), 1);

// new profile: complete twice with the NEW completer
w = world(NEW, newSeed);
w.api.completeCurrentModule('c_0');
w.api.completeCurrentModule('c_0');
check('new completer stamps completed_at', w.higher.courses[0].modules.slice(0, 2).every(m => typeof m.completed_at === 'string'), true);
check('statuses advance done, done, current', w.higher.courses[0].modules.map(m => m.status).slice(0, 3), ['done', 'done', 'current']);
check('NEW count = 2 real completions', w.api.totalModuleCompletions(), 2);

// three real completions, streak and Hexagon gates NOT met
w.api.completeCurrentModule('c_1');
check('NEW count = 3', w.api.totalModuleCompletions(), 3);
let t = w.trajectory();
check('modules met but other gates open: headline', decode(t[0]), 'Modules done');
check('names the open gates with current values', decode(t[1]).indexOf('still needs 7 day action streak (now 0) and 4.0 on weakest Hexagon axis (now 2.0)') >= 0, true);

// all three gates met
const w2 = world(NEW, w.higher.courses, { streak: 8, floor: 4.5 });
check('all gates met: headline', decode(w2.trajectory()[0]), 'All gates met');

console.log(pass + ' passed, ' + fail + ' failed');
process.exit(fail ? 1 : 0);
