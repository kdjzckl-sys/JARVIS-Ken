# Removes demo data shown to real users + seeds the Power Hexagon from the archetype.
# Every replacement must match exactly once (or the declared count) or nothing is written.
p = r'C:\Users\lionelke\Downloads\Alt.-Ego-\alt-ego-app.html'
s = open(p, encoding='utf-8').read()

DEMO_STATE_A = """  pathwayPhase: 2,
  hexagon: { mind: 72, body: 58, skill: 64, execution: 69, emotion: 45, purpose: 78 },
  actions: [
    { text: 'Complete "Foundations of Self-Governance" Module 4', tag: 'Course', done: false },
    { text: 'Strength session · 45 min · Push focus', tag: 'Body', done: false },
    { text: 'Block 2hr deep work · no notifications', tag: 'Habit', done: false }
  ],
  commitments: [
    { text: 'Strength session · proven 7:42am', tag: 'Done', done: true },
    { text: 'Module 4 by 9pm tonight', tag: 'Locked', done: false },
    { text: '2hr deep work block', tag: 'Locked', done: false }
  ],"""
CLEAN_STATE_A = """  // A new user starts at the start: phase 1, no invented to-dos or commitments.
  // The hexagon is seeded from the archetype in enterApp() (seedHexagonIfEmpty).
  pathwayPhase: 1,
  hexagon: { mind: 0, body: 0, skill: 0, execution: 0, emotion: 0, purpose: 0 },
  actions: [],
  commitments: [],"""
DEMO_STATE_B = DEMO_STATE_A.replace('\n  ', '\n    ').replace('  pathwayPhase', '    pathwayPhase', 1)
CLEAN_STATE_B = CLEAN_STATE_A.replace('\n  ', '\n    ').replace('  // A new', '    // A new', 1)

ONE = [
(DEMO_STATE_A, CLEAN_STATE_A),
(DEMO_STATE_B, CLEAN_STATE_B),

# ---- Home tiles
('<div class="snapshot-meta">Council Sun 7pm</div>', '<div class="snapshot-meta">Invite your people</div>'),
('<h1 class="home-greeting">Welcome back, <span class="accent" id="home-archetype-short">Sovereign.</span></h1>',
 '<h1 class="home-greeting"><span id="home-greeting-word">Welcome,</span> <span class="accent" id="home-archetype-short"></span></h1>'),
("""  // Home
  document.getElementById('home-archetype-short').textContent = u.primaryShortName + '.';""",
 """  // Seed the Power Hexagon from the archetype if it has never been set (new user,
  // or a server profile created with the all-zero default).
  seedHexagonIfEmpty();

  // Home. "Welcome back" only once they have actually been here before.
  const gw = document.getElementById('home-greeting-word');
  if (gw) gw.textContent = state.homeSeen ? 'Welcome back,' : 'Welcome,';
  if (!state.homeSeen) { state.homeSeen = true; saveState(); }
  document.getElementById('home-archetype-short').textContent = u.primaryShortName + '.';"""),

# ---- keep secondary key so the hexagon can use it
("""  state.archetype = {
    primaryKey,
    primary: 'The ' + arch.name,""",
 """  state.archetype = {
    primaryKey,
    secondaryKey,
    primary: 'The ' + arch.name,"""),

# ---- Hexagon static demo numbers in the HTML (renderHexagon overwrites them)
('<div class="hex-stat"><div class="hex-stat-label">Mind</div><div class="hex-stat-value">7.2</div></div>', '<div class="hex-stat"><div class="hex-stat-label">Mind</div><div class="hex-stat-value">–</div></div>'),
('<div class="hex-stat"><div class="hex-stat-label">Body</div><div class="hex-stat-value">5.8</div></div>', '<div class="hex-stat"><div class="hex-stat-label">Body</div><div class="hex-stat-value">–</div></div>'),
('<div class="hex-stat"><div class="hex-stat-label">Skill</div><div class="hex-stat-value">6.4</div></div>', '<div class="hex-stat"><div class="hex-stat-label">Skill</div><div class="hex-stat-value">–</div></div>'),
('<div class="hex-stat"><div class="hex-stat-label">Execution</div><div class="hex-stat-value">6.9</div></div>', '<div class="hex-stat"><div class="hex-stat-label">Execution</div><div class="hex-stat-value">–</div></div>'),
('<div class="hex-stat"><div class="hex-stat-label">Emotion</div><div class="hex-stat-value">4.5</div></div>', '<div class="hex-stat"><div class="hex-stat-label">Emotion</div><div class="hex-stat-value">–</div></div>'),
('<div class="hex-stat"><div class="hex-stat-label">Purpose</div><div class="hex-stat-value">7.8</div></div>', '<div class="hex-stat"><div class="hex-stat-label">Purpose</div><div class="hex-stat-value">–</div></div>'),
("    const lastNote = lastEntry ? `Last change: ${lastEntry.label}` : 'No recent changes.';",
 "    const lastNote = lastEntry ? `Last change: ${lastEntry.label}`\n      : (state.hexagonSeed ? 'Starting point estimated from your archetype (' + state.hexagonSeed + '). It moves as you complete real actions.' : 'No recent changes.');"),

# ---- Hexagon seeding helpers: inserted right after HEXAGON_AXES
("const HEXAGON_AXES = ['mind','body','skill','execution','emotion','purpose'];",
 """const HEXAGON_AXES = ['mind','body','skill','execution','emotion','purpose'];

// STARTING HEXAGON FROM THE ARCHETYPE (2026-10-04). A new profile used to show
// either the demo seed (72/58/64...) or, signed in, the server default of all
// zeros. Neither says anything about the person. This is a deterministic
// starting estimate: a 4.5 base, the archetype's strong axes raised (++ 6.5,
// + 5.7), its usual blind spot lowered (- 3.5), and a half-weight nudge from
// the secondary archetype. It is labeled as an estimate on the Hexagon screen
// and only ever moves from here through real actions (updateHexagonFromAction).
// Internal scale 0-100; the screen shows /10.
const ARCHETYPE_HEX_TILT = {
  sovereign: { execution: 2, purpose: 1, emotion: -1 },
  sage:      { mind: 2, skill: 1, body: -1 },
  warrior:   { body: 2, execution: 1, emotion: -1 },
  creator:   { skill: 2, purpose: 1, execution: -1 },
  magician:  { mind: 1, skill: 1, emotion: -1 },
  lover:     { emotion: 2, purpose: 1, execution: -1 },
  explorer:  { body: 1, mind: 1, execution: -1 },
  rebel:     { purpose: 1, execution: 1, emotion: -1 },
  caregiver: { emotion: 2, purpose: 1, body: -1 },
  hero:      { execution: 2, body: 1, emotion: -1 },
  innocent:  { emotion: 1, purpose: 1, skill: -1 },
  jester:    { emotion: 1, mind: 1, execution: -1 }
};
const _HEX_STEP = { 2: 20, 1: 12, '-1': -10 };
function archetypeHexagon(primaryKey, secondaryKey) {
  const out = {};
  HEXAGON_AXES.forEach(a => { out[a] = 45; });
  const p = ARCHETYPE_HEX_TILT[primaryKey] || {};
  Object.keys(p).forEach(a => { out[a] += _HEX_STEP[p[a]] || 0; });
  const s2 = (secondaryKey && secondaryKey !== primaryKey) ? (ARCHETYPE_HEX_TILT[secondaryKey] || {}) : {};
  Object.keys(s2).forEach(a => { out[a] += Math.round((_HEX_STEP[s2[a]] || 0) / 2); });
  HEXAGON_AXES.forEach(a => { out[a] = Math.max(20, Math.min(80, out[a])); });
  return out;
}
const _HEX_DEMO_SIG = '72,58,64,69,45,78';
function hexagonIsUnseeded(h) {
  if (!h || typeof h !== 'object') return true;
  const v = HEXAGON_AXES.map(a => Number(h[a] || 0));
  return v.every(x => x === 0) || v.join(',') === _HEX_DEMO_SIG;
}
function _archetypeKeyFromName(name) {
  const n = String(name || '').replace(/^The\\s+/i, '').trim().toLowerCase();
  return Object.keys(ARCHETYPES).find(k => (ARCHETYPES[k].name || '').toLowerCase() === n) || null;
}
function seedHexagonIfEmpty() {
  const u = (typeof state !== 'undefined' && state) ? state.archetype : null;
  if (!u || !u.primaryKey || !hexagonIsUnseeded(state.hexagon)) return false;
  const sec = u.secondaryKey || _archetypeKeyFromName(u.secondary);
  state.hexagon = archetypeHexagon(u.primaryKey, sec);
  state.hexagonSeed = u.primary + (sec ? ' + The ' + ARCHETYPES[sec].name : '');
  saveState();
  return true;
}"""),

# ---- Brotherhood: no invented people, posts or carriers
("var HOUSE_FEED_SEED = [", "var HOUSE_FEED_SEED_DEMO_UNUSED = ["),
("""  var items = HOUSE_FEED_SEED.slice();""",
 """  // No invented posts. The feed shows only real events (yours, until the
  // social backend exists and other members' proof can arrive).
  var items = [];"""),
("""  if (!items.length) { list.innerHTML = '<div class="hf-empty">No signal in this filter yet.</div>'; return; }""",
 """  if (!items.length) { list.innerHTML = '<div class="hf-empty">Nothing here yet. The House feed fills with real proof as members join and log it, starting with yours.</div>'; return; }"""),
("var BH_CARRY_SEED = [", "var BH_CARRY_SEED_DEMO_UNUSED = ["),
("""/* ---- the carrying axis's ONE writer""", """var BH_CARRY_SEED = [];   // no invented carriers; see BH_CARRY_SEED_DEMO_UNUSED

/* ---- the carrying axis's ONE writer"""),
("""var HOUSE_MEMBERS = (function () {
  var members = [];
  members.push({ name: 'You', archetype: 'The Sovereign', reliability: 96, tag: 'You', group: 0 });""",
 """// FRIENDS BETA (2026-10-04): there is no social backend yet, so the only real
// member of any House is the user. The invented roster (Inner Circle, Elders and
// 36 generated names) is kept below for reference but no longer returned.
var HOUSE_MEMBERS = [{ name: 'You', archetype: '', reliability: 0, tag: 'You', group: 0 }];
var HOUSE_MEMBERS_DEMO_UNUSED = (function () {
  var members = [];
  members.push({ name: 'You', archetype: 'The Sovereign', reliability: 96, tag: 'You', group: 0 });"""),
("""      return { name: m.name, archetype: m.archetype, tag: m.tag,""",
 """      return { name: m.name, archetype: m.group === 0 ? ((state.archetype && state.archetype.primary) || '') : m.archetype, tag: m.tag,"""),
("""    sEl.innerHTML = 'Season ' + _bhRoman(season.index) + ' &middot; closes in <b>' + season.label + '</b>'
      + '<span class="bh-season-decay">Standing resets at close. Carries do not.</span>';
  }

  var whyEl""",
 """    // No season clock while the House is just you: a countdown to a reset of a
    // one-person ranking is theatre.
    sEl.innerHTML = rows.length > 1
      ? 'Season ' + _bhRoman(season.index) + ' &middot; closes in <b>' + season.label + '</b>'
        + '<span class="bh-season-decay">Standing resets at close. Carries do not.</span>'
      : '';
  }

  var whyEl"""),
("""    whyEl.textContent = _bhScope === 'circle'
      ? 'Your Circle — ' + rows.length + ' men.'
      : 'House of the Iron Throne — ' + rows.length + ' men. Everyone opens when the population does.';""",
 """    var houseName = (state.archetype && state.archetype.house) || 'Your House';
    whyEl.textContent = rows.length <= 1
      ? houseName + ' is forming. The roll opens as the first wave joins and logs real proof.'
      : (_bhScope === 'circle' ? 'Your Circle: ' + rows.length + ' members.' : houseName + ': ' + rows.length + ' members.');"""),
("""    if (!above) {
      gapLine = '<b>First</b> in this group.""",
 """    if (rows.length <= 1) {
      gapLine = 'Your standing so far: <b>' + (t.kept || 0) + '</b> kept, <b>' + (t.missed || 0) + '</b> missed. It counts from real commitments, and the roll fills in as others join.';
    } else if (!above) {
      gapLine = '<b>First</b> in this group."""),
("""  if (countEl) countEl.textContent = q ? (rows.length + ' of ' + HOUSE_MEMBERS.length + ' brothers') : (HOUSE_MEMBERS.length + ' active brothers');
  if (!rows.length) { list.innerHTML = '<div class="hf-empty">No brother matches that.</div>'; return; }""",
 """  if (countEl) countEl.textContent = HOUSE_MEMBERS.length <= 1 ? 'Forming · you are the first member'
    : (q ? (rows.length + ' of ' + HOUSE_MEMBERS.length + ' members') : (HOUSE_MEMBERS.length + ' members'));
  if (!rows.length) { list.innerHTML = '<div class="hf-empty">No member matches that.</div>'; return; }"""),
]

miss = []
for a, b in ONE:
    n = s.count(a)
    if n != 1:
        miss.append((n, a[:90]))
        continue
    s = s.replace(a, b)
if miss:
    print('MISSING/AMBIGUOUS:')
    for m in miss: print('  ', m)
    raise SystemExit(1)
open(p, 'w', encoding='utf-8', newline='').write(s)
print('ok', len(ONE))
