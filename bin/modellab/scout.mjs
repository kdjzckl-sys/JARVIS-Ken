/**
 * Daily model scout - what the free lanes serve TODAY, what died, what is new,
 * and which open-weight models are the best live options.
 *
 * Why it exists. A model id is a perishable fact. On 2026-08-26 NVIDIA EOL'd the
 * ids eight Hermes seats used (410 Gone). On 2026-11-06 Kenneth hit "NVIDIA API
 * returned 410" in the cockpit: four cockpit routes call NVIDIA DIRECTLY with
 * hard-coded fallback ids, and the weekly pin-check never saw them, because it
 * only reads Hermes profiles. Between the 11-03 probe and 11-06 NVIDIA also
 * retired gpt-oss-120b, minimax-m3, kimi-k3 and deepseek-v4-pro. Weekly was too
 * slow, and the pin list was too narrow.
 *
 * What it does, once a day (install-scout-cron.ps1):
 *   1. LIST every fleet-lane provider and diff against yesterday: NEW / RETIRED ids.
 *   2. PROBE (one tiny fixed prompt, hard-timed) the union of
 *        - Hermes fleet pins (fleet.json, re-synced from the profiles first),
 *        - COCKPIT pins: jarvis-ui api routes that call NVIDIA directly, with
 *          their .env.local overrides applied (only *_MODEL lines are read),
 *        - catalog candidate patterns, and today's NEW open-weight ids (capped).
 *   3. Rank live OPEN-WEIGHT models (open-weight.json) per provider by the
 *      latest deterministic bench pass rate, then latency; list the unbenched
 *      ones as a bench queue (the deterministic bench costs no Claude tokens).
 *   4. Report jarvis-voice/config.yaml mirror drift against the real pins.
 *   5. Write runtime/modellab/scout/<date>.json + <date>.md (the daily update).
 *
 * What it never does: repin anything, edit a profile, an env file or a route,
 * or touch the Anthropic lane. Repinning is rank.mjs -> apply.ps1 -> Kenneth for
 * the fleet, and an env/route edit for the cockpit (owned by nobody: JARVIS).
 * The probe prompt is fixed and carries no data, so nothing sensitive leaves the box.
 *
 * Alerts (printed for scout.ps1 to route to inbox.md, deduplicated by fingerprint):
 *   ALERT: a pin is CONFIRMED broken - gone/auth at once; a hang/empty/http only
 *          when yesterday's run saw the same pin fail too (a monitor that cries
 *          wolf gets ignored). A 429 is WAIT, never broken.
 *   NEWS:  new open-weight ids answered today.
 *
 *   node bin/modellab/scout.mjs                 # full daily run
 *   node bin/modellab/scout.mjs --max-new 3     # cap new-id probes per provider (default 6)
 *   node bin/modellab/scout.mjs --dry           # list + diff + consumers only, no probe calls
 *
 * Exit: 0 ok, 3 a pin is confirmed broken, 1 crashed.
 */

import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const LAB = path.dirname(fileURLToPath(import.meta.url));
const REPO = path.resolve(LAB, '..', '..');

/* ── pure helpers (exported for bin/tests/test-modellab-scout.mjs) ─────────── */

export const BROKEN_NOW = new Set(['gone', 'auth', 'no_key', 'misconfigured']);
export const BROKEN_IF_REPEATED = new Set(['hang', 'http', 'empty', 'reasoning_only', 'error']);
export const WAIT = new Set(['rate_limited']);

export function compileOpenWeight(spec) {
  const inc = (spec.include || []).map((p) => new RegExp(p, 'i'));
  const exc = (spec.exclude || []).map((p) => new RegExp(p, 'i'));
  return (id) => !exc.some((r) => r.test(id)) && inc.some((r) => r.test(id));
}

/** Cockpit routes that call NVIDIA directly: `const X = process.env.Y || "id"`, then .env.local wins. */
export function parseCockpitConsumers(files, envText) {
  const env = {};
  for (const line of String(envText || '').split(/\r?\n/)) {
    const m = /^\s*([A-Z0-9_]*MODEL)\s*=\s*"?([^"#\s]+)"?\s*$/.exec(line);   // *_MODEL lines only, never a key
    if (m) env[m[1]] = m[2];
  }
  const out = [];
  for (const { rel, text } of files) {
    if (!/integrate\.api\.nvidia\.com/.test(text)) continue;
    const re = /const\s+(\w+)\s*=\s*process\.env\.(\w+)\s*\|\|\s*["']([^"']+)["']/g;
    let m;
    while ((m = re.exec(text))) {
      const [, constName, envName, fallback] = m;
      if (!/MODEL/i.test(constName)) continue;
      out.push({
        consumer: `cockpit:${rel}`, const: constName, env: envName, fallback,
        model: env[envName] || fallback, source: env[envName] ? '.env.local' : 'code default',
      });
    }
  }
  return out;
}

/** jarvis-voice/config.yaml `agents:` block -> {agent: {provider, model, api_key_env}}. Not a YAML parser. */
export function parseVoiceMirror(yamlText) {
  const lines = String(yamlText || '').split(/\r?\n/);
  const start = lines.findIndex((l) => /^agents:\s*$/.test(l));
  const out = {};
  if (start < 0) return out;
  let cur = null;
  for (let i = start + 1; i < lines.length; i++) {
    const l = lines[i];
    if (/^\S/.test(l)) break;                                   // next top-level key
    const a = /^  ([a-z0-9_-]+):\s*$/.exec(l);
    if (a) { cur = a[1]; out[cur] = {}; continue; }
    const f = /^    (provider|model|api_key_env)\s*:\s*"?([^"#\s]+)"?/.exec(l);
    if (f && cur) out[cur][f[1]] = f[2];
  }
  return out;
}

export function diffIds(prev, next) {
  const p = new Set(prev || []), n = new Set(next || []);
  return { added: [...n].filter((x) => !p.has(x)).sort(), removed: [...p].filter((x) => !n.has(x)).sort() };
}

/** Latest deterministic pass rate per provider:model across every bench run on disk. */
export function detScores(runs) {
  const best = new Map();
  for (const { stamp, rows } of runs) {
    const per = new Map();
    for (const r of rows || []) {
      if (r.graded !== 'deterministic' || !r.ok) continue;
      const ref = `${r.provider}:${r.model}`;
      const s = per.get(ref) || { pass: 0, n: 0 };
      s.n++; if (r.pass) s.pass++;
      per.set(ref, s);
    }
    for (const [ref, s] of per) {
      const prev = best.get(ref);
      if (!prev || stamp > prev.stamp) best.set(ref, { stamp, det_pass: s.n ? s.pass / s.n : null, det_n: s.n });
    }
  }
  return best;
}

export function confirmBroken(probes, prevProbes) {
  const prevBad = new Set((prevProbes || []).filter((p) => !p.alive && !WAIT.has(p.kind)).map((p) => `${p.provider}|${p.model}`));
  return probes.filter((p) => p.pinned && !p.alive && (
    BROKEN_NOW.has(p.kind) || (BROKEN_IF_REPEATED.has(p.kind) && prevBad.has(`${p.provider}|${p.model}`))
  ));
}

export function rankAlive(probes, scores, isOpen) {
  return probes
    .filter((p) => p.alive && isOpen(p.model))
    .map((p) => ({ ...p, ...(scores.get(`${p.provider}:${p.model}`) || { det_pass: null, det_n: 0, stamp: null }) }))
    .sort((a, b) => ((b.det_pass ?? -1) - (a.det_pass ?? -1)) || (a.ms - b.ms));
}

export function fingerprint(list) {
  return list.map((p) => `${p.provider}|${p.model}|${p.kind}`).sort().join(';');
}

/* ── the run ───────────────────────────────────────────────────────────────── */

const PROBE = {
  system: 'Reply with exactly one word and nothing else.',
  prompt: 'What colour is a clear midday sky? One word.',
  maxTokens: 512,     // thinking models spend hidden tokens first
  timeoutMs: 45000,
};
const POOL = { nvidia: 4, gemini: 2, cerebras: 2, mistral: 1 };   // Mistral's free tier is ~1 rps

function readJson(p, dflt) { try { return JSON.parse(fs.readFileSync(p, 'utf8')); } catch { return dflt; } }

function walk(dir, hit, acc = []) {
  let ents = [];
  try { ents = fs.readdirSync(dir, { withFileTypes: true }); } catch { return acc; }
  for (const e of ents) {
    const p = path.join(dir, e.name);
    if (e.isDirectory()) { if (e.name !== 'node_modules' && !e.name.startsWith('.')) walk(p, hit, acc); }
    else if (hit(e.name)) acc.push(p);
  }
  return acc;
}

async function pool(items, n, fn) {
  const out = new Array(items.length);
  let i = 0;
  await Promise.all(Array.from({ length: Math.max(1, Math.min(n, items.length)) }, async () => {
    while (i < items.length) { const k = i++; out[k] = await fn(items[k]); }
  }));
  return out;
}

async function main() {
  const args = {};
  for (let i = 2; i < process.argv.length; i++) {
    const a = process.argv[i];
    if (a.startsWith('--')) args[a.slice(2)] = (process.argv[i + 1] && !process.argv[i + 1].startsWith('--')) ? process.argv[++i] : true;
  }
  const maxNew = Number(args['max-new'] ?? 6);
  const { chat, listModels, PROVIDERS } = await import(pathToFileURL(path.join(LAB, 'lib', 'call.mjs')).href);

  const catalog = readJson(path.join(LAB, 'catalog.json'), { providers: {} });
  const fleet = readJson(path.join(LAB, 'fleet.json'), { seats: {} });
  const isOpen = compileOpenWeight(readJson(path.join(LAB, 'open-weight.json'), {}));
  const outDir = path.join(REPO, 'runtime', 'modellab', 'scout');
  fs.mkdirSync(outDir, { recursive: true });
  const today = new Intl.DateTimeFormat('en-CA', { timeZone: 'America/New_York' }).format(new Date());   // ET day
  const lastCatFile = path.join(outDir, 'last-catalog.json');
  const lastCat = readJson(lastCatFile, { date: null, ids: {} });
  // First run: seed the baseline from probe.mjs's last listing, so day one already
  // shows what changed since then instead of "no diff yet".
  const liveness = readJson(path.join(REPO, 'runtime', 'modellab', 'liveness.json'), null);
  if (liveness && liveness.providers) {
    for (const [id, p] of Object.entries(liveness.providers)) {
      if (!lastCat.ids[id] && p && p.ok && Array.isArray(p.ids)) { lastCat.ids[id] = p.ids; lastCat.seeded_from = `liveness.json ${liveness.probed_at}`; }
    }
  }
  const prevRunFile = fs.readdirSync(outDir).filter((f) => /^\d{4}-\d{2}-\d{2}\.json$/.test(f) && f !== `${today}.json`).sort().pop();
  const prevRun = prevRunFile ? readJson(path.join(outDir, prevRunFile), {}) : {};

  // consumers: cockpit routes that call NVIDIA directly
  const apiDir = path.join(REPO, 'jarvis-ui', 'apps', 'web', 'app', 'api');
  const routeFiles = walk(apiDir, (n) => n === 'route.ts').map((f) => ({
    rel: '/api/' + path.relative(apiDir, path.dirname(f)).split(path.sep).join('/'),
    text: fs.readFileSync(f, 'utf8'),
  }));
  let envText = '';
  try { envText = fs.readFileSync(path.join(REPO, 'jarvis-ui', 'apps', 'web', '.env.local'), 'utf8'); } catch { /* none */ }
  const cockpit = parseCockpitConsumers(routeFiles, envText);
  envText = '';   // drop the file (it holds keys) as soon as the model lines are out

  // the probe set: key = provider|model|keyEnv
  const set = new Map();
  const add = (provider, model, keyEnv, role, pinned) => {
    if (!provider || !model || !PROVIDERS[provider]) return;
    const k = `${provider}|${model}|${keyEnv || ''}`;
    const row = set.get(k) || { provider, model, key_env: keyEnv || null, roles: [], pinned: false };
    if (!row.roles.includes(role)) row.roles.push(role);
    row.pinned = row.pinned || pinned;
    set.set(k, row);
  };
  for (const [agent, seat] of Object.entries(fleet.seats || {})) {
    const p = seat.pinned;
    if (p && p.provider && p.model) add(p.provider, p.model, p.key_env, `fleet:${agent}`, true);
  }
  for (const c of cockpit) add('nvidia', c.model, catalog.providers.nvidia?.list_key_env, c.consumer, true);

  // 1. list + diff
  const providers = {};
  const lanes = Object.entries(catalog.providers).filter(([id, p]) => p.lane === 'third_party_fleet' && PROVIDERS[id]);
  for (const [id, p] of lanes) {
    const list = await listModels(id, { keyEnv: p.list_key_env || null });
    if (!list.ok) {
      providers[id] = { ok: false, kind: list.kind, status: list.status ?? 0, error: String(list.error || '').slice(0, 160) };
      continue;
    }
    const d = lastCat.ids[id] ? diffIds(lastCat.ids[id], list.ids) : { added: [], removed: [], first_seen: true };
    providers[id] = { ok: true, count: list.ids.length, ms: list.ms, ...d };
    const keyEnv = p.list_key_env || null;
    const fams = (p.candidate_patterns || []).map((x) => new RegExp(x, 'i'));
    list.ids.filter((m) => fams.some((r) => r.test(m))).slice(0, Number(p.max_candidates || 6))
      .forEach((m) => add(id, m, keyEnv, 'candidate', false));
    d.added.filter(isOpen).slice(0, maxNew).forEach((m) => add(id, m, keyEnv, 'new', false));
    lastCat.ids[id] = list.ids;   // only overwritten when the listing came back
    providers[id].ids = list.ids;
  }

  // 2. probe
  const rows = [...set.values()];
  let probes = rows.map((r) => ({ ...r, alive: null, kind: 'not_probed', status: 0, ms: 0 }));
  if (!args.dry) {
    const byProv = new Map();
    rows.forEach((r) => byProv.set(r.provider, [...(byProv.get(r.provider) || []), r]));
    const done = await Promise.all([...byProv].map(([prov, items]) => pool(items, POOL[prov] || 1, async (r) => {
      const x = await chat(r.provider, r.model, { ...PROBE, keyEnv: r.key_env });
      return { ...r, alive: x.ok, kind: x.ok ? 'ok' : (x.kind || 'error'), status: x.status ?? 0, ms: x.ms ?? 0,
        listed: providers[r.provider]?.ids ? providers[r.provider].ids.includes(r.model) : null,
        error: x.ok ? null : String(x.error || '').replace(/\s+/g, ' ').slice(0, 160) };
    })));
    probes = done.flat();
  }

  // 3. rank + bench queue
  const benchRoot = path.join(REPO, 'runtime', 'modellab', 'bench');
  const runs = (fs.existsSync(benchRoot) ? fs.readdirSync(benchRoot) : []).map((s) => ({
    stamp: s, rows: readJson(path.join(benchRoot, s, 'results.json'), {}).results || [],
  }));
  const scores = detScores(runs);
  const ranked = rankAlive(probes, scores, isOpen);
  const lastBench = runs.map((r) => r.stamp).sort().pop() || null;
  const benchQueue = ranked.filter((r) => !r.det_n).map((r) => `${r.provider}:${r.model}`);

  // 4. mirror drift (jarvis-voice/config.yaml vs the real Hermes pins)
  let mirror = {};
  try { mirror = parseVoiceMirror(fs.readFileSync(path.join(REPO, 'jarvis-voice', 'config.yaml'), 'utf8')); } catch { /* none */ }
  const drift = [];
  for (const [agent, m] of Object.entries(mirror)) {
    const pin = fleet.seats?.[agent]?.pinned;
    if (!pin || !m.model) continue;
    if (m.model !== pin.model) drift.push({ agent, mirror: m.model, real: pin.model });
  }

  // 5. alerts + write
  const broken = confirmBroken(probes, prevRun.probes);
  const suspect = probes.filter((p) => p.pinned && !p.alive && !WAIT.has(p.kind) && p.kind !== 'not_probed' && !broken.includes(p));
  const waiting = probes.filter((p) => p.pinned && WAIT.has(p.kind));
  const newsAlive = ranked.filter((r) => r.roles.includes('new'));
  const suggest = (prov) => ranked.find((r) => r.provider === prov && !r.pinned) || null;

  const stateFile = path.join(outDir, 'alert-state.json');
  const state = readJson(stateFile, { fingerprint: '' });
  const fp = fingerprint(broken);
  const alerts = [];
  if (broken.length && fp !== state.fingerprint) {
    const who = broken.map((b) => `${b.model} (${b.kind}${b.status ? ' ' + b.status : ''}) -> ${b.roles.join(', ')}`).join('; ');
    alerts.push(`ALERT: MODEL PIN BROKEN (${today}) - ${who}. Digest: runtime/modellab/scout/${today}.md`);
  }
  if (newsAlive.length) {
    alerts.push(`NEWS: ${newsAlive.length} new open-weight model(s) live (${today}): ${newsAlive.slice(0, 5).map((r) => `${r.provider}:${r.model}`).join(', ')}. Digest: runtime/modellab/scout/${today}.md`);
  }
  if (!args.dry) fs.writeFileSync(stateFile, JSON.stringify({ fingerprint: fp, date: today }, null, 2) + '\n');

  const report = {
    date: today, generated_at: new Date().toISOString(), dry: Boolean(args.dry), last_bench: lastBench,
    providers: Object.fromEntries(Object.entries(providers).map(([k, v]) => [k, { ...v, ids: undefined }])),
    cockpit, probes, broken: broken.map((b) => ({ provider: b.provider, model: b.model, kind: b.kind, roles: b.roles })),
    best: ranked.slice(0, 15).map((r) => ({ ref: `${r.provider}:${r.model}`, ms: r.ms, det_pass: r.det_pass, det_n: r.det_n, bench: r.stamp, roles: r.roles })),
    bench_queue: benchQueue, mirror_drift: drift, alerts,
  };
  fs.writeFileSync(path.join(outDir, `${today}.json`), JSON.stringify(report, null, 2) + '\n');
  if (!args.dry) fs.writeFileSync(lastCatFile, JSON.stringify({ date: today, ids: lastCat.ids }, null, 2) + '\n');

  const pct = (x) => (x == null ? 'unbenched' : `${Math.round(x * 100)}% det`);
  const md = [];
  md.push(`# Model scout ${today}`, '');
  md.push(`Free fleet lanes only (${lanes.map(([id]) => id).join(', ')}). Probe = one fixed one-word prompt. Never repins. Last bench run: ${lastBench || 'none'}.`, '');
  md.push('## Broken now', '');
  if (!broken.length && !suspect.length) md.push('Nothing pinned is broken.');
  for (const b of broken) {
    const s = suggest(b.provider);
    md.push(`- **${b.provider}:${b.model}** ${b.kind}${b.status ? ' ' + b.status : ''} -> ${b.roles.join(', ')}. Best live same-provider open-weight: ${s ? `\`${s.model}\` (${s.ms} ms, ${pct(s.det_pass)})` : 'none answered'}.`);
  }
  for (const b of suspect) md.push(`- (first failure, confirm tomorrow) ${b.provider}:${b.model} ${b.kind}${b.status ? ' ' + b.status : ''} -> ${b.roles.join(', ')}`);
  for (const w of waiting) md.push(`- (rate limited: WAIT, not dead) ${w.provider}:${w.model} -> ${w.roles.join(', ')}`);
  md.push('', '## Best live open-weight models today', '', '| model | latency | quality signal | used by |', '|---|---|---|---|');
  for (const r of ranked.slice(0, 15)) md.push(`| ${r.provider}:${r.model} | ${r.ms} ms | ${pct(r.det_pass)}${r.det_n ? ` (n=${r.det_n}, ${r.stamp})` : ''} | ${r.roles.filter((x) => x !== 'candidate' && x !== 'new').join(', ') || (r.roles.includes('new') ? 'NEW today' : '-')} |`);
  if (!ranked.length) md.push('| (none answered) | | | |');
  md.push('', `## Catalog changes since ${lastCat.date || lastCat.seeded_from || 'the last run'}`, '');
  for (const [id, p] of Object.entries(providers)) {
    if (!p.ok) { md.push(`- ${id}: listing UNREADABLE (${p.kind} ${p.status})`); continue; }
    if (p.first_seen) { md.push(`- ${id}: ${p.count} ids (first snapshot, no diff yet)`); continue; }
    md.push(`- ${id}: ${p.count} ids, +${p.added.length} new${p.added.length ? ' (' + p.added.slice(0, 12).join(', ') + ')' : ''}, -${p.removed.length} retired${p.removed.length ? ' (' + p.removed.slice(0, 12).join(', ') + ')' : ''}`);
  }
  md.push('', '## Cockpit routes calling NVIDIA directly', '');
  for (const c of cockpit) {
    const p = probes.find((x) => x.provider === 'nvidia' && x.model === c.model);
    md.push(`- ${c.consumer} \`${c.env}\` = \`${c.model}\` (${c.source}) -> ${p ? (p.alive ? 'ALIVE' : p.kind.toUpperCase() + (p.status ? ' ' + p.status : '')) : 'not probed'}`);
  }
  if (drift.length) {
    md.push('', '## jarvis-voice/config.yaml mirror drift (mirror says X, the Hermes profile runs Y)', '');
    for (const d of drift) md.push(`- ${d.agent}: mirror \`${d.mirror}\`, real \`${d.real}\``);
  }
  if (benchQueue.length) {
    md.push('', '## Bench queue (live, open-weight, never benched; deterministic bench = no Claude tokens)', '');
    md.push('```', `node bin/modellab/bench.mjs --models "${benchQueue.slice(0, 8).join(',')}"`, '```');
  }
  md.push('', 'Repin path: fleet = rank.mjs -> apply.ps1 -> Kenneth ratifies. Cockpit = the route env/default (jarvis-ui is owned by no OS: JARVIS).');
  fs.writeFileSync(path.join(outDir, `${today}.md`), md.join('\n') + '\n');

  console.log(md.join('\n'));
  for (const a of alerts) console.log(a);
  process.exitCode = broken.length ? 3 : 0;
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  main().catch((e) => { console.error(e?.stack || String(e)); process.exit(1); });
}
