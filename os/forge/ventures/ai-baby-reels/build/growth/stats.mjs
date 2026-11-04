// growth lane pure aggregation over metrics.csv rows. Zero dependencies.
import { num, median } from './lib.mjs';

// reel|platform -> { reel_id, series, platform, views (max seen, null if never reported), last (latest row), n }
export function perReelPlatform(rows) {
  const m = new Map();
  for (const r of rows) {
    const k = `${r.reel_id}|${r.platform}`;
    let o = m.get(k);
    if (!o) { o = { reel_id: r.reel_id, series: r.series, platform: r.platform, views: null, last: r, n: 0 }; m.set(k, o); }
    o.n++;
    const v = num(r.views);
    if (v !== null) o.views = Math.max(o.views ?? 0, v);
    if (new Date(r.snapshot_at) >= new Date(o.last.snapshot_at)) o.last = r;
  }
  return [...m.values()];
}

// reel -> { reel_id, series, total, byPlat:{plat:views}, hasData }
export function perReel(rows) {
  const m = new Map();
  for (const p of perReelPlatform(rows)) {
    let o = m.get(p.reel_id);
    if (!o) { o = { reel_id: p.reel_id, series: p.series, total: 0, byPlat: {}, hasData: false }; m.set(p.reel_id, o); }
    if (p.views !== null) { o.total += p.views; o.byPlat[p.platform] = p.views; o.hasData = true; }
  }
  return [...m.values()];
}

// views of a reel at roughly +24h (row with hours in [20,48] closest to 24), summed over platforms. null if none mature.
export function reelViewsAt24h(rows) {
  const best = new Map(); // reel|plat -> row
  for (const r of rows) {
    const h = num(r.hours_since_post);
    if (h === null || h < 20 || h > 48 || num(r.views) === null) continue;
    const k = `${r.reel_id}|${r.platform}`;
    const cur = best.get(k);
    if (!cur || Math.abs(h - 24) < Math.abs(num(cur.hours_since_post) - 24)) best.set(k, r);
  }
  const out = new Map();
  for (const r of best.values()) {
    let o = out.get(r.reel_id);
    if (!o) { o = { reel_id: r.reel_id, series: r.series, views: 0, pct: [], platforms: 0 }; out.set(r.reel_id, o); }
    o.views += num(r.views); o.platforms++;
    const p = num(r.avg_pct_viewed); if (p !== null) o.pct.push(p);
  }
  return [...out.values()];
}

export function hookTags(text) {
  const t = String(text || '').trim();
  const words = t.replace(/["“”'’]/g, ' ').split(/\s+/).filter(Boolean);
  const tags = [];
  tags.push(t.endsWith('?') ? 'form:question' : 'form:statement');
  tags.push(words.length <= 6 ? 'len:short' : 'len:long');
  if (/\d|\b(one|two|three|four|five|forty|four thousand|thousand|million|percent)\b/i.test(t)) tags.push('has:number');
  if (/^["“]/.test(t) || /["“][^"”]+["”]/.test(t)) tags.push('has:quoted-phrase');
  return tags;
}

// shrunk group median vs global median: (n*med + k*global)/(n+k) / global
export function shrunkLift(values, globalMed, k = 3) {
  if (!values.length || !globalMed) return 1;
  const med = median(values);
  return ((values.length * med + k * globalMed) / (values.length + k)) / globalMed;
}
export const clamp = (x, lo, hi) => Math.min(hi, Math.max(lo, x));
