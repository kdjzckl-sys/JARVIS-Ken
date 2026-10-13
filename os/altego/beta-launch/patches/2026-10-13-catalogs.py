# Wires the Google-Sheets catalogs into the app:
#   hobbies -> datalist + real practice target / first milestone / hexagon axis per hobby
#   gym     -> every training day gets real exercises from the library (keyless plans included)
# Every replacement must match exactly once, or nothing is written.
p = r'C:\Users\lionelke\Downloads\Alt.-Ego-\alt-ego-app.html'
s = open(p, encoding='utf-8').read()
EM = chr(0x2014)  # the plan's day labels use an em dash ("Upper - push"); kept byte-identical

ONE = [
# ---------------- gym form: level + equipment ----------------
("""          <label class="intake-field">
            <span>Sport (optional)</span>
            <input type="text" id="gym-sport" placeholder="e.g. basketball, lacrosse">""",
 """          <label class="intake-field">
            <span>Level</span>
            <select id="gym-level">
              <option value="beginner">Beginner (under 1 year)</option>
              <option value="intermediate" selected>Intermediate (1-3 years)</option>
              <option value="advanced">Advanced (3+ years)</option>
            </select>
          </label>
          <label class="intake-field">
            <span>Equipment</span>
            <select id="gym-equipment">
              <option value="gym" selected>Full gym</option>
              <option value="home">Home: dumbbells, bands, a bench</option>
              <option value="bodyweight">Bodyweight only</option>
            </select>
          </label>
          <label class="intake-field">
            <span>Sport (optional)</span>
            <input type="text" id="gym-sport" placeholder="e.g. basketball, lacrosse">"""),
("""        <div class="training-week-row" id="hs-gym-week"></div>
        <div class="training-recovery-row" id="hs-gym-recovery"></div>""",
 """        <div class="training-week-row" id="hs-gym-week"></div>
        <div class="gym-sessions" id="hs-gym-sessions"></div>
        <div class="training-recovery-row" id="hs-gym-recovery"></div>"""),

# ---------------- catalog loader + hobby catalog from the Sheet ----------------
("""// All-hobbies catalog (3e). Embedded default; overridden by window._hobbyCatalog
// when the Sheet-imported list (server/data/hobbies-catalog.json) is loaded.
const HOBBY_CATALOG_DEFAULT = [""",
 """// ---- Higher-Self catalogs (2026-10-13) --------------------------------
// Source of truth: one Google Sheet per tab (Hobbies, Gym, Courses), pulled by
// server/scripts/import-catalogs.mjs into /assets/data/catalogs/*.json (hobbies,
// gym) and server/data/external-courses.json (courses, served by /api/courses).
// Same-origin fetch, cached under a NON-altego.* key so it never rides the
// profile sync. FAIL-OPEN: no catalog means the embedded defaults below.
window.AE_CATALOGS = window.AE_CATALOGS || {};
function aeLoadCatalog(name) {
  var KEY = 'aecache.catalog.' + name + '.v1';
  if (!AE_CATALOGS[name]) { try { var c = localStorage.getItem(KEY); if (c) AE_CATALOGS[name] = JSON.parse(c); } catch (e) {} }
  return fetch('/assets/data/catalogs/' + name + '.json', { cache: 'no-cache' })
    .then(function (r) { return r.ok ? r.json() : Promise.reject(new Error('HTTP ' + r.status)); })
    .then(function (j) {
      if (j && Array.isArray(j.items) && j.items.length) {
        AE_CATALOGS[name] = j;
        try { localStorage.setItem(KEY, JSON.stringify(j)); } catch (e) {}
      }
      return AE_CATALOGS[name] || null;
    })
    .catch(function () { return AE_CATALOGS[name] || null; });
}
function aeCatalogItems(name) { var c = AE_CATALOGS[name]; return (c && Array.isArray(c.items)) ? c.items : []; }
function aeHobbyMeta(name) {
  var k = String(name || '').trim().toLowerCase();
  if (!k) return null;
  return aeCatalogItems('hobbies').find(function (h) { return String(h.name).toLowerCase() === k; }) || null;
}
const _HOBBY_AXIS_TAG = { mind: 'Mind', body: 'Body', skill: 'Skill', execution: 'Exec', emotion: 'Emotion', purpose: 'Purpose' };
aeLoadCatalog('hobbies').then(function () { if (typeof renderHobbyCatalog === 'function') renderHobbyCatalog(); });
aeLoadCatalog('gym').then(function () {
  try { if (typeof renderHigherGym === 'function' && ENGINE.getHigher('trainingBlock')) renderHigherGym(); } catch (e) {}
});

// Embedded fallback for the hobbies datalist when the catalog cannot load.
const HOBBY_CATALOG_DEFAULT = ["""),
("""  const cat = (Array.isArray(window._hobbyCatalog) && window._hobbyCatalog.length)
    ? window._hobbyCatalog : HOBBY_CATALOG_DEFAULT;
  dl.innerHTML = cat.map(h => '<option value="' + escapeHtml(String(h)) + '"></option>').join('');""",
 """  const items = aeCatalogItems('hobbies');
  if (items.length) {
    dl.innerHTML = items.map(h => '<option value="' + escapeHtml(String(h.name)) + '" label="' + escapeHtml(String(h.category || '')) + '"></option>').join('');
    return;
  }
  const cat = (Array.isArray(window._hobbyCatalog) && window._hobbyCatalog.length)
    ? window._hobbyCatalog : HOBBY_CATALOG_DEFAULT;
  dl.innerHTML = cat.map(h => '<option value="' + escapeHtml(String(h)) + '"></option>').join('');"""),
("""  const hobbies = ENGINE.getHigher('hobbies') || [];
  hobbies.push({
    id: 'h_' + Date.now().toString(36),
    name, practiceTarget: '15 min/day', streakDays: 0, milestone: 'Define a milestone'
  });""",
 """  const hobbies = ENGINE.getHigher('hobbies') || [];
  // From the Hobbies sheet: a real practice target, a concrete first milestone,
  // and the Power Hexagon axis a check-in moves. Unknown hobbies keep the old defaults.
  const meta = aeHobbyMeta(name);
  hobbies.push({
    id: 'h_' + Date.now().toString(36),
    name: meta ? meta.name : name,
    practiceTarget: meta ? meta.practiceTarget : '15 min/day', streakDays: 0,
    milestone: meta ? meta.milestone : 'Define a milestone',
    axis: meta ? meta.axis : null, category: meta ? meta.category : null
  });"""),
("""  h.lastCheckIn = today;
  ENGINE.putHigher('hobbies', hobbies);
  renderHigherHobbies();
  showToast(h.name + ' · ' + h.streakDays + ' day streak');""",
 """  h.lastCheckIn = today;
  ENGINE.putHigher('hobbies', hobbies);
  renderHigherHobbies();
  showToast(h.name + ' · ' + h.streakDays + ' day streak');
  // Practice counts: move the hobby's hexagon axis (looked up for tracks added before the catalog).
  const axis = h.axis || ((aeHobbyMeta(h.name) || {}).axis);
  if (axis && _HOBBY_AXIS_TAG[axis] && typeof updateHexagonFromAction === 'function') {
    updateHexagonFromAction(_HOBBY_AXIS_TAG[axis], 'hobby: ' + h.name);
  }"""),
("""        <div class="hobby-meta">${escapeHtml(h.practiceTarget)} · milestone: ${escapeHtml(h.milestone)}</div>""",
 """        <div class="hobby-meta">${escapeHtml(h.practiceTarget)} · milestone: ${escapeHtml(h.milestone)}${h.axis ? ' · builds ' + escapeHtml(capitalize(h.axis)) : ''}</div>"""),

# ---------------- gym: exercises from the library ----------------
("""function generateTrainingPlan() {
  const val = id => { const el = document.getElementById(id); return el ? el.value : ''; };
  const data = { goal: val('gym-goal') || 'general fitness', daysPerWeek: val('gym-days') || '4', sport: val('gym-sport'), notes: val('gym-notes') };""",
 """// ---- Exercise library (Gym sheet) -> every training day gets real exercises ----
// The day's label decides the session type; a slot template fills it from the
// library, filtered by level and equipment and tilted by goal. Deterministic
// (seeded by the inputs + day), so the same inputs give the same plan.
const _GYM_SLOTS = {
  push:     [['upper_push', 'main'], ['upper_push'], ['upper_push'], ['upper_pull'], ['accessory']],
  pull:     [['upper_pull', 'main'], ['upper_pull'], ['upper_pull'], ['upper_push'], ['accessory']],
  upper:    [['upper_push', 'main'], ['upper_pull', 'main'], ['upper_push'], ['upper_pull'], ['accessory']],
  squat:    [['lower_squat', 'main'], ['lower_squat'], ['lower_hinge'], ['core']],
  hinge:    [['lower_hinge', 'main'], ['lower_hinge'], ['lower_squat'], ['core']],
  lower:    [['lower_squat', 'main'], ['lower_hinge', 'main'], ['lower_squat'], ['core']],
  full:     [['lower_squat', 'main'], ['upper_push'], ['upper_pull'], ['lower_hinge'], ['core']],
  fullcond: [['full_body', 'main'], ['full_body'], ['conditioning'], ['core']],
  cardio:   [['conditioning'], ['mobility'], ['mobility']],
  mobility: [['accessory'], ['accessory'], ['core'], ['mobility'], ['mobility'], ['mobility']]
};
function _gymDayType(target) {
  const t = String(target || '').toLowerCase();
  if (!t || /^rest/.test(t)) return null;
  if (/accessor|mobil|stretch|recovery/.test(t)) return 'mobility';
  if (/push/.test(t)) return 'push';
  if (/pull/.test(t)) return 'pull';
  if (/squat/.test(t)) return 'squat';
  if (/hinge|deadlift/.test(t)) return 'hinge';
  if (/condition/.test(t)) return 'fullcond';
  if (/full/.test(t)) return 'full';
  if (/upper/.test(t)) return 'upper';
  if (/lower|leg/.test(t)) return 'lower';
  if (/cardio|walk|interval|run|zone|swim|bike|row/.test(t)) return 'cardio';
  return 'full';
}
function _gymRng(seedStr) {
  let h = 2166136261;
  for (let i = 0; i < seedStr.length; i++) { h ^= seedStr.charCodeAt(i); h = Math.imul(h, 16777619); }
  let a = h >>> 0;
  return function () { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
}
const _GYM_HOME_EQ = /dumbbell|bodyweight|band|kettlebell|bench|wall|none|foam roller|jump rope|pull-up bar|stability ball|lacrosse ball|pvc|any|doorway|sliders|medicine ball|floor/i;
const _GYM_BW_EQ = /bodyweight|none|wall|pull-up bar|doorway|any|floor/i;
function attachGymExercises(block, inputs) {
  const lib = aeCatalogItems('gym');
  if (!lib.length || !block || !Array.isArray(block.week)) return false;
  const inp = inputs || block.inputs || {};
  const level = inp.level || 'intermediate';
  const equip = inp.equipment || 'gym';
  const goal = String(inp.goal || block.goal || '').toLowerCase();
  const sport = String(inp.sport || '').trim();
  const lv = { beginner: ['beginner'], intermediate: ['beginner', 'intermediate'], advanced: ['beginner', 'intermediate', 'advanced'] };
  const lvMain = { beginner: ['beginner', 'intermediate'], intermediate: ['beginner', 'intermediate'], advanced: ['beginner', 'intermediate', 'advanced'] };
  const eqOk = x => equip === 'gym' ? true : (equip === 'home' ? _GYM_HOME_EQ.test(x.equipment) : _GYM_BW_EQ.test(x.equipment));
  const usedWeek = {};
  let changed = false;
  block.week.forEach((d, di) => {
    if (d.rest || (Array.isArray(d.exercises) && d.exercises.length)) return;
    const type = _gymDayType(d.target);
    if (!type) return;
    let slots = (_GYM_SLOTS[type] || _GYM_SLOTS.full).slice();
    const lowerish = ['squat', 'hinge', 'lower', 'full', 'fullcond'].indexOf(type) >= 0;
    if ((sport || /sport/.test(goal) || /power/i.test(d.target)) && lowerish) slots.unshift(['speed_power', 'main']);
    if (/leaner|fat|recomp/.test(goal) && ['cardio', 'mobility', 'fullcond'].indexOf(type) < 0) slots.push(['conditioning']);
    if (/endurance|marathon/.test(goal) && type === 'fullcond') slots = [['conditioning'], ['conditioning'], ['full_body'], ['core']];
    if (/interval/i.test(d.target) && type !== 'cardio') slots.push(['conditioning']);
    if (/flexib|mobility/.test(goal) && type !== 'mobility') slots.push(['mobility'], ['mobility']);
    if (/longevity|health/.test(goal) && type !== 'mobility' && type !== 'cardio') slots.push(['mobility']);
    const rng = _gymRng([goal, level, equip, sport, block.blockType || '', d.day, di].join('|'));
    const usedDay = {};
    const ex = [];
    slots.forEach(([focus, role]) => {
      const levels = role === 'main' ? lvMain[level] : lv[level];
      let pool = lib.filter(x => x.focus === focus && levels.indexOf(x.level) >= 0 && eqOk(x) && !usedDay[x.name]);
      if (role === 'main') { const hi = pool.filter(x => x.cns === 'high'); if (hi.length) pool = hi; }
      else { const lo = pool.filter(x => x.cns === 'low'); if (lo.length) pool = lo; }
      const fresh = pool.filter(x => !usedWeek[x.name]);
      const from = fresh.length ? fresh : pool;
      if (!from.length) return;
      const pick = from[Math.floor(rng() * from.length)];
      usedDay[pick.name] = usedWeek[pick.name] = true;
      ex.push({ name: pick.name, rx: pick.rx, cue: pick.cue, cns: pick.cns, focus: pick.focus });
    });
    if (ex.length) { d.exercises = ex; changed = true; }
  });
  if (changed) block.inputs = { goal: inp.goal || block.goal, level, equipment: equip, sport };
  return changed;
}

function generateTrainingPlan() {
  const val = id => { const el = document.getElementById(id); return el ? el.value : ''; };
  const data = { goal: val('gym-goal') || 'general fitness', daysPerWeek: val('gym-days') || '4', sport: val('gym-sport'), notes: val('gym-notes'),
                 level: val('gym-level') || 'intermediate', equipment: val('gym-equipment') || 'gym' };"""),
("""  const apply = (plan, note) => {
    ENGINE.putHigher('trainingBlock', plan);""",
 """  const apply = (plan, note) => {
    attachGymExercises(plan, data);
    ENGINE.putHigher('trainingBlock', plan);"""),
("""  if (changed) ENGINE.putHigher('trainingBlock', block);
  const todayDay = (block.week || []).find(d => d.day === todayLabel);""",
 """  // Blocks created before the exercise library (or by a template) get exercises once.
  if (attachGymExercises(block, block.inputs)) changed = true;
  if (changed) ENGINE.putHigher('trainingBlock', block);
  const todayDay = (block.week || []).find(d => d.day === todayLabel);
  const sess = document.getElementById('hs-gym-sessions');
  if (sess) {
    const days = (block.week || []).filter(d => !d.rest && Array.isArray(d.exercises) && d.exercises.length);
    sess.innerHTML = days.length ? days.map(d => {
      const isToday = d.day === todayLabel;
      return '<details class="gym-session' + (isToday ? ' today' : '') + '"' + (isToday ? ' open' : '') + '>'
        + '<summary><span class="gym-session-day">' + escapeHtml(d.day) + (isToday ? ' · today' : '') + '</span>'
        + '<span class="gym-session-target">' + escapeHtml(d.target) + '</span></summary>'
        + '<ol class="gym-ex-list">' + d.exercises.map(x =>
            '<li><div class="gym-ex-top"><span class="gym-ex-name">' + escapeHtml(x.name) + '</span>'
            + '<span class="gym-ex-rx">' + escapeHtml(x.rx || '') + '</span></div>'
            + (x.cue ? '<div class="gym-ex-cue">' + escapeHtml(x.cue) + '</div>' : '') + '</li>').join('')
        + '</ol></details>';
    }).join('') : '';
  }"""),
# styles for the session list (desktop + phone)
("""<style id="phone-readability">""",
 """<style id="gym-sessions-css">
  .gym-sessions { margin-top: 16px; display: flex; flex-direction: column; gap: 8px; }
  .gym-session { border: 1px solid rgba(var(--w-accent-rgb), 0.22); border-radius: 8px; background: rgba(14, 15, 42, 0.42); }
  .gym-session.today { border-color: rgba(var(--w-accent-rgb), 0.6); }
  .gym-session summary { cursor: pointer; list-style: none; padding: 12px 14px; display: flex; gap: 12px; align-items: baseline; flex-wrap: wrap; min-height: 44px; box-sizing: border-box; }
  .gym-session summary::-webkit-details-marker { display: none; }
  .gym-session-day { font-family: var(--sans); font-size: 12px; letter-spacing: 0.18em; text-transform: uppercase; color: var(--w-accent); }
  .gym-session-target { font-family: var(--sans); font-size: 14px; color: var(--pearl); }
  .gym-ex-list { margin: 0; padding: 0 14px 12px 34px; display: flex; flex-direction: column; gap: 10px; }
  .gym-ex-top { display: flex; justify-content: space-between; gap: 12px; }
  .gym-ex-name { font-family: var(--sans); font-size: 14px; color: var(--pearl); }
  .gym-ex-rx { font-family: var(--sans); font-size: 13px; color: var(--w-accent); white-space: nowrap; }
  .gym-ex-cue { font-family: var(--sans); font-size: 13px; color: #b3b4cc; line-height: 1.45; margin-top: 2px; }
</style>
<style id="phone-readability">"""),
]

# The client fallback plan's day labels; keep them byte-identical (they contain an em dash).
assert ('Upper ' + EM + ' push') in s

miss = []
for a, b in ONE:
    n = s.count(a)
    if n != 1:
        miss.append((n, a[:90])); continue
    s = s.replace(a, b)
if miss:
    print('MISSING/AMBIGUOUS:'); [print('  ', m) for m in miss]; raise SystemExit(1)
open(p, 'w', encoding='utf-8', newline='').write(s)
print('ok', len(ONE))
