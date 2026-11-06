// Analytics puller. Read-only API scopes. Appends to analytics/metrics.csv (contracts/queue.md section 5).
// Usage: node pull.mjs [--root DIR] [--now ISO] [--daily] [--fixture] [--dry] [--no-import]
//  --fixture reads <root>/fixtures-api/<platform>/<post_id>.json instead of the network; refused on the real venture root.
// Secrets come only from %LOCALAPPDATA%\jarvis\ai-baby-reels\secrets.env, are sent in headers/POST bodies, never logged.
import fs from 'node:fs';
import path from 'node:path';
import {
  parseArgs, nowFrom, toET, etDay, loadEnv, pick, readJson, readMetrics, appendMetrics, parseCsv,
  postedEntries, spendByReel, log, DEFAULT_ROOT, num,
} from './lib.mjs';

const WINDOWS_H = [1, 24, 72, 168];
const GRACE_H = 6;
const GV = 'v21.0';

const empty = () => ({ views: null, likes: null, comments: null, shares: null, saves: null, avg_view_duration_s: null, avg_pct_viewed: null, followers_gained: null, followers_total: null });

async function getJson(url, headers, init = {}) {
  const res = await fetch(url, { headers, ...init });
  const text = await res.text();
  let j = null;
  try { j = JSON.parse(text); } catch { /* non-json */ }
  if (!res.ok) throw new Error(`HTTP ${res.status} ${url.split('?')[0]} ${(j?.error?.message || j?.error?.code || text.slice(0, 80)).toString().slice(0, 120)}`);
  return j;
}

// ---------- parsers (pure; tested against fixtures) ----------
export function parseYouTubeReport(j) {
  const o = empty();
  const heads = (j?.columnHeaders || []).map((h) => h.name);
  const row = (j?.rows || [])[0];
  if (!row) return o;
  const g = (n) => { const i = heads.indexOf(n); return i < 0 ? null : num(row[i]); };
  o.views = g('views'); o.likes = g('likes'); o.comments = g('comments'); o.shares = g('shares');
  o.avg_view_duration_s = g('averageViewDuration'); o.avg_pct_viewed = g('averageViewPercentage');
  o.followers_gained = g('subscribersGained');
  return o;
}
export function parseGraphInsights(j) {
  // { data: [{name, values:[{value}]}] } -> { name: value }
  const m = {};
  for (const d of j?.data || []) {
    const v = d?.values?.[0]?.value ?? d?.total_value?.value;
    m[d.name] = v;
  }
  return m;
}
const sumObj = (v) => (v && typeof v === 'object' ? Object.values(v).reduce((a, b) => a + (Number(b) || 0), 0) : num(v));

export function igFromMetrics(m, durationS) {
  const o = empty();
  o.views = num(m.views ?? m.plays); o.likes = num(m.likes); o.comments = num(m.comments);
  o.shares = num(m.shares); o.saves = num(m.saved);
  const avgMs = num(m.ig_reels_avg_watch_time);
  if (avgMs !== null) {
    o.avg_view_duration_s = +(avgMs / 1000).toFixed(2);
    if (durationS) o.avg_pct_viewed = +Math.min(100, (avgMs / 1000 / durationS) * 100).toFixed(1);
  }
  o._reach = num(m.reach);
  return o;
}
export function fbFromMetrics(m, durationS) {
  const o = empty();
  o.views = num(m.blue_reels_play_count); o.likes = sumObj(m.post_video_likes_by_reaction_type);
  const soc = m.post_video_social_actions;
  if (soc && typeof soc === 'object') { o.comments = num(soc.COMMENT ?? soc.comment); o.shares = num(soc.SHARE ?? soc.share); }
  const avgMs = num(m.post_video_avg_time_watched);
  if (avgMs !== null) {
    o.avg_view_duration_s = +(avgMs / 1000).toFixed(2);
    if (durationS) o.avg_pct_viewed = +Math.min(100, (avgMs / 1000 / durationS) * 100).toFixed(1);
  }
  o._reach = num(m.post_impressions_unique);
  return o;
}

// ---------- fetchers ----------
async function ytToken(env) {
  const id = pick(env, ['YT_CLIENT_ID', 'YOUTUBE_CLIENT_ID', 'GOOGLE_CLIENT_ID']);
  const secret = pick(env, ['YT_CLIENT_SECRET', 'YOUTUBE_CLIENT_SECRET', 'GOOGLE_CLIENT_SECRET']);
  // Analytics uses its OWN read-only token (youtube.readonly + yt-analytics.readonly) from `get-youtube-token.mjs --read`.
  // It never falls back to YT_REFRESH_TOKEN, which can upload (Ultron P2).
  const rt = pick(env, ['YT_READ_REFRESH_TOKEN']);
  if (!id || !secret || !rt) return null;
  const body = new URLSearchParams({ client_id: id, client_secret: secret, refresh_token: rt, grant_type: 'refresh_token' });
  const j = await getJson('https://oauth2.googleapis.com/token', { 'content-type': 'application/x-www-form-urlencoded' }, { method: 'POST', body });
  return j.access_token;
}

function makeSources(ctx) {
  const { env, fixtureDir, fixture } = ctx;
  const fx = (plat, name) => readJson(path.join(fixtureDir, plat, `${name}.json`));
  // Read-only analytics tokens only; the posting tokens (IG_ACCESS_TOKEN, FB_PAGE_TOKEN) are never used here (Ultron P2).
  const igTok = pick(env, ['IG_READ_TOKEN']);
  const fbTok = pick(env, ['FB_READ_TOKEN']);
  let ytAccess; // lazy
  return {
    youtube: {
      available: () => fixture || !!pick(env, ['YT_READ_REFRESH_TOKEN']),
      async pull(e, now) {
        let report, ch;
        if (fixture) { report = fx('youtube', e.post_id); ch = fx('youtube', '_account'); }
        else {
          ytAccess ??= await ytToken(env);
          if (!ytAccess) throw new Error('no youtube token');
          const h = { authorization: `Bearer ${ytAccess}` };
          const q = new URLSearchParams({
            ids: 'channel==MINE', startDate: etDay(e.posted_at), endDate: etDay(now),
            metrics: 'views,likes,comments,shares,averageViewDuration,averageViewPercentage,subscribersGained',
            filters: `video==${e.post_id}`,
          });
          report = await getJson(`https://youtubeanalytics.googleapis.com/v2/reports?${q}`, h);
          try { ch = await getJson('https://www.googleapis.com/youtube/v3/channels?part=statistics&mine=true', h); } catch { ch = null; }
        }
        const o = parseYouTubeReport(report);
        o.followers_total = num(ch?.items?.[0]?.statistics?.subscriberCount);
        return o;
      },
    },
    instagram: {
      available: () => fixture || !!igTok,
      async pull(e) {
        let m = {}, acct;
        if (fixture) { m = parseGraphInsights(fx('instagram', e.post_id)); acct = fx('instagram', '_account'); }
        else {
          const h = { authorization: `Bearer ${igTok}` };
          const metrics = ['views', 'reach', 'saved', 'shares', 'likes', 'comments', 'ig_reels_avg_watch_time'];
          for (const name of metrics) { // one call per metric: an unsupported metric must not zero the rest
            try { Object.assign(m, parseGraphInsights(await getJson(`https://graph.instagram.com/${GV}/${e.post_id}/insights?metric=${name}`, h))); }
            catch (err) { if (name === 'views') { try { Object.assign(m, parseGraphInsights(await getJson(`https://graph.instagram.com/${GV}/${e.post_id}/insights?metric=plays`, h))); } catch { /* leave empty */ } } }
          }
          try { acct = await getJson(`https://graph.instagram.com/${GV}/me?fields=followers_count`, h); } catch { acct = null; }
        }
        const o = igFromMetrics(m, e.duration_s);
        o.followers_total = num(acct?.followers_count);
        return o;
      },
    },
    facebook: {
      available: () => fixture || !!fbTok,
      async pull(e) {
        let m = {}, acct;
        if (fixture) { m = parseGraphInsights(fx('facebook', e.post_id)); acct = fx('facebook', '_account'); }
        else {
          const h = { authorization: `Bearer ${fbTok}` };
          const metrics = ['blue_reels_play_count', 'post_impressions_unique', 'post_video_avg_time_watched', 'post_video_likes_by_reaction_type', 'post_video_social_actions'];
          for (const name of metrics) {
            try { Object.assign(m, parseGraphInsights(await getJson(`https://graph.facebook.com/${GV}/${e.post_id}/video_insights?metric=${name}`, h))); } catch { /* leave empty */ }
          }
          try { acct = await getJson(`https://graph.facebook.com/${GV}/me?fields=followers_count`, h); } catch { acct = null; }
        }
        const o = fbFromMetrics(m, e.duration_s);
        o.followers_total = num(acct?.followers_count);
        return o;
      },
    },
  };
}

// ---------- scheduling ----------
export function dueSnapshot(hours, existing, now, daily) {
  // existing: this reel+platform's prior rows. Returns reason string or null.
  const hs = existing.map((r) => Number(r.hours_since_post)).filter((x) => !isNaN(x));
  for (const w of WINDOWS_H) {
    if (hours >= w && hours < w + GRACE_H && !hs.some((h) => h >= w && h < w + GRACE_H)) return `+${w}h`;
  }
  if (daily) {
    const today = etDay(now);
    if (!existing.some((r) => etDay(new Date(r.snapshot_at)) === today)) return 'daily';
  }
  return null;
}

// ---------- TikTok manual CSV import ----------
function importTikTok(root, now, spend, posted, existing, dry) {
  const dir = path.join(root, 'analytics', 'import');
  let files = [];
  try { files = fs.readdirSync(dir).filter((f) => /^tiktok.*\.csv$/i.test(f)); } catch { return { rows: [], files: [] }; }
  const rows = [];
  const keys = new Set(existing.map((r) => `${r.snapshot_at}|${r.reel_id}|${r.platform}`));
  for (const f of files) {
    for (const r of parseCsv(fs.readFileSync(path.join(dir, f), 'utf8'))) {
      if (!r.reel_id || r.views === '' || r.views === undefined) continue;
      const entry = posted.find((p) => p.reel_id === r.reel_id && p.platform === 'tiktok');
      const snap = r.snapshot_at ? new Date(r.snapshot_at) : now;
      const hours = entry ? +((snap - entry.posted_at) / 3.6e6).toFixed(1) : null;
      const row = {
        snapshot_at: toET(snap), reel_id: r.reel_id, series: entry?.series || r.series || '', platform: 'tiktok',
        post_id: r.post_id || entry?.post_id || '', hours_since_post: hours ?? '',
        views: num(r.views) ?? '', likes: num(r.likes) ?? '', comments: num(r.comments) ?? '', shares: num(r.shares) ?? '', saves: num(r.saves) ?? '',
        avg_view_duration_s: num(r.avg_view_duration_s) ?? '', avg_pct_viewed: num(r.avg_pct_viewed) ?? '',
        followers_gained: num(r.followers_gained) ?? '', followers_total: num(r.followers_total) ?? '',
        cost_usd: spend.byReel[r.reel_id] !== undefined ? +spend.byReel[r.reel_id].toFixed(2) : '', source: 'manual',
      };
      const k = `${row.snapshot_at}|${row.reel_id}|tiktok`;
      if (keys.has(k)) continue;
      keys.add(k);
      rows.push(row);
    }
  }
  if (!dry && files.length) {
    fs.mkdirSync(path.join(dir, 'done'), { recursive: true });
    for (const f of files) fs.renameSync(path.join(dir, f), path.join(dir, 'done', `${etDay(now)}-${f}`));
  }
  return { rows, files };
}

export async function main(argv) {
  const args = parseArgs(argv);
  const root = args.root;
  const now = nowFrom(args);
  const fixture = !!args.fixture;
  if (fixture && root === DEFAULT_ROOT) {
    console.error('refused: --fixture would write fake rows into the real metrics.csv; pass --root <sandbox>');
    return 2;
  }
  const env = fixture ? {} : loadEnv();
  const ctx = { env, fixture, fixtureDir: path.join(root, 'fixtures-api') };
  const sources = makeSources(ctx);
  const spend = spendByReel(root);
  const existingAll = readMetrics(root);
  const posted = postedEntries(root);
  const out = [];
  const notes = [];

  if (!posted.length) notes.push('no posted reels: nothing to pull (NO-READ, not a market signal)');

  for (const e of posted) {
    if (e.platform === 'tiktok') continue;
    const src = sources[e.platform];
    if (!src) continue;
    const existing = existingAll.filter((r) => r.reel_id === e.reel_id && r.platform === e.platform);
    const hours = (now - e.posted_at) / 3.6e6;
    if (hours < 0) continue;
    const why = dueSnapshot(hours, existing, now, !!args.daily);
    if (!why) continue;
    if (!e.post_id) { notes.push(`${e.reel_id}/${e.platform}: posted but no post_id`); continue; }
    if (!src.available()) { notes.push(`${e.reel_id}/${e.platform}: no credentials, skipped (${why})`); continue; }
    try {
      const m = await src.pull(e, now);
      out.push({
        snapshot_at: toET(now), reel_id: e.reel_id, series: e.series, platform: e.platform, post_id: e.post_id,
        hours_since_post: hours.toFixed(1), views: m.views ?? '', likes: m.likes ?? '', comments: m.comments ?? '',
        shares: m.shares ?? '', saves: m.saves ?? '', avg_view_duration_s: m.avg_view_duration_s ?? '',
        avg_pct_viewed: m.avg_pct_viewed ?? '', followers_gained: m.followers_gained ?? '', followers_total: m.followers_total ?? '',
        cost_usd: spend.byReel[e.reel_id] !== undefined ? +spend.byReel[e.reel_id].toFixed(2) : '', source: 'api',
      });
      notes.push(`${e.reel_id}/${e.platform}: pulled (${why})`);
    } catch (err) {
      notes.push(`${e.reel_id}/${e.platform}: FAILED ${String(err.message).slice(0, 160)}`);
    }
  }

  if (!args['no-import']) {
    const imp = importTikTok(root, now, spend, posted, existingAll, !!args.dry);
    out.push(...imp.rows);
    if (imp.files.length) notes.push(`tiktok import: ${imp.rows.length} rows from ${imp.files.length} file(s)`);
  }

  if (out.length && !args.dry) appendMetrics(root, out);
  for (const n of notes) log(root, 'growth-pull', n);
  console.log(JSON.stringify({ at: toET(now), posted_entries: posted.length, rows_written: args.dry ? 0 : out.length, rows_would_write: out.length, notes }, null, 1));
  return 0;
}

if (import.meta.url === new URL(`file:///${process.argv[1].replace(/\\/g, '/')}`).href || process.argv[1]?.endsWith('pull.mjs')) {
  main(process.argv.slice(2)).then((c) => process.exit(c)).catch((e) => { console.error(e.message); process.exit(1); });
}
