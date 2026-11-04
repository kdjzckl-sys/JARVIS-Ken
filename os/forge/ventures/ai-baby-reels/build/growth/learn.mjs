// Learning rule: which series / hook form wins at ~24h -> reorder the UNPOSTED scripts queue. Deterministic, no LLM.
// Usage: node learn.mjs [--root DIR] [--now ISO] [--dry]
// Writes analytics/queue-order.json (slot -> reel_id) and analytics/recommendations.md. Never edits scripts/ (creative owns it)
// and never renames a reel id (ids are permanent). Consumers take the schedule from `slot`, not from the id.
//
// Rule (see PLAYBOOK.md section 7):
//  - Needs >= 6 reels with a ~24h snapshot and >= 2 series with >= 2 reels each, else mode=unchanged (id order kept).
//  - Score = shrunk median lift of the reel's series (weight 1) x lift of each hook tag with n >= 3 (weight 0.5), clamped [0.5, 2].
//    Shrinkage: (n*median + 3*global)/(n+3), so 2 lucky reels cannot flip the queue.
//  - Daily mix is preserved: slots held by nap-time-pod stay pod slots; rotating slots stay rotating. Reorder happens inside each class,
//    best score earliest. Rotating slots never repeat a series back-to-back when an alternative exists.
//  - Frozen (status approved|queued, or a queue manifest exists) keep their slot.
import fs from 'node:fs';
import path from 'node:path';
import { parseArgs, nowFrom, toET, readMetrics, readSpecs, postedEntries, writeAtomic, log, median, DEFAULT_ROOT } from './lib.mjs';
import { reelViewsAt24h, hookTags, shrunkLift, clamp } from './stats.mjs';

const MIN_MATURE = 6, MIN_SERIES_N = 2, TAG_MIN_N = 3, POD = 'nap-time-pod';
const DEAD = new Set(['rejected', 'failed', 'held', 'posted']);

function slotOf(id) { const m = /^abr-(\d{8})-(\d{2})$/.exec(id); return m ? { date: m[1], nn: m[2] } : null; }

export function learn(root, now) {
  const rows = readMetrics(root);
  const specs = readSpecs(root);
  const byId = new Map(specs.map((s) => [s.id, s]));
  const postedIds = new Set(postedEntries(root).map((e) => e.reel_id));
  const hasManifest = (id) => fs.existsSync(path.join(root, 'queue', `${id}.post.json`));
  const unposted = specs.filter((s) => !postedIds.has(s.id) && !DEAD.has(s.status)).sort((a, b) => a.id.localeCompare(b.id));
  const mature = reelViewsAt24h(rows).filter((m) => byId.has(m.reel_id));

  const bySeries = {}; for (const m of mature) (bySeries[byId.get(m.reel_id).series] ||= []).push(m.views);
  const seriesOk = Object.values(bySeries).filter((v) => v.length >= MIN_SERIES_N).length;
  const gm = median(mature.map((m) => m.views));
  const enough = mature.length >= MIN_MATURE && seriesOk >= 2 && gm > 0;

  const lifts = { series: {}, tags: {} };
  if (enough) {
    for (const [s, v] of Object.entries(bySeries)) lifts.series[s] = { n: v.length, median: median(v), lift: +shrunkLift(v, gm).toFixed(3) };
    const byTag = {};
    for (const m of mature) for (const t of hookTags(byId.get(m.reel_id).hook?.text)) (byTag[t] ||= []).push(m.views);
    for (const [t, v] of Object.entries(byTag)) if (v.length >= TAG_MIN_N) lifts.tags[t] = { n: v.length, median: median(v), lift: +shrunkLift(v, gm).toFixed(3) };
  }
  const score = (s) => {
    if (!enough) return 1;
    let l = Math.log(lifts.series[s.series]?.lift ?? 1);
    for (const t of hookTags(s.hook?.text)) if (lifts.tags[t]) l += 0.5 * Math.log(lifts.tags[t].lift);
    return +clamp(Math.exp(l), 0.5, 2).toFixed(3);
  };

  const frozen = (s) => s.status === 'approved' || s.status === 'queued' || hasManifest(s.id);
  const free = unposted.filter((s) => !frozen(s));
  const podSlots = free.filter((s) => s.series === POD).map((s) => s.id);
  const rotSlots = free.filter((s) => s.series !== POD).map((s) => s.id);
  const pods = free.filter((s) => s.series === POD).sort((a, b) => score(b) - score(a) || a.id.localeCompare(b.id));
  let rot = free.filter((s) => s.series !== POD).sort((a, b) => score(b) - score(a) || a.id.localeCompare(b.id));
  const rotOrdered = []; let prev = null;
  // slots are time-ordered; interleave with already-frozen/other series so the rotating class has no immediate series repeat
  while (rot.length) {
    const i = rot.findIndex((s) => s.series !== prev);
    const pick = rot.splice(i < 0 ? 0 : i, 1)[0];
    rotOrdered.push(pick); prev = pick.series;
  }
  const assign = new Map(); // slotId -> spec
  if (enough) { podSlots.forEach((sl, i) => assign.set(sl, pods[i])); rotSlots.forEach((sl, i) => assign.set(sl, rotOrdered[i])); }
  for (const s of unposted) if (!assign.has(s.id) || !enough) assign.set(s.id, s); // frozen + unchanged keep their own slot

  const order = unposted.map((s) => s.id).map((slotId) => {
    const s = assign.get(slotId);
    const sl = slotOf(slotId);
    return {
      slot: slotId, slot_date: sl ? `${sl.date.slice(0, 4)}-${sl.date.slice(4, 6)}-${sl.date.slice(6)}` : null,
      slot_time_et: sl ? (sl.nn === '01' ? '09:00' : sl.nn === '02' ? '18:00' : null) : null,
      reel_id: s.id, series: s.series, hook: s.hook?.text ?? null, score: score(s), frozen: frozen(s), moved: s.id !== slotId,
    };
  });
  const moved = order.filter((o) => o.moved).length;
  const winner = Object.entries(lifts.series).find(([, v]) => gm && v.median >= 2 * gm && v.n >= 3);
  return {
    generated_at: toET(now), mode: enough ? (moved ? 'reordered' : 'unchanged-by-data') : 'unchanged-insufficient-data',
    basis: { mature_reels: mature.length, series_with_n_ge_2: seriesOk, global_median_24h_views: gm, min_mature: MIN_MATURE },
    lifts, series_winner: winner ? winner[0] : null, moved, order,
  };
}

function recMarkdown(r, tail) {
  const L = ['# Recommendations: Nap Time Network', '', `Updated ${r.generated_at} by build/growth/learn.mjs. Weekly mix and format read; the strike log below is appended by strike.mjs.`, ''];
  L.push(`## Queue order: ${r.mode}`, '');
  L.push(`- Basis: ${r.basis.mature_reels} reels with a ~24h snapshot (need ${r.basis.min_mature}), ${r.basis.series_with_n_ge_2} series with n>=2 (need 2); global median 24h views ${r.basis.global_median_24h_views ?? 'n/a'}.`);
  if (r.mode === 'unchanged-insufficient-data') L.push('- Not enough data to learn from. The queue keeps creative\'s order. This is NOT a signal that any series is weak.');
  else {
    L.push(`- Reels moved: ${r.moved}. Series named winner (>=2x median, n>=3): ${r.series_winner ?? 'none yet'}.`);
    L.push('', '| Series | n | Median 24h views | Shrunk lift |', '|---|---|---|---|');
    for (const [s, v] of Object.entries(r.lifts.series)) L.push(`| ${s} | ${v.n} | ${v.median} | ${v.lift} |`);
    if (Object.keys(r.lifts.tags).length) {
      L.push('', '| Hook tag | n | Median 24h views | Shrunk lift |', '|---|---|---|---|');
      for (const [s, v] of Object.entries(r.lifts.tags)) L.push(`| ${s} | ${v.n} | ${v.median} | ${v.lift} |`);
    }
  }
  L.push('', '### Next 10 slots', '', '| Slot | Time ET | Reel | Series | Score | Note |', '|---|---|---|---|---|---|');
  for (const o of r.order.slice(0, 10)) L.push(`| ${o.slot} | ${o.slot_date ?? ''} ${o.slot_time_et ?? ''} | ${o.reel_id} | ${o.series} | ${o.score} | ${o.frozen ? 'frozen' : o.moved ? 'moved' : ''} |`);
  L.push('', tail || '## Strike log\n\nNone recorded.\n');
  return L.join('\n');
}

export async function main(argv) {
  const args = parseArgs(argv);
  const now = nowFrom(args);
  const r = learn(args.root, now);
  if (!args.dry) {
    writeAtomic(path.join(args.root, 'analytics', 'queue-order.json'), JSON.stringify(r, null, 2) + '\n');
    const recP = path.join(args.root, 'analytics', 'recommendations.md');
    let tail = null;
    try { const old = fs.readFileSync(recP, 'utf8'); const i = old.indexOf('## Strike log'); if (i >= 0) tail = old.slice(i); } catch { /* none */ }
    writeAtomic(recP, recMarkdown(r, tail));
    log(args.root, 'growth-learn', `mode=${r.mode} moved=${r.moved} mature=${r.basis.mature_reels}`);
  }
  console.log(JSON.stringify({ mode: r.mode, moved: r.moved, basis: r.basis, series_winner: r.series_winner, first5: r.order.slice(0, 5).map((o) => `${o.slot}<-${o.reel_id}`) }, null, 1));
  return 0;
}

if (process.argv[1]?.endsWith('learn.mjs')) main(process.argv.slice(2)).then((c) => process.exit(c)).catch((e) => { console.error(e.message); process.exit(1); });
