// growth lane shared helpers. Zero dependencies. Node ESM.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
export const DEFAULT_ROOT = path.resolve(here, '..', '..');
export const SECRETS_PATH = path.join(process.env.LOCALAPPDATA || '', 'jarvis', 'ai-baby-reels', 'secrets.env');
export const PLATFORMS = ['youtube', 'instagram', 'facebook', 'tiktok'];
export const CSV_HEADER = 'snapshot_at,reel_id,series,platform,post_id,hours_since_post,views,likes,comments,shares,saves,avg_view_duration_s,avg_pct_viewed,followers_gained,followers_total,cost_usd,source';
export const COLS = CSV_HEADER.split(',');

export function parseArgs(argv) {
  const a = { _: [] };
  for (let i = 0; i < argv.length; i++) {
    const t = argv[i];
    if (t.startsWith('--')) {
      const k = t.slice(2);
      const nxt = argv[i + 1];
      if (nxt === undefined || nxt.startsWith('--')) a[k] = true;
      else { a[k] = nxt; i++; }
    } else a._.push(t);
  }
  a.root = path.resolve(a.root && a.root !== true ? a.root : DEFAULT_ROOT);
  return a;
}

// ---- America/New_York time ----
const dtf = new Intl.DateTimeFormat('en-US', {
  timeZone: 'America/New_York', hourCycle: 'h23',
  year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', second: '2-digit',
});
function etFields(d) {
  const o = {};
  for (const p of dtf.formatToParts(d)) o[p.type] = p.value;
  return o;
}
export function etDay(d) { const f = etFields(d); return `${f.year}-${f.month}-${f.day}`; }
export function etHour(d) { return Number(etFields(d).hour); }
export function toET(d) {
  const f = etFields(d);
  const asUtc = Date.UTC(+f.year, +f.month - 1, +f.day, +f.hour, +f.minute, +f.second);
  const offMin = Math.round((asUtc - Math.floor(d.getTime() / 1000) * 1000) / 60000);
  const sign = offMin < 0 ? '-' : '+';
  const ab = Math.abs(offMin);
  const off = `${sign}${String(Math.floor(ab / 60)).padStart(2, '0')}:${String(ab % 60).padStart(2, '0')}`;
  return `${f.year}-${f.month}-${f.day}T${f.hour}:${f.minute}:${f.second}${off}`;
}
export function nowFrom(args) {
  if (args.now && args.now !== true) {
    const d = new Date(args.now);
    if (isNaN(d)) throw new Error(`bad --now: ${args.now}`);
    return d;
  }
  return new Date();
}

// ---- fs ----
export function readJson(p, fallback = null) {
  try { return JSON.parse(fs.readFileSync(p, 'utf8').replace(/^﻿/, '')); } catch { return fallback; }
}
export function listFiles(dir, ext) {
  try { return fs.readdirSync(dir).filter((f) => f.endsWith(ext)).sort().map((f) => path.join(dir, f)); } catch { return []; }
}
export function writeAtomic(p, text) {
  fs.mkdirSync(path.dirname(p), { recursive: true });
  const tmp = `${p}.tmp-${process.pid}`;
  fs.writeFileSync(tmp, text, 'utf8');
  fs.renameSync(tmp, p);
}
export function log(root, lane, msg) {
  const now = new Date();
  const line = `${toET(now)} ${msg}\n`;
  try {
    fs.mkdirSync(path.join(root, 'logs'), { recursive: true });
    fs.appendFileSync(path.join(root, 'logs', `${lane}-${etDay(now)}.log`), line);
  } catch { /* logging must never break a run */ }
  return line.trim();
}

// ---- env (secrets never printed) ----
export function loadEnv(p = SECRETS_PATH) {
  const env = {};
  let txt = '';
  try { txt = fs.readFileSync(p, 'utf8'); } catch { return env; }
  for (const raw of txt.split(/\r?\n/)) {
    const line = raw.trim();
    if (!line || line.startsWith('#')) continue;
    const i = line.indexOf('=');
    if (i < 1) continue;
    env[line.slice(0, i).trim()] = line.slice(i + 1).trim().replace(/^["']|["']$/g, '');
  }
  return env;
}
export function pick(env, names) {
  for (const n of names) if (env[n]) return env[n];
  return null;
}

// ---- csv ----
export function csvEscape(v) {
  if (v === null || v === undefined) return '';
  const s = String(v);
  return /[",\r\n]/.test(s) ? `"${s.replace(/"/g, '""')}"` : s;
}
export function parseCsv(text) {
  text = text.replace(/^﻿/, '');
  const rows = [];
  let row = [], cur = '', q = false;
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (q) {
      if (c === '"') { if (text[i + 1] === '"') { cur += '"'; i++; } else q = false; } else cur += c;
    } else if (c === '"') q = true;
    else if (c === ',') { row.push(cur); cur = ''; }
    else if (c === '\n') { row.push(cur); rows.push(row); row = []; cur = ''; }
    else if (c !== '\r') cur += c;
  }
  if (cur !== '' || row.length) { row.push(cur); rows.push(row); }
  const clean = rows.filter((r) => r.some((x) => x !== ''));
  if (!clean.length) return [];
  const head = clean[0].map((h) => h.trim());
  return clean.slice(1).map((r) => Object.fromEntries(head.map((h, i) => [h, r[i] ?? ''])));
}
export function readMetrics(root) {
  const p = path.join(root, 'analytics', 'metrics.csv');
  try { return parseCsv(fs.readFileSync(p, 'utf8')); } catch { return []; }
}
export function appendMetrics(root, rows) {
  const p = path.join(root, 'analytics', 'metrics.csv');
  fs.mkdirSync(path.dirname(p), { recursive: true });
  let out = '';
  if (!fs.existsSync(p) || fs.statSync(p).size === 0) out += CSV_HEADER + '\n';
  for (const r of rows) out += COLS.map((c) => csvEscape(r[c])).join(',') + '\n';
  fs.appendFileSync(p, out, 'utf8');
}
export const num = (v) => (v === '' || v === null || v === undefined || isNaN(Number(v)) ? null : Number(v));

// ---- venture state ----
export function spendByReel(root) {
  const out = {};
  let total = 0;
  let txt = '';
  try { txt = fs.readFileSync(path.join(root, 'spend.log'), 'utf8'); } catch { return { byReel: out, total }; }
  for (const l of txt.split(/\r?\n/)) {
    if (!l.trim()) continue;
    try {
      const j = JSON.parse(l);
      const usd = Number(j.usd) || 0;
      total += usd;
      if (j.reel_id) out[j.reel_id] = (out[j.reel_id] || 0) + usd;
    } catch { /* skip bad line */ }
  }
  return { byReel: out, total };
}
export function readSpecs(root) {
  return listFiles(path.join(root, 'scripts'), '.json').map((f) => readJson(f)).filter((s) => s && s.id);
}
// Every platform entry with status posted and a posted_at, from queue/ and posted/ manifests.
export function postedEntries(root) {
  const out = [];
  const files = [...listFiles(path.join(root, 'posted'), '.post.json'), ...listFiles(path.join(root, 'queue'), '.post.json')];
  const seen = new Set();
  for (const f of files) {
    const m = readJson(f);
    if (!m || !m.reel_id) continue;
    for (const [plat, p] of Object.entries(m.platforms || {})) {
      if (!p || p.status !== 'posted' || !p.posted_at) continue;
      const k = `${m.reel_id}|${plat}`;
      if (seen.has(k)) continue;
      seen.add(k);
      out.push({
        reel_id: m.reel_id, series: m.series || '', platform: plat, post_id: p.post_id || '',
        posted_at: new Date(p.posted_at), url: p.url || null, duration_s: m.media?.duration_s ?? null,
      });
    }
  }
  return out;
}
export function latestByReelPlatform(rows) {
  const best = new Map();
  const maxv = new Map();
  for (const r of rows) {
    const k = `${r.reel_id}|${r.platform}`;
    maxv.set(k, Math.max(num(r.views) ?? 0, maxv.get(k) ?? 0));
    const cur = best.get(k);
    if (!cur || new Date(r.snapshot_at) > new Date(cur.snapshot_at)) best.set(k, r);
  }
  return [...best.entries()].map(([k, r]) => ({ ...r, _maxViews: maxv.get(k) }));
}
export function median(a) {
  if (!a.length) return null;
  const s = [...a].sort((x, y) => x - y);
  const m = s.length >> 1;
  return s.length % 2 ? s[m] : (s[m - 1] + s[m]) / 2;
}
export function strikes(root) {
  const p = path.join(root, 'analytics', 'strikes.log');
  try {
    return fs.readFileSync(p, 'utf8').split(/\r?\n/).filter(Boolean).map((l) => JSON.parse(l));
  } catch { return []; }
}
