// End-to-end self-test of the growth lane on a SANDBOX root (never touches the real analytics/). Fixture data only.
// Usage: node selftest.mjs   -> prints PASS/FAIL per assertion, exit 1 on any failure.
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { DEFAULT_ROOT, readJson, readMetrics } from './lib.mjs';
import { main as pull } from './pull.mjs';
import { main as report } from './report.mjs';
import { main as learn } from './learn.mjs';
import { build as calendar } from './calendar.mjs';

const sb = fs.mkdtempSync(path.join(os.tmpdir(), 'abr-growth-selftest-'));
let fails = 0;
const ok = (name, cond, extra = '') => { if (!cond) fails++; console.log(`${cond ? 'PASS' : 'FAIL'}  ${name}${extra ? '  ' + extra : ''}`); };
const quiet = async (fn) => { const o = console.log; console.log = () => {}; try { return await fn(); } finally { console.log = o; } };
const w = (p, t) => { fs.mkdirSync(path.dirname(path.join(sb, p)), { recursive: true }); fs.writeFileSync(path.join(sb, p), typeof t === 'string' ? t : JSON.stringify(t)); };
const A = (now) => ['--root', sb, '--now', now];

// sandbox: real specs, fake everything else
fs.mkdirSync(path.join(sb, 'scripts'), { recursive: true });
const specFiles = fs.readdirSync(path.join(DEFAULT_ROOT, 'scripts')).filter((f) => f.endsWith('.json'));
for (const f of specFiles) fs.copyFileSync(path.join(DEFAULT_ROOT, 'scripts', f), path.join(sb, 'scripts', f));
const specs = specFiles.map((f) => readJson(path.join(sb, 'scripts', f))).sort((a, b) => a.id.localeCompare(b.id));
ok('sandbox has specs', specs.length >= 14, `${specs.length}`);

// A: nothing posted -> NO-READ
await quiet(() => report(A('2026-11-18T12:00:00-05:00')));
let kpi = readJson(path.join(sb, 'analytics', 'kpi.json'));
ok('zero posts -> day7 NO-READ', kpi.verdicts.day7.verdict === 'NO-READ');
ok('zero posts -> day14 NO-READ (never PARK)', kpi.verdicts.day14.verdict === 'NO-READ');
await quiet(() => learn(A('2026-11-18T12:00:00-05:00')));
ok('no data -> queue unchanged', readJson(path.join(sb, 'analytics', 'queue-order.json')).mode === 'unchanged-insufficient-data');

// B: 8 reels posted 11-07 09:00 on yt/ig/fb (+ tiktok manual for reel 1)
const first8 = specs.slice(0, 8);
const mult = { pod: 1 };
const base = { 'nap-time-pod': [3000, 1500, 800], 'diaper-and-co': [600, 300, 200], 'street-smalls': [1200, 700, 400] };
function writeFixtures(k) {
  for (const s of first8) {
    const [y, i, f] = base[s.series].map((v) => v * k);
    w(`fixtures-api/youtube/yt_${s.id}.json`, { columnHeaders: ['views', 'likes', 'comments', 'shares', 'averageViewDuration', 'averageViewPercentage', 'subscribersGained'].map((name) => ({ name })), rows: [[y, Math.round(y / 20), 4, 9, 14.2, 71.5, 3]] });
    w(`fixtures-api/instagram/ig_${s.id}.json`, { data: [['views', i], ['reach', i * 0.8], ['saved', 11], ['shares', 6], ['likes', 40], ['comments', 2], ['ig_reels_avg_watch_time', 9000]].map(([name, value]) => ({ name, values: [{ value }] })) });
    w(`fixtures-api/facebook/fb_${s.id}.json`, { data: [['blue_reels_play_count', f], ['post_impressions_unique', f], ['post_video_avg_time_watched', 8000]].map(([name, value]) => ({ name, values: [{ value }] })) });
  }
  w('fixtures-api/youtube/_account.json', { items: [{ statistics: { subscriberCount: '41' } }] });
  w('fixtures-api/instagram/_account.json', { followers_count: 58 });
  w('fixtures-api/facebook/_account.json', { followers_count: 12 });
}
writeFixtures(1);
for (const s of first8) {
  const t = '2026-11-07T09:00:00-05:00';
  const mk = (id) => ({ enabled: true, status: 'posted', post_id: id, posted_at: t, url: null });
  w(`posted/${s.id}.post.json`, { manifest_version: '1.0', reel_id: s.id, series: s.series, media: { duration_s: 20 }, platforms: {
    youtube: mk(`yt_${s.id}`), instagram: mk(`ig_${s.id}`), facebook: mk(`fb_${s.id}`),
    tiktok: s.id === first8[0].id ? mk(`tt_${s.id}`) : { enabled: true, status: 'manual_due', post_id: null, posted_at: null },
  } });
}
w('spend.log', first8.map((s) => JSON.stringify({ ts: '2026-11-06T10:00:00-05:00', vendor: 'x', reel_id: s.id, usd: 1.4 })).join('\n') + '\n');

// pull at +25h: expect +24h window for 8 reels x 3 platforms
await quiet(() => pull([...A('2026-11-08T10:00:00-05:00'), '--fixture']));
let rows = readMetrics(sb);
ok('fixture pull wrote 24 rows', rows.length === 24, `${rows.length}`);
ok('yt parsed', rows.find((r) => r.platform === 'youtube').views === '3000' && rows.find((r) => r.platform === 'youtube').avg_pct_viewed === '71.5');
const igRow = rows.find((r) => r.platform === 'instagram');
ok('ig derived pct viewed (9s of 20s = 45)', igRow.avg_pct_viewed === '45', igRow.avg_pct_viewed);
ok('unknown metrics left empty not 0', rows.find((r) => r.platform === 'facebook').saves === '');
ok('cost_usd joined from spend.log', rows[0].cost_usd === '1.4');
await quiet(() => pull([...A('2026-11-08T10:30:00-05:00'), '--fixture']));
ok('re-run is idempotent (no dup rows)', readMetrics(sb).length === 24);
const hdr = fs.readFileSync(path.join(sb, 'analytics', 'metrics.csv'), 'utf8').split('\n')[0];
ok('csv header matches queue.md section 5', hdr === 'snapshot_at,reel_id,series,platform,post_id,hours_since_post,views,likes,comments,shares,saves,avg_view_duration_s,avg_pct_viewed,followers_gained,followers_total,cost_usd,source');

// TikTok manual import
w('analytics/import/tiktok-2026-11-08.csv', `reel_id,views,likes,comments,shares,saves\n${first8[0].id},900,50,3,2,4\n`);
await quiet(() => pull([...A('2026-11-08T11:00:00-05:00'), '--fixture']));
ok('tiktok csv imported as manual', readMetrics(sb).some((r) => r.platform === 'tiktok' && r.source === 'manual' && r.views === '900'));
ok('import file archived', fs.existsSync(path.join(sb, 'analytics', 'import', 'done')));

// day-7 read on 11-11: 8 reels, 3+ platforms, cum >= 10000, top >= 2000 -> GO ; day14 window not closed -> NO-READ
await quiet(() => pull([...A('2026-11-11T09:30:00-05:00'), '--fixture', '--daily']));
await quiet(() => report(A('2026-11-11T12:00:00-05:00')));
kpi = readJson(path.join(sb, 'analytics', 'kpi.json'));
ok('day-7 GO on healthy fixture', kpi.verdicts.day7.verdict === 'GO', JSON.stringify(kpi.verdicts.day7));
ok('day-14 NO-READ before 11-18', kpi.verdicts.day14.verdict === 'NO-READ');
ok('cumulative views counted once per reel-platform (max, not sum of snapshots)', kpi.cumulative_views === 27700, `${kpi.cumulative_views}`);

// day-14: stale snapshot would-be PARK -> NO-READ ; fresh -> PARK ; boosted -> GO
await quiet(() => report(A('2026-11-18T12:00:00-05:00')));
kpi = readJson(path.join(sb, 'analytics', 'kpi.json'));
ok('stale data refuses to PARK', kpi.verdicts.day14.verdict === 'NO-READ' && /old/.test(kpi.verdicts.day14.reasons[0]), kpi.verdicts.day14.reasons[0]);
await quiet(() => pull([...A('2026-11-17T23:00:00-05:00'), '--fixture', '--daily']));
await quiet(() => report(A('2026-11-18T01:00:00-05:00')));
kpi = readJson(path.join(sb, 'analytics', 'kpi.json'));
ok('fresh data under floor -> day-14 PARK', kpi.verdicts.day14.verdict === 'PARK', JSON.stringify(kpi.verdicts.day14.reasons));
writeFixtures(4);
await quiet(() => pull([...A('2026-11-18T23:00:00-05:00'), '--fixture', '--daily']));
await quiet(() => report(A('2026-11-19T00:30:00-05:00')));
kpi = readJson(path.join(sb, 'analytics', 'kpi.json'));
ok('4x views -> day-14 GO', kpi.verdicts.day14.verdict === 'GO', `cum ${kpi.cumulative_views} top ${JSON.stringify(kpi.top_reel)}`);
ok('KPI.md written', fs.existsSync(path.join(sb, 'analytics', 'KPI.md')));

// learning rule
const before = specs.slice(8).map((s) => s.id);
await quiet(() => learn(A('2026-11-11T12:00:00-05:00')));
const qo = readJson(path.join(sb, 'analytics', 'queue-order.json'));
ok('learn reorders with enough data', qo.mode === 'reordered' && qo.moved > 0, `${qo.mode} moved=${qo.moved}`);
ok('same set of reels, none lost or duplicated', JSON.stringify(qo.order.map((o) => o.reel_id).sort()) === JSON.stringify(before.slice().sort()), `${qo.order.length}`);
ok('posted reels excluded from queue', qo.order.every((o) => !first8.some((s) => s.id === o.reel_id)));
const podSlots = qo.order.filter((o) => /-\d{8}-\d*[13579]$/.test(o.slot) && o.slot.endsWith('1'));
ok('pod slots (01) still hold only nap-time-pod', qo.order.filter((o) => o.slot.endsWith('-01')).every((o) => o.series === 'nap-time-pod'));
ok('rotating slots (02) never hold pod', qo.order.filter((o) => o.slot.endsWith('-02')).every((o) => o.series !== 'nap-time-pod'));
ok('no back-to-back series repeat in rotating slots', qo.order.filter((o) => o.slot.endsWith('-02')).every((o, i, a) => i === 0 || o.series !== a[i - 1].series));
ok('street-smalls (n=1 lift .90) outranks diaper-and-co (n=3 lift .64) in first rotating slot', qo.order.find((o) => o.slot.endsWith('-02')).series === 'street-smalls');
ok('ids untouched on disk', specFiles.every((f) => fs.existsSync(path.join(sb, 'scripts', f))));
ok('recommendations.md written', /Queue order: reordered/.test(fs.readFileSync(path.join(sb, 'analytics', 'recommendations.md'), 'utf8')));

// strike keeps log, writes PAUSE
const { spawnSync } = await import('node:child_process');
const st = spawnSync(process.execPath, [path.join(path.dirname(new URL(import.meta.url).pathname.replace(/^\//, '')), 'strike.mjs'), '--root', sb, '--platform', 'youtube', '--note', 'selftest strike', '--now', '2026-11-12T10:00:00-05:00']);
ok('strike writes PAUSE.youtube', st.status === 0 && fs.existsSync(path.join(sb, 'queue', 'PAUSE.youtube')), String(st.stderr || ''));
await quiet(() => learn(A('2026-11-12T11:00:00-05:00')));
ok('learn preserves strike log', /selftest strike/.test(fs.readFileSync(path.join(sb, 'analytics', 'recommendations.md'), 'utf8')));
await quiet(() => report(A('2026-11-12T11:00:00-05:00')));
ok('strike counted in KPI', readJson(path.join(sb, 'analytics', 'kpi.json')).strikes === 1);

// calendar
const cal = calendar(sb, '2026-11-05', '2026-11-11', new Date('2026-11-11T12:00:00-05:00'));
ok('calendar covers 7 days', (cal.md.match(/^## 2026-11-/gm) || []).length === 7);
ok('calendar has both slots on 11-11', /\| 09:00 \|/.test(cal.md) && /\| 18:00 \|/.test(cal.md));

fs.rmSync(sb, { recursive: true, force: true });
console.log(fails ? `\n${fails} FAILED` : '\nALL PASSED');
process.exit(fails ? 1 : 0);
