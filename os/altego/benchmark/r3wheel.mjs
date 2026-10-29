// Secondary/shadow wheel (Kenneth decision 2, SECONDARY-SHADOW-SPEC.md), offline over the vm captures.
//
//   node os/altego/benchmark/r3wheel.mjs parity          wheel mode-off run == integ 179b1b1, every user, every variant
//   node os/altego/benchmark/r3wheel.mjs replay          the 9-config grid (+ rescaled mu grid, alt wheel) -> wheel-replay-report.json
//   node os/altego/benchmark/r3wheel.mjs spot <tag>      replay vs a direct engine run (combos-wheel-<tag>-bankN.json)
//
// Inputs: runs-r3/combos-wheel-off-bankN.json (TIP=wheel r3combos.mjs, no override = the app's default 'off'),
// which carries each run's replay inputs (cap: final scores, chart prior, shadow-item profile, marker hits),
// plus the stored combos-{live,integ}-bankN.json. Valid because neither the primary nor early stop reads the
// tilt: early stop's margin is ranked[0] - ranked[1] (scoreMargin / the harness probe), computed before the
// secondary rule, and the tilt only reorders what comes after ranked[0]. `spot` proves it on one config.
// The rules below mirror alt-ego-app.html (rerankArchetypes, wheelTarget, selectShadow[OnWheel]) line for
// line; `replay` first re-derives the off-path from the captures and must match the engine with 0 mismatches.
import fs from 'node:fs';
import vm from 'node:vm';
import { loadEngine } from './r3vm.mjs';

const DIR = 'C:/Users/lionelke/Downloads/JARVIS/os/altego/benchmark/runs-r3/';
const WROOT = 'C:/Users/lionelke/Downloads/altego-wt/rebuild-wheel';
const cmd = process.argv[2] || 'replay';

// ------------------------------------------------------------------ engine constants (read, not retyped)
const { ctx } = loadEngine(WROOT);
const K = JSON.parse(vm.runInContext('JSON.stringify({ A: Object.keys(ARCHETYPES), SH: Object.keys(SHADOWS), pair: Object.fromEntries(Object.keys(ARCHETYPES).map(a => [a, ARCHETYPES[a].shadow_pair])) })', ctx));
const OWNER = Object.fromEntries(Object.entries(K.pair).map(([a, s]) => [s, a]));
const html = fs.readFileSync(WROOT + '/alt-ego-app.html', 'utf8');
const PM = JSON.parse(html.slice(html.indexOf('/*__PRIOR_CONSTANTS__*/') + 23, html.indexOf('/*__END_PRIOR_CONSTANTS__*/')));
const P_STRENGTH = +/const CHART_PRIOR_STRENGTH = ([\d.]+);/.exec(html)[1];
const SHJ = JSON.parse(fs.readFileSync(WROOT + '/assets/data/shadow/items.json', 'utf8')).scoring || {};
const SHC = { minItems: SHJ.min_items || 5, margin: SHJ.margin_items != null ? SHJ.margin_items : 0.25, markerWeight: SHJ.marker_weight != null ? SHJ.marker_weight : 0.25, markerCap: SHJ.marker_cap || 2 };
const WHEEL = { innocent: 0, sage: 30, explorer: 60, hero: 90, rebel: 120, magician: 150, warrior: 180, jester: 210, lover: 240, caregiver: 270, sovereign: 300, creator: 330 };
{ const m = /wheel: \{ innocent: 0[^}]*\}/.exec(html); if (!m) throw new Error('wheel not found in app');
  const app = Object.fromEntries([...m[0].matchAll(/(\w+): (\d+)/g)].map(x => [x[1], +x[2]]));
  if (JSON.stringify(app) !== JSON.stringify(WHEEL)) throw new Error('app wheel != r3wheel WHEEL: ' + JSON.stringify(app)); }
// Alternative wheel (sensitivity): Sage<->Explorer within Independence, Magician<->Rebel within Mastery.
const WHEEL_ALT = { ...WHEEL, sage: 60, explorer: 30, magician: 120, rebel: 150 };

// ------------------------------------------------------------------ the rules (mirror of the app)
function chartStart(ap) {   // = chartStart(tg), prior mode
  if (!ap) return null;
  const z = K.A.map(k => ((ap[k] || 0) - PM.MU[k]) / PM.SD[k]);
  const lo = Math.min(...z), hi = Math.max(...z), out = {};
  K.A.forEach((k, i) => { out[k] = hi > lo ? (z[i] - lo) / (hi - lo) : 0; });
  return out;
}
function pickSecondary(fs, cfg, primary) {
  const ranked = Object.entries(fs).sort((a, b) => b[1] - a[1]);
  primary = primary || ranked[0][0];
  if (cfg.mode !== 'on') return ranked.find(([k]) => k !== primary)[0];   // off: ranked[1] (the dead rule never fires)
  const rad = k => cfg.wheel[k] * Math.PI / 180, tp = rad(primary);
  let best = -Infinity, sec = null;
  for (const [k, v0] of ranked) { if (k === primary) continue; const d = Math.sin(rad(k) - tp), v = v0 + cfg.lambda * d * d; if (v > best) { best = v; sec = k; } }
  return sec;
}
function wheelTarget(cfg, p, s, scoreP, scoreS) {
  const rad = k => cfg.wheel[k] * Math.PI / 180;
  let wp = Math.max(scoreP, 0) + 1e-6, ws = Math.max(scoreS, 0) + 1e-6;
  if (scoreP <= 0 && scoreS <= 0) { wp = 2; ws = 1; }
  const tp = rad(p), ts = rad(s);
  const x = wp * Math.cos(tp) + ws * Math.cos(ts), y = wp * Math.sin(tp) + ws * Math.sin(ts);
  const R = Math.hypot(x, y) / (wp + ws);
  return { target: (R < 0.05 ? tp : Math.atan2(y, x)) + Math.PI, R };
}
function pickShadow(cap, cfg, primary, target) {
  const sp = cap.sp, su = cap.su || {};
  if (sp && sp.n >= SHC.minItems && sp.m >= SHC.margin) return { sh: sp.top, src: 'items' };
  const ids = K.SH, blend = {};
  let anyMarker = false;
  ids.forEach(s => { const hits = Math.min(su[s] || 0, SHC.markerCap); if (hits) anyMarker = true; blend[s] = (sp ? sp.sc[s] || 0 : 0) + SHC.markerWeight * hits; });
  const evid = anyMarker || (sp && sp.n >= SHC.minItems);
  if (cfg.mode !== 'on') {
    const pair = K.pair[primary];
    const ranked = ids.slice().sort((a, b) => blend[b] - blend[a]);
    const top = ranked[0], gap = blend[top] - blend[ranked[1]];
    if (blend[top] > 0 && gap > 1e-9 && !(blend[top] - blend[pair] < SHC.margin) && evid) return { sh: top, src: sp && anyMarker ? 'blend' : (sp ? 'items-weak' : 'language'), blend };
    return { sh: pair, src: 'default', blend };
  }
  const near = {}, tilted = {};
  ids.forEach(s => { near[s] = (1 + Math.cos(cfg.wheel[OWNER[s]] * Math.PI / 180 - target)) / 2; tilted[s] = blend[s] + cfg.mu * near[s]; });
  const nr = s => Math.round(near[s] * 1e9);
  const fallback = ids.slice().sort((a, b) => (nr(b) - nr(a)) || (blend[b] - blend[a]))[0];
  const ranked = ids.slice().sort((a, b) => tilted[b] - tilted[a]);
  const top = ranked[0], gap = tilted[top] - tilted[ranked[1]];
  if (blend[top] > 0 && gap > 1e-9 && !(tilted[top] - tilted[fallback] < SHC.margin) && evid) return { sh: top, src: sp && anyMarker ? 'blend' : (sp ? 'items-weak' : 'language'), blend };
  return { sh: fallback, src: 'wheel', blend };
}
function decide(cap, cfg) {
  const ranked = Object.entries(cap.fs).sort((a, b) => b[1] - a[1]);
  const p = ranked[0][0], s = pickSecondary(cap.fs, cfg);
  const tg = wheelTarget(cfg.mode === 'on' ? cfg : { ...cfg, wheel: cfg.wheel || WHEEL }, p, s, cap.fs[p], cap.fs[s]);
  const sh = pickShadow(cap, cfg, p, tg.target);
  return { p, s, sh: sh.sh, src: sh.src, r2: ranked[1][0], target: tg.target, R: tg.R, blend: sh.blend };
}
const branch = src => src === 'items' ? 'items' : (src === 'default' || src === 'wheel') ? 'fallback' : src === 'model' ? 'model' : 'blend';

// ------------------------------------------------------------------ io
const load = f => { const p = DIR + f; return fs.existsSync(p) ? JSON.parse(fs.readFileSync(p, 'utf8')) : null; };
const VARS = ['final', 'all20', 'noBirth'];
function runs(row) { const o = {}; VARS.forEach(v => { if (row.v[v]) o[v] = row.v[v]; }); if (row.flip) o.flip = row.flip; return o; }

// ------------------------------------------------------------------ parity
if (cmd === 'parity') {
  let total = 0, bad = 0;
  for (const b of [1, 2]) {
    const W = load(`combos-wheel-off-bank${b}.json`), I = load(`combos-integ-bank${b}.json`);
    if (!W) { console.log(`bank${b}: combos-wheel-off-bank${b}.json missing (not run)`); continue; }
    if (W.meta.dirty) console.log(`bank${b}: WARNING app file was dirty at run time`);
    const per = {}; let users = 0;
    W.rows.forEach((w, i) => {
      const r = I.rows[i];
      if (['T', 'S', 'cs', 'on', 'c', 'zero'].some(k => w[k] !== r[k])) { per.userMismatch = (per.userMismatch || 0) + 1; return; }
      users++;
      const wr = runs(w), ir = runs(r);
      for (const v of Object.keys(ir)) for (const f of ['p', 's', 'sh', 'src', 'K', 'r2']) { total++; if (!wr[v] || wr[v][f] !== ir[v][f]) { bad++; per[v + '.' + f] = (per[v + '.' + f] || 0) + 1; } }
    });
    console.log(`bank${b}: wheel ${W.meta.commit} (${W.meta.scoring}, override ${W.meta.override}) vs integ ${I.meta.commit}: users ${users}/${I.rows.length}, mismatches`, JSON.stringify(per), Object.keys(per).length ? 'FAIL' : 'PASS (0)');
  }
  console.log(`total fields compared ${total}, mismatches ${bad}`);
  process.exit(bad ? 1 : 0);
}

// ------------------------------------------------------------------ metrics
const ent = c => { const n = Object.values(c).reduce((a, b) => a + b, 0); return -Object.values(c).reduce((s, x) => s + (x / n) * Math.log2(x / n), 0); };
const tally = (rows, f) => { const c = {}; rows.forEach(r => { const k = f(r); c[k] = (c[k] || 0) + 1; }); return c; };
const topShare = (c, k) => { const n = Object.values(c).reduce((a, b) => a + b, 0); return 100 * Object.values(c).sort((a, b) => b - a).slice(0, k).reduce((a, b) => a + b, 0) / n; };
const maxS = c => { const n = Object.values(c).reduce((a, b) => a + b, 0); const [k, v] = Object.entries(c).sort((a, b) => b[1] - a[1])[0]; return { k, v: 100 * v / n }; };
const pct = (rows, f) => rows.length ? +(100 * rows.filter(f).length / rows.length).toFixed(1) : null;
const r1 = x => +x.toFixed(1), r3 = x => +x.toFixed(3);
const angDeg = (a, b) => { let d = Math.abs(((a - b) % 360 + 360) % 360); return d > 180 ? 360 - d : d; };
const radDist = (a, b) => { let d = Math.abs(((a - b) % (2 * Math.PI) + 2 * Math.PI) % (2 * Math.PI)); return d > Math.PI ? 2 * Math.PI - d : d; };
function variety(rows) {
  const C = tally(rows, x => x.p + '|' + x.s + '|' + x.sh), P = tally(rows, x => x.p), S = tally(rows, x => x.s), Sh = tally(rows, x => x.sh);
  return { n: rows.length, combos: Object.keys(C).length, top10: r1(topShare(C, 10)), Hcombo: r3(ent(C)), Hp: r3(ent(P)), Hs: r3(ent(S)), Hsh: r3(ent(Sh)),
    maxP: maxS(P), maxS: maxS(S), maxSh: maxS(Sh) };
}
// no worse than live on every variety measure
function vsLive(v, L) {
  const fails = [];
  if (v.combos < L.combos) fails.push('combos'); if (v.top10 > L.top10) fails.push('top10');
  for (const h of ['Hcombo', 'Hp', 'Hs', 'Hsh']) if (v[h] < L[h]) fails.push(h);
  for (const m of ['maxP', 'maxS', 'maxSh']) if (v[m].v > L[m].v + 1e-9) fails.push(m);
  return fails;
}

if (cmd === 'replay' || cmd === 'spot') {
  const banks = {};
  for (const b of [1, 2]) {
    const W = load(`combos-wheel-off-bank${b}.json`);
    if (!W) { console.log(`bank${b}: no off capture, skipped`); continue; }
    banks[b] = { W, I: load(`combos-integ-bank${b}.json`), L: load(`combos-live-bank${b}.json`) };
  }
  const OFF = { mode: 'off', wheel: WHEEL };

  // 0. replay self-check: the off-path re-derived from the captures == the engine's own off-path output
  let chk = 0, chkBad = 0;
  for (const [b, { W }] of Object.entries(banks)) W.rows.forEach(w => { for (const [v, x] of Object.entries(runs(w))) { const d = decide(x.cap, OFF); for (const f of ['p', 's', 'sh', 'src', 'r2']) { chk++; if (d[f] !== x[f]) chkBad++; } } });
  console.log(`replay self-check (off-path from captures vs engine): ${chk} fields, ${chkBad} mismatches`);
  if (chkBad) process.exit(1);

  if (cmd === 'spot') {
    const tag = process.argv[3];
    let n = 0, bad = 0; const per = {};
    for (const [b, { W }] of Object.entries(banks)) {
      const D = load(`combos-wheel-${tag}-bank${b}.json`);
      if (!D) { console.log(`bank${b}: combos-wheel-${tag}-bank${b}.json missing`); continue; }
      const o = JSON.parse(D.meta.override || '{}');
      const cfg = { mode: o.mode || 'off', lambda: o.lambda != null ? +o.lambda : 1, mu: o.mu != null ? +o.mu : 0.25, wheel: { ...WHEEL, ...(o.wheel || {}) } };
      D.rows.forEach((dr, i) => {
        const wr = runs(W.rows[i]), dd = runs(dr);
        for (const [v, x] of Object.entries(dd)) {
          const rp = decide(wr[v].cap, cfg);
          const fsSame = JSON.stringify(x.cap.fs) === JSON.stringify(wr[v].cap.fs) && x.K === wr[v].K;
          for (const [f, a, e] of [['p', rp.p, x.p], ['s', rp.s, x.s], ['sh', rp.sh, x.sh], ['src', rp.src, x.src], ['branch', branch(rp.src), x.d ? x.d.shadowBranch : branch(x.src)], ['scores+K', true, fsSame]]) {
            n++; if (a !== e) { bad++; per[`b${b}.${v}.${f}`] = (per[`b${b}.${v}.${f}`] || 0) + 1; }
          }
        }
      });
      console.log(`bank${b}: direct ${D.meta.commit} ${D.meta.scoring} override ${D.meta.override} (${D.meta.seconds}s)`);
    }
    console.log(`spot ${tag}: ${n} fields compared, ${bad} mismatches`, JSON.stringify(per), bad ? 'FAIL' : 'PASS');
    process.exit(bad ? 1 : 0);
  }

  // 1. scale: what the blend and the secondary look like where the tilts act (final runs, both banks)
  const q = (a, ps) => { const s = a.slice().sort((x, y) => x - y); return Object.fromEntries(ps.map(p => [`p${p}`, s.length ? r3(s[Math.min(s.length - 1, Math.floor(p / 100 * s.length))]) : null])); };
  const scale = {};
  for (const [b, { W }] of Object.entries(banks)) for (const grp of ['signal', 'zero']) {
    const rows = W.rows.filter(r => (grp === 'zero') === r.zero), blendRows = [], secGap = [], gap23 = [];
    rows.forEach(r => {
      const x = r.v.final, d = decide(x.cap, OFF);
      const ranked = Object.entries(x.cap.fs).sort((a, b2) => b2[1] - a[1]);
      gap23.push(ranked[1][1] - ranked[2][1]);
      const p = ranked[0][0], best90 = ranked.filter(([k]) => k !== p && angDeg(WHEEL[k], WHEEL[p]) === 90)[0];
      if (best90[0] !== ranked[1][0]) secGap.push(ranked[1][1] - best90[1]);
      if (d.src === 'items') return;
      const bl = Object.values(d.blend).sort((a, b2) => b2 - a);
      blendRows.push({ top: bl[0], gap12: bl[0] - bl[1], topMinusPair: bl[0] - d.blend[K.pair[p]], spread: bl[0] - bl[11], zero: bl[0] === 0 });
    });
    scale[`bank${b}|${grp}`] = { n: rows.length, blendBranchN: blendRows.length, blendNoEvidence: pct(blendRows, x => x.zero),
      blendTop: q(blendRows.map(x => x.top), [10, 50, 90]), blendGap12: q(blendRows.map(x => x.gap12), [10, 50, 90]), blendTopMinusPair: q(blendRows.map(x => x.topMinusPair), [10, 50, 75, 90]),
      blendSpread: q(blendRows.map(x => x.spread), [10, 50, 90]),
      secRunnerUpMinus3rd: q(gap23, [10, 50, 90]), secRunnerUpMinusBest90: q(secGap, [10, 25, 50, 75, 90]), secRunnerUpAlready90: pct(rows, r => { const rk = Object.entries(r.v.final.cap.fs).sort((a, b2) => b2[1] - a[1]); return angDeg(WHEEL[rk[1][0]], WHEEL[rk[0][0]]) === 90; }) };
  }

  // 2. one config -> metrics per bank x group
  function evalCfg(cfg) {
    const out = {};
    for (const [b, { W, I, L }] of Object.entries(banks)) for (const grp of ['signal', 'zero']) {
      const idx = W.rows.map((r, i) => i).filter(i => (grp === 'zero') === W.rows[i].zero);
      const rows = idx.map(i => {
        const w = W.rows[i], x = w.v.final, d = decide(x.cap, cfg);
        const st = chartStart(x.cap.ap);
        const fsNoChart = st ? Object.fromEntries(Object.entries(x.cap.fs).map(([k, v]) => [k, v - P_STRENGTH * st[k]])) : x.cap.fs;
        const sNoChart = pickSecondary(fsNoChart, cfg, d.p);
        const fl = decide(w.flip.cap, cfg), nb = decide(w.v.noBirth.cap, cfg);
        const ishTarget = wheelTarget({ wheel: cfg.wheel }, I.rows[i].v.final.p, I.rows[i].v.final.s, x.cap.fs[I.rows[i].v.final.p], x.cap.fs[I.rows[i].v.final.s]).target;
        return { ...d, u: w, ish: I.rows[i].v.final.sh, is: I.rows[i].v.final.s, ishTarget, sNoChart, fl, nb };
      });
      const v = variety(rows), Lv = variety(idx.map(i => L.rows[i].v.final)), Iv = variety(idx.map(i => I.rows[i].v.final));
      const sameP = rows.filter(r => r.fl.p === r.p);
      out[`bank${b}|${grp}`] = { ...v, failsVsLive: vsLive(v, Lv),
        secNotRunnerUp: pct(rows, r => r.s !== r.r2), shNotInteg: pct(rows, r => r.sh !== r.ish),
        sec90: pct(rows, r => angDeg(cfg.wheel[r.s], cfg.wheel[r.p]) === 90), sec90integ: pct(rows, r => angDeg(cfg.wheel[r.is], cfg.wheel[r.p]) === 90),
        secSameMotive: pct(rows, r => angDeg(cfg.wheel[r.s], cfg.wheel[r.p]) <= 60 && Math.floor(cfg.wheel[r.s] / 90) === Math.floor(cfg.wheel[r.p] / 90)),
        secOpposite: pct(rows, r => angDeg(cfg.wheel[r.s], cfg.wheel[r.p]) === 180),
        shWithin30: pct(rows, r => radDist(cfg.wheel[OWNER[r.sh]] * Math.PI / 180, r.target) <= Math.PI / 6 + 1e-9),
        shWithin30integ: pct(rows, r => radDist(cfg.wheel[OWNER[r.ish]] * Math.PI / 180, r.ishTarget) <= Math.PI / 6 + 1e-9),
        who: { chartOnly: pct(rows, r => r.sNoChart !== r.s && r.r2 === r.s), complementOnly: pct(rows, r => r.sNoChart === r.s && r.r2 !== r.s),
               both: pct(rows, r => r.sNoChart !== r.s && r.r2 !== r.s), neither: pct(rows, r => r.sNoChart === r.s && r.r2 === r.s),
               noBirthRunChangesS: pct(rows, r => r.nb.s !== r.s) },
        flip: { p: pct(rows, r => r.fl.p !== r.p), s: pct(rows, r => r.fl.s !== r.s), sWhenPSame: pct(sameP, r => r.fl.s !== r.s), sh: pct(rows, r => r.fl.sh !== r.sh), combo: pct(rows, r => r.fl.p + r.fl.s + r.fl.sh !== r.p + r.s + r.sh) },
        planted: pct(rows, r => r.sh === r.u.S), plantedInteg: pct(idx.map(i => I.rows[i]), r => r.v.final.sh === r.S), plantedLive: pct(idx.map(i => L.rows[i]), r => r.v.final.sh === r.S),
        branch: { items: pct(rows, r => branch(r.src) === 'items'), blend: pct(rows, r => branch(r.src) === 'blend'), fallback: pct(rows, r => branch(r.src) === 'fallback') },
        live: Lv, integ: Iv, _rows: rows };
    }
    return out;
  }
  const strip = o => Object.fromEntries(Object.entries(o).map(([k, v]) => { const { _rows, ...rest } = v; return [k, rest]; }));
  const configs = [];
  for (const lambda of [0.5, 1, 2]) for (const mu of [0.1, 0.25, 0.5]) configs.push({ tag: `l${lambda}-m${mu}`, cfg: { mode: 'on', lambda, mu, wheel: WHEEL } });
  const MU2 = (process.env.R3_MU2 || '').split(',').filter(Boolean).map(Number);   // optional rescaled mu grid
  for (const lambda of [0.5, 1, 2]) for (const mu of MU2) configs.push({ tag: `l${lambda}-m${mu}`, cfg: { mode: 'on', lambda, mu, wheel: WHEEL }, rescaled: true });
  const results = {};
  const fmtv = v => `combos ${String(v.combos).padStart(3)} top10 ${String(v.top10).padStart(4)} H ${v.Hcombo.toFixed(2)}/${v.Hp.toFixed(2)}/${v.Hs.toFixed(2)}/${v.Hsh.toFixed(2)} max ${v.maxP.v.toFixed(1)}/${v.maxS.v.toFixed(1)}/${v.maxSh.v.toFixed(1)}`;
  for (const { tag, cfg, rescaled } of configs) {
    const ev = evalCfg(cfg); results[tag] = { cfg: { lambda: cfg.lambda, mu: cfg.mu }, rescaled: !!rescaled, byBank: strip(ev) };
    for (const [k, m] of Object.entries(ev)) console.log(`${tag.padEnd(10)} ${k.padEnd(13)} ${fmtv(m)} ${m.failsVsLive.length ? 'FAIL ' + m.failsVsLive.join(',') : 'ok'} | s!=r2 ${m.secNotRunnerUp} sh!=integ ${m.shNotInteg} | s@90 ${m.sec90} (integ ${m.sec90integ}) sh<=30 ${m.shWithin30} (integ ${m.shWithin30integ}) | who c/λ/both/none ${m.who.chartOnly}/${m.who.complementOnly}/${m.who.both}/${m.who.neither} | flip ${m.flip.p}/${m.flip.s}/${m.flip.sh} | planted ${m.planted} (integ ${m.plantedInteg}) | br ${m.branch.items}/${m.branch.blend}/${m.branch.fallback}`);
  }
  // baselines, same functions: integ (= lambda 0, wheel fallback off) and live
  const base = evalCfg({ mode: 'off', wheel: WHEEL });
  for (const [k, m] of Object.entries(base)) { console.log(`live      ${k.padEnd(13)} ${fmtv(m.live)}`); console.log(`integ     ${k.padEnd(13)} ${fmtv(m.integ)} | s@90 ${m.sec90} sh<=30 ${m.shWithin30} | who c/λ/both/none ${m.who.chartOnly}/${m.who.complementOnly}/${m.who.both}/${m.who.neither} | flip ${m.flip.p}/${m.flip.s}/${m.flip.sh} | planted ${m.planted} | br ${m.branch.items}/${m.branch.blend}/${m.branch.fallback}`); }

  // 3. wheel sensitivity at the chosen config (R3_CHOSEN=l1-m0.25 style; default l1-m0.25)
  const chosen = process.env.R3_CHOSEN || 'l1-m0.25';
  const cc = results[chosen].cfg, cfgA = { mode: 'on', lambda: cc.lambda, mu: cc.mu, wheel: WHEEL }, cfgB = { ...cfgA, wheel: WHEEL_ALT };
  const evA = evalCfg(cfgA), evB = evalCfg(cfgB), sens = {};
  for (const k of Object.keys(evA)) {
    const a = evA[k]._rows, bb = evB[k]._rows;
    sens[k] = { altVariety: (({ _rows, ...r }) => r)(evB[k]), moved: { s: pct(a.map((r, i) => [r, bb[i]]), ([x, y]) => x.s !== y.s), sh: pct(a.map((r, i) => [r, bb[i]]), ([x, y]) => x.sh !== y.sh), combo: pct(a.map((r, i) => [r, bb[i]]), ([x, y]) => x.s + x.sh !== y.s + y.sh) } };
    const m = evB[k];
    console.log(`ALT wheel ${chosen} ${k.padEnd(13)} ${fmtv(m)} ${m.failsVsLive.length ? 'FAIL ' + m.failsVsLive.join(',') : 'ok'} | moved vs draft: s ${sens[k].moved.s} sh ${sens[k].moved.sh} (s or sh) ${sens[k].moved.combo} | s@90 ${m.sec90} sh<=30 ${m.shWithin30} | who ${m.who.chartOnly}/${m.who.complementOnly}/${m.who.both}/${m.who.neither} | planted ${m.planted}`);
  }
  const report = { generated: new Date().toISOString(), wheel: WHEEL, wheelAlt: WHEEL_ALT, shadowCfg: SHC, captures: Object.fromEntries(Object.entries(banks).map(([b, x]) => [b, x.W.meta])),
    selfCheck: { fields: chk, mismatches: chkBad }, scale, configs: results, baseline: strip(base), sensitivity: { chosen, ...sens } };
  fs.writeFileSync(DIR + 'wheel-replay-report.json', JSON.stringify(report, null, 1));
  console.log('scale', JSON.stringify(scale, null, 1));
  console.log('wrote', DIR + 'wheel-replay-report.json');
}
