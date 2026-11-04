// Deterministic day-7 / day-14 read against the STRATEGY floor. No LLM. Writes analytics/KPI.md and analytics/kpi.json.
// Usage: node report.mjs [--root DIR] [--now ISO] [--dry]
// Zero posts, or posts with no metric rows, is NO-READ and never a market signal.
import fs from 'node:fs';
import path from 'node:path';
import {
  parseArgs, nowFrom, toET, etDay, readMetrics, postedEntries, spendByReel, strikes, writeAtomic, listFiles, log, num, median,
} from './lib.mjs';
import { perReelPlatform, perReel } from './stats.mjs';

export const WINDOWS = {
  day7: { date: '2026-11-11', label: 'Day 7', cum: 10000, top: 2000, minReels: 8, minPlatforms: 3, binding: false },
  day14: { date: '2026-11-18', label: 'Day 14 (kill check)', cum: 50000, top: 10000, minReels: 0, minPlatforms: 0, binding: true },
};
const SPEND_CAP = 150, REEL_CAP = 3, STALE_H = 36;

export function gather(root, now) {
  const rows = readMetrics(root);
  const posted = postedEntries(root);
  const pp = perReelPlatform(rows);
  const reels = perReel(rows);
  const spend = spendByReel(root);
  const pauses = (() => { try { return fs.readdirSync(path.join(root, 'queue')).filter((f) => /^PAUSE/.test(f)); } catch { return []; } })();
  const stk = strikes(root);
  const cum = reels.reduce((a, r) => a + r.total, 0);
  const top = reels.reduce((b, r) => (r.total > (b?.total ?? -1) ? r : b), null);
  const lastSnap = rows.reduce((m, r) => Math.max(m, new Date(r.snapshot_at).getTime() || 0), 0);
  const missing = posted.filter((e) => !pp.some((p) => p.reel_id === e.reel_id && p.platform === e.platform && p.views !== null));
  const liveReels = new Set(posted.map((e) => e.reel_id));
  const livePlats = new Set(posted.map((e) => e.platform));
  const reelCosts = Object.entries(spend.byReel).filter(([id]) => liveReels.has(id));
  return {
    rows, posted, pp, reels, spend, pauses, strikes: stk, cum, top, lastSnap, missing,
    liveReels: liveReels.size, livePlats: livePlats.size,
    maxReelCost: reelCosts.reduce((m, [, v]) => Math.max(m, v), 0),
    snapAgeH: lastSnap ? (now.getTime() - lastSnap) / 3.6e6 : null,
  };
}

// Pure verdict. nowDay = 'YYYY-MM-DD' ET. Returns { verdict, reasons[], checks[] }.
export function evaluate(win, g, nowDay) {
  const checks = [];
  const add = (name, pass, detail) => checks.push({ name, pass, detail });
  add('cumulative views', g.cum >= win.cum, `${g.cum} / ${win.cum}`);
  add('top reel views', (g.top?.total ?? 0) >= win.top, `${g.top?.total ?? 0} / ${win.top}${g.top ? ` (${g.top.reel_id})` : ''}`);
  if (win.minReels) add('reels live', g.liveReels >= win.minReels, `${g.liveReels} / ${win.minReels}`);
  if (win.minPlatforms) add('platforms live', g.livePlats >= win.minPlatforms, `${g.livePlats} / ${win.minPlatforms}`);
  add('strikes', g.strikes.length === 0, `${g.strikes.length}`);
  add(`spend <= $${SPEND_CAP}`, g.spend.total <= SPEND_CAP, `$${g.spend.total.toFixed(2)}`);
  add(`max reel cost <= $${REEL_CAP}`, g.maxReelCost <= REEL_CAP, `$${g.maxReelCost.toFixed(2)}`);

  const reasons = [];
  if (!g.posted.length) return { verdict: 'NO-READ', reasons: ['zero posts: no market signal exists yet'], checks };
  if (!g.rows.length) return { verdict: 'NO-READ', reasons: ['posts exist but metrics.csv has no rows: run pull.mjs'], checks };
  if (nowDay < win.date) return { verdict: 'NO-READ', reasons: [`window closes ${win.date}; numbers above are interim`], checks };

  // Floor checks decide; hygiene checks (strikes, spend) are reported but only the floor decides day-14 per STRATEGY kill condition.
  const floorOk = checks.filter((c) => /views|reels live|platforms live/.test(c.name)).every((c) => c.pass);
  const hygieneOk = checks.filter((c) => !/views|reels live|platforms live/.test(c.name)).every((c) => c.pass);
  const ok = win.binding ? floorOk : floorOk && hygieneOk;
  if (ok) {
    if (win.binding && !hygieneOk) reasons.push('floor met; hygiene check(s) failed, see table (platform pauses apply separately)');
    return { verdict: 'GO', reasons, checks };
  }
  // Would be PARK: refuse to park on incomplete or stale data.
  if (g.missing.length) return { verdict: 'NO-READ', reasons: [`would be PARK but ${g.missing.length} posted entr${g.missing.length > 1 ? 'ies have' : 'y has'} no views data (${g.missing.slice(0, 4).map((e) => `${e.reel_id}/${e.platform}`).join(', ')}${g.missing.length > 4 ? ', ...' : ''}); import/pull first`], checks };
  if (g.snapAgeH !== null && g.snapAgeH > STALE_H) return { verdict: 'NO-READ', reasons: [`would be PARK but newest snapshot is ${g.snapAgeH.toFixed(0)}h old (>${STALE_H}h); pull first`], checks };
  if (!win.binding) reasons.push('provisional: day 7 is a pace check; only the 2026-11-18 floor parks the venture');
  else reasons.push('floor missed: venture parks per STRATEGY kill condition');
  return { verdict: 'PARK', reasons, checks };
}

function groupBy(arr, f) { const m = new Map(); for (const x of arr) { const k = f(x); if (!m.has(k)) m.set(k, []); m.get(k).push(x); } return m; }

export function render(root, now, g, results) {
  const L = [];
  L.push('# KPI read: Nap Time Network', '');
  L.push(`Generated ${toET(now)} by build/growth/report.mjs. Deterministic; no LLM. Zero posts = NO-READ, never a market signal.`, '');
  L.push('| Window | Date | Verdict |', '|---|---|---|');
  for (const [k, w] of Object.entries(WINDOWS)) L.push(`| ${w.label}${w.binding ? ' (binding)' : ' (pace)'} | ${w.date} | **${results[k].verdict}** |`);
  L.push('');
  for (const [k, w] of Object.entries(WINDOWS)) {
    const r = results[k];
    L.push(`## ${w.label}: ${r.verdict}`, '');
    for (const x of r.reasons) L.push(`- ${x}`);
    L.push('', '| Check | Result | Value |', '|---|---|---|');
    for (const c of r.checks) L.push(`| ${c.name} | ${c.pass ? 'pass' : 'fail'} | ${c.detail} |`);
    L.push('');
  }
  L.push('## Totals', '', `- Posted entries: ${g.posted.length} across ${g.liveReels} reels, ${g.livePlats} platforms`);
  L.push(`- Cumulative views: ${g.cum}`);
  L.push(`- Spend: $${g.spend.total.toFixed(2)} (cap $${SPEND_CAP} before 2026-11-12); max live-reel cost $${g.maxReelCost.toFixed(2)}`);
  L.push(`- Cost per 1,000 views: ${g.cum ? '$' + ((g.spend.total / g.cum) * 1000).toFixed(2) : 'n/a'} (STRATEGY day-30 target <= $0.50)`);
  L.push(`- Newest snapshot: ${g.lastSnap ? toET(new Date(g.lastSnap)) + ` (${g.snapAgeH.toFixed(1)}h ago)` : 'none'}`);
  L.push(`- Strikes logged: ${g.strikes.length}; PAUSE files: ${g.pauses.length ? g.pauses.join(', ') : 'none'}`);
  if (g.missing.length) L.push(`- Posted but no views data: ${g.missing.map((e) => `${e.reel_id}/${e.platform}`).join(', ')}`);
  L.push('');

  L.push('## By platform', '', '| Platform | Reels | Views | Median views/reel |', '|---|---|---|---|');
  for (const [plat, list] of [...groupBy(g.pp.filter((p) => p.views !== null), (p) => p.platform)].sort()) {
    const v = list.map((p) => p.views);
    L.push(`| ${plat} | ${list.length} | ${v.reduce((a, b) => a + b, 0)} | ${median(v)} |`);
  }
  L.push('', '## By series', '', '| Series | Reels | Views | Median views/reel | vs overall median |', '|---|---|---|---|---|');
  const withData = g.reels.filter((r) => r.hasData);
  const gm = median(withData.map((r) => r.total));
  for (const [s, list] of [...groupBy(withData, (r) => r.series)].sort()) {
    const v = list.map((r) => r.total), med = median(v);
    L.push(`| ${s} | ${list.length} | ${v.reduce((a, b) => a + b, 0)} | ${med} | ${gm ? (med / gm).toFixed(2) + 'x' : 'n/a'} |`);
  }
  L.push('', '## Top reels', '', '| Reel | Series | Views | Platforms |', '|---|---|---|---|');
  for (const r of [...withData].sort((a, b) => b.total - a.total).slice(0, 10)) L.push(`| ${r.reel_id} | ${r.series} | ${r.total} | ${Object.entries(r.byPlat).map(([p, v]) => `${p} ${v}`).join(', ')} |`);
  L.push('');
  return L.join('\n');
}

export async function main(argv) {
  const args = parseArgs(argv);
  const now = nowFrom(args);
  const g = gather(args.root, now);
  const day = etDay(now);
  const results = Object.fromEntries(Object.entries(WINDOWS).map(([k, w]) => [k, evaluate(w, g, day)]));
  const md = render(args.root, now, g, results);
  const summary = {
    generated_at: toET(now), cumulative_views: g.cum, top_reel: g.top ? { id: g.top.reel_id, views: g.top.total } : null,
    reels_live: g.liveReels, platforms_live: g.livePlats, spend_usd: +g.spend.total.toFixed(2), strikes: g.strikes.length,
    verdicts: Object.fromEntries(Object.entries(results).map(([k, r]) => [k, { verdict: r.verdict, reasons: r.reasons }])),
  };
  if (!args.dry) {
    writeAtomic(path.join(args.root, 'analytics', 'KPI.md'), md);
    writeAtomic(path.join(args.root, 'analytics', 'kpi.json'), JSON.stringify(summary, null, 2) + '\n');
    log(args.root, 'growth-report', `day7=${results.day7.verdict} day14=${results.day14.verdict} cum=${g.cum}`);
  }
  console.log(JSON.stringify(summary, null, 1));
  return 0;
}

if (process.argv[1]?.endsWith('report.mjs')) main(process.argv.slice(2)).then((c) => process.exit(c)).catch((e) => { console.error(e.message); process.exit(1); });
