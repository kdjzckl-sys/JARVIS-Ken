/**
 * The revolver core: pick a chamber, fire, fall through, record.
 *
 * Two gates run before any socket opens, in this order, and both fail closed:
 *
 *   1. CLASS  - a Class A workload can only reach a chamber whose ceiling is A.
 *               Today that is exactly one chamber, local-ollama, and it is not
 *               installed. So Class A cannot leave this box through the
 *               revolver, by construction rather than by care.
 *   2. GUARD  - lib/guard.mjs scans the literal bytes of the payload. Class is
 *               a claim about a workload; the guard is a fact about a string.
 *
 * Then selection, then the call. On failure the cylinder advances - a 429 is
 * not an error, it is the next chamber's turn.
 */

import crypto from 'node:crypto';
import fs from 'node:fs';
import path from 'node:path';
import { REPO_ROOT, getKey, loadKeys } from './keys.mjs';
import * as guard from './guard.mjs';
import * as state from './state.mjs';
import * as ledger from './ledger.mjs';

export const CHAMBERS_FILE = path.join(REPO_ROOT, 'bin', 'revolver', 'chambers.json');

export const EXIT = {
  OK: 0,
  BAD_INPUT: 1,
  BLOCKED_GATE: 2,   // class gate or egress guard
  NO_CHAMBER: 3,     // route resolves to nothing usable
  ALL_FAILED: 4,     // every eligible chamber was tried and failed
};

/**
 * The subtree that decides WHERE bytes go and WHICH class may go there.
 *
 * Deliberately excludes `routes[*].order`, which is what rank.mjs --commit
 * rewrites - so re-ranking never invalidates ratification, but changing a
 * base_url, a ceiling, a status, a key binding or a request_extra does.
 */
export function securityDigest(cfg) {
  const sub = Object.fromEntries(Object.entries(cfg.chambers || {}).map(([id, c]) => [id, {
    base_url: c.base_url, class_ceiling: c.class_ceiling, status: c.status,
    key_env: c.key_env ?? null, jurisdiction: c.jurisdiction,
    request_extra: c.request_extra ?? null, url_vars: c.url_vars ?? null,
    host: c.host ?? null,
  }]));
  return crypto.createHash('sha256').update(JSON.stringify(sub)).digest('hex');
}

/**
 * @param {object} [o]
 * @param {boolean} [o.forFiring] enforce ratification. TRUE on any path that
 *   opens a socket; false for status / route / guard, which are how Kenneth
 *   inspects an unratified pool and must keep working while it is cold.
 *
 * Ultron P2-2: `ratified_by_kenneth` existed in the file and was read by
 * nothing - a comment with the shape of a control.
 */
export function loadChambers({ forFiring = false } = {}) {
  const raw = fs.readFileSync(CHAMBERS_FILE, 'utf8').replace(/^﻿/, '');
  const cfg = JSON.parse(raw);
  if (forFiring) {
    if (cfg.ratified_by_kenneth !== true) {
      throw new Error('chambers.json is not ratified - the pool is cold. Review it, then: node bin/revolver/cli.mjs ratify --commit');
    }
    if (cfg.ratified_digest !== securityDigest(cfg)) {
      throw new Error('chambers.json security subtree changed since ratification - re-ratify before firing: node bin/revolver/cli.mjs ratify --commit');
    }
  }
  return cfg;
}

const CLASSES = new Set(['A', 'B', 'C']);

/**
 * Anything unknown, absent, or malformed is Class A.
 *
 * COUNCIL.md section 2: "Class A is the default. A workload with no explicit
 * class is Class A." The first version of this file inverted that sentence -
 * it restricted only the literal string 'A' and passed everything else, so
 * `fire({route, prompt})` with no class at all reached a hosted chamber
 * (Ultron P0-1, 2026-08-17). Allowlist, default-deny, one place.
 */
export function normalizeClass(cls) {
  if (cls === undefined || cls === null) return 'A';
  if (typeof cls !== 'string' && typeof cls !== 'number') return 'A';
  const s = String(cls).trim().toUpperCase();
  return CLASSES.has(s) ? s : 'A';
}

/** A ceiling of 'A' carries A and B; a ceiling of 'B' carries only B. */
function ceilingCarries(ceiling, cls) {
  const c = normalizeClass(cls);
  if (c === 'A') return ceiling === 'A';
  if (c === 'B') return ceiling === 'A' || ceiling === 'B';
  return false;                     // Class C never reaches a chamber at all
}

// Env var names the revolver is permitted to read. Ultron P1-3: loadKeys() was
// building a 113-entry secret table (it needs nine) and resolveBaseUrl would
// interpolate ANY of them into an outbound URL - proven live against
// JARVIS_HTTP_TOKEN and ELEVENLABS_API_KEY. Least privilege, enforced here.
export const ALLOWED_ENV = new Set([
  'CEREBRAS_API_KEY', 'MISTRAL_API_KEY', 'NVIDIA_API_KEY', 'GROQ_API_KEY',
  'GOOGLE_AI_STUDIO_KEY', 'OPENROUTER_API_KEY', 'CLOUDFLARE_API_TOKEN',
  'CLOUDFLARE_ACCOUNT_ID', 'GITHUB_MODELS_TOKEN',
  // Added 2026-08-23 research sweep. All five chambers are needs_key; the
  // names are allowlisted now so keying one later is a single edit, not a
  // debugging session about why a present key reads as absent.
  'SAMBANOVA_API_KEY', 'OVH_AI_TOKEN', 'HF_TOKEN', 'OLLAMA_API_KEY',
  'VERCEL_AI_GATEWAY_KEY',
]);

const SECRETY = /KEY|TOKEN|SECRET|PASSWORD|PASS|CRED/;

/**
 * Resolve a chamber's base_url, and refuse anything that could turn a config
 * edit into credential exfiltration. Throws rather than returning a bad URL -
 * the caller treats a throw as "this chamber is unusable", which is the
 * fail-closed direction.
 */
function resolveBaseUrl(chamber, chamberId) {
  const keys = loadKeys();
  const allowedVars = new Set(chamber.url_vars || []);

  const url = String(chamber.base_url).replace(/\{([A-Z0-9_]+)\}/g, (_, name) => {
    if (!allowedVars.has(name)) throw new Error(`chamber ${chamberId}: '${name}' is not in that chamber's url_vars allowlist`);
    if (SECRETY.test(name)) throw new Error(`chamber ${chamberId}: '${name}' looks like a credential and may never be templated into a URL`);
    const v = keys[name] || process.env[name];
    if (!v) throw new Error(`chamber ${chamberId}: url var '${name}' is not set`);
    return v;
  });

  let u;
  try { u = new URL(url); } catch { throw new Error(`chamber ${chamberId}: base_url is not a valid URL`); }
  const loopback = u.hostname === 'localhost' || u.hostname === '127.0.0.1' || u.hostname === '[::1]';
  if (u.protocol !== 'https:' && !loopback) throw new Error(`chamber ${chamberId}: non-HTTPS base_url would send the key in plaintext`);
  if (chamber.host && u.host !== chamber.host) throw new Error(`chamber ${chamberId}: host ${u.host} does not match the pinned host ${chamber.host}`);

  // Belt: even through an allowed var, a secret value must never end up in a URL.
  for (const v of Object.values(keys)) {
    if (v && String(v).length > 12 && url.includes(v)) throw new Error(`chamber ${chamberId}: a secret value appears in the resolved base_url`);
  }
  return url;
}

function modelDenied(chamber, model) {
  for (const [pat, why] of Object.entries(chamber.denied_models || {})) {
    if (model === pat || model.toLowerCase().includes(pat.toLowerCase())) return why;
  }
  return null;
}

/**
 * Build the ordered firing list for a route.
 *
 * @returns {{picks: Array, skipped: Array}} picks are ready to fire, in order.
 */
export function select(cfg, routeName, { cls = 'A', st = null, now = Date.now(), only = null, ignoreCooldown = false } = {}) {
  const route = cfg.routes?.[routeName];
  if (!route) throw new Error(`route '${routeName}' not in chambers.json`);
  const s = st || state.load();
  const picks = [];
  const skipped = [];

  // `only` pins the firing list to one chamber:model. The doctor probe uses it
  // so a dead chamber cannot be masked by a healthy neighbour taking the call.
  const order = only ? [[only]] : (route.order || []);

  for (const tier of order) {
    const members = [];
    for (const ref of tier) {
      const [chamberId, ...rest] = String(ref).split(':');
      const model = rest.join(':');
      const chamber = cfg.chambers?.[chamberId];
      const note = (reason) => skipped.push({ ref, chamber: chamberId, model, reason });

      if (!chamber) { note('chamber not in catalog'); continue; }
      if (chamber.status !== 'live') {
        note(`status '${chamber.status}'${chamber.blocked_on ? ' - ' + chamber.blocked_on.join('; ') : ''}`);
        continue;
      }
      if (!ceilingCarries(chamber.class_ceiling, cls)) {
        note(`class ${cls} exceeds chamber ceiling ${chamber.class_ceiling}`);
        continue;
      }
      const jur = cfg.policy?.deny_jurisdictions || [];
      if (jur.includes(chamber.jurisdiction)) { note(`jurisdiction ${chamber.jurisdiction} denied by policy`); continue; }
      const allowJur = cfg.policy?.allow_jurisdictions;
      if (Array.isArray(allowJur) && allowJur.length && !allowJur.includes(chamber.jurisdiction)) {
        note(`jurisdiction ${chamber.jurisdiction} not in allow list`); continue;
      }
      if (cfg.policy?.block_if_trains_on_input && String(chamber.trains_on_input).startsWith('yes')) {
        note('chamber trains on input and policy blocks that'); continue;
      }
      const denied = modelDenied(chamber, model);
      if (denied) { note(`model denied: ${denied}`); continue; }
      if (!chamber.models?.[model]) { note('model not listed for this chamber'); continue; }
      if (chamber.key_env && !getKey(chamber.key_env)) { note(`no ${chamber.key_env} on this box`); continue; }

      const avail = state.availability(s, chamberId, chamber.limits, now, { ignoreCooldown });
      if (!avail.available) { note(avail.reason); continue; }

      // resolveBaseUrl throws on anything it will not send to. A bad chamber
      // record must disqualify that chamber, not take down the whole selection.
      let baseUrl;
      try { baseUrl = resolveBaseUrl(chamber, chamberId); }
      catch (e) { note(e.message); continue; }

      members.push({
        ref, chamberId, model, chamber,
        baseUrl,
        keyEnv: chamber.key_env,
        lastUsed: state.lastUsed(s, chamberId),
        usedMinute: avail.usedMinute,
        usedDay: avail.usedDay,
      });
    }
    // Round-robin inside the tier: least-recently-used first. This is the
    // rotation that spreads a fixed free quota across chambers instead of
    // burning the favourite's daily allowance by 9am.
    members.sort((a, b) => a.lastUsed - b.lastUsed);
    picks.push(...members);
  }

  return { picks, skipped, route };
}

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

/**
 * Minimum gap between two calls to the same chamber.
 *
 * Counting requests-per-minute is not enough: free tiers enforce a BURST limit,
 * and a loop that fires five calls in two seconds gets 429ed while still far
 * under the per-minute number. Measured on this box 2026-08-17 - cerebras
 * returned request_quota_exceeded after six calls in a minute, and mistral
 * rate_limited at roughly 1.1 calls/sec, both nominally in quota. So the
 * revolver paces itself instead of re-learning each provider's burst window one
 * 429 at a time.
 */
function paceFor(chamber) {
  if (typeof chamber.min_interval_ms === 'number') return chamber.min_interval_ms;
  const rpm = chamber.limits?.rpm;
  return rpm ? Math.ceil(60000 / rpm) : 0;
}

function classifyError(status, err) {
  if (status === 429) return 'rate_limited';
  if (status === 401 || status === 403 || status === 404 || status === 400) return 'misconfigured';
  if (status && status >= 500) return 'transport';
  if (err && /abort|timeout/i.test(String(err.name || err.message))) return 'transport';
  return 'transport';
}

async function callChamber(pick, messages, { maxTokens, temperature, timeoutMs }) {
  const url = pick.baseUrl.replace(/\/$/, '') + '/chat/completions';
  // Ultron P2-1: request_extra used to be spread LAST, so a chamber record
  // carrying `messages` could replace the exact bytes the guard cleared.
  // Reserved keys are stripped and the extras go first - the guarded fields
  // always win.
  const RESERVED = new Set(['model', 'messages', 'max_tokens', 'temperature', 'stream']);
  const extra = Object.fromEntries(
    Object.entries(pick.chamber.request_extra || {}).filter(([k]) => !RESERVED.has(k)),
  );
  const body = {
    ...extra,
    model: pick.model,
    messages,
    max_tokens: maxTokens,
    temperature,
    stream: false,
  };
  // `connection: close` keeps undici from holding a keepalive socket open past
  // the call, which on Windows makes a short-lived CLI process abort noisily at
  // exit instead of exiting cleanly.
  const headers = { 'content-type': 'application/json', connection: 'close' };
  if (pick.keyEnv) headers.authorization = `Bearer ${getKey(pick.keyEnv)}`;

  const ac = new AbortController();
  const timer = setTimeout(() => ac.abort(), timeoutMs);
  const t0 = Date.now();
  try {
    const res = await fetch(url, { method: 'POST', headers, body: JSON.stringify(body), signal: ac.signal });
    const ms = Date.now() - t0;
    const text = await res.text();
    if (!res.ok) {
      // The provider's own Retry-After beats any backoff we could guess.
      const retryAfter = Number(res.headers.get('retry-after'));
      return { ok: false, status: res.status, ms, error: text.slice(0, 300), retryAfter: Number.isFinite(retryAfter) ? retryAfter : null };
    }
    let json;
    try { json = JSON.parse(text); } catch { return { ok: false, status: res.status, ms, error: 'response was not JSON' }; }
    const choice = json?.choices?.[0];
    const content = choice?.message?.content ?? '';
    if (!String(content).trim()) {
      // Reasoning models (gpt-oss, the Nemotron reasoning variants) spend the
      // output budget on hidden reasoning tokens before they write a word. A
      // small max_tokens therefore returns HTTP 200 with an empty content
      // field - which is a CALLER bug, not a dead chamber, and must not be
      // reported as an outage or cooled down like one.
      const truncated = choice?.finish_reason === 'length' || Boolean(choice?.message?.reasoning || choice?.message?.reasoning_content);
      return {
        ok: false, status: res.status, ms,
        kind: truncated ? 'truncated' : null,
        error: truncated
          ? `empty content, finish_reason=${choice?.finish_reason} - the output cap (${maxTokens}) was consumed by reasoning tokens. Raise max_tokens for this model.`
          : 'empty completion',
      };
    }
    return {
      ok: true, ms, content: String(content),
      inTok: json?.usage?.prompt_tokens ?? null,
      outTok: json?.usage?.completion_tokens ?? null,
    };
  } catch (e) {
    return { ok: false, status: 0, ms: Date.now() - t0, error: `${e.name}: ${String(e.message).slice(0, 200)}` };
  } finally {
    clearTimeout(timer);
  }
}

/**
 * Fire the revolver.
 *
 * @param {object} o
 * @param {string} o.route      a route id from chambers.json
 * @param {string} o.workload   the workload id, for the ledger and the class claim
 * @param {string} o.prompt     the user-role payload
 * @param {string} [o.system]   the system-role payload (also guarded)
 * @param {'A'|'B'|'C'} [o.cls]
 * @param {string[]} [o.allow]  guard rule ids to downgrade to warnings (recorded)
 * @returns {Promise<{code:number, ...}>}
 */
export async function fire({
  route, workload = 'ad-hoc', prompt, system = null, cls = 'A',
  allow = [], maxTokens = null, temperature = 0.2, timeoutMs = 30000,
  dryRun = false, only = null, ignoreCooldown = false, maxPaceMs = 3000,
}) {
  const started = Date.now();

  // Ratification is enforced on every path that opens a socket.
  let cfg;
  try { cfg = loadChambers({ forFiring: true }); }
  catch (e) { return { code: EXIT.BAD_INPUT, error: e.message }; }

  // --- Gate 1: class ------------------------------------------------------
  // Normalise ONCE, here, so everything downstream - the gate, the ledger, the
  // returned object - agrees on the class that was actually enforced.
  cls = normalizeClass(cls);
  if (cls === 'C') {
    return { code: EXIT.BAD_INPUT, error: 'Class C means no LLM is needed. Write the script instead - it is the cheapest route in the catalog.' };
  }

  // --- Gate 2: the egress guard, on the literal outbound bytes ------------
  const payload = [system, prompt].filter(Boolean).join('\n\n');
  const verdict = guard.scan(payload, { allow, maxChars: cfg.policy?.max_payload_chars ?? 60000 });
  if (!verdict.ok) {
    ledger.append({ workload, route, chamber: null, outcome: 'blocked', ms: Date.now() - started, cls, findings: verdict.findings.map((f) => f.rule), warnings: verdict.warnings.map((w) => w.rule), allowed: verdict.allowed, refusedAllows: verdict.refusedAllows });
    return { code: EXIT.BLOCKED_GATE, error: 'egress guard blocked the payload', verdict };
  }

  const { picks, skipped, route: routeSpec } = select(cfg, route, { cls, only, ignoreCooldown });
  if (!picks.length) {
    ledger.append({ workload, route, chamber: null, outcome: 'no_chamber', ms: Date.now() - started, cls, warnings: verdict.warnings.map((w) => w.rule), allowed: verdict.allowed });
    return { code: EXIT.NO_CHAMBER, error: `no usable chamber for route '${route}' at class ${cls}`, skipped, verdict };
  }
  if (dryRun) return { code: EXIT.OK, dryRun: true, picks: picks.map((p) => p.ref), skipped, verdict };

  const messages = [];
  if (system) messages.push({ role: 'system', content: system });
  messages.push({ role: 'user', content: prompt });
  const cap = maxTokens || routeSpec.max_output_tokens || 1024;

  const attempts = [];
  const st = state.load();

  for (const pick of picks) {
    // Wait out the burst window rather than spending a 429 to discover it.
    // A wait longer than maxPaceMs means this chamber is genuinely saturated -
    // advance the cylinder instead of blocking the caller.
    const gap = paceFor(pick.chamber);
    const wait = Math.max(0, gap - (Date.now() - state.lastUsed(st, pick.chamberId)));
    if (wait > 0) {
      if (wait > maxPaceMs) {
        attempts.push({ chamber: pick.chamberId, model: pick.model, status: 0, kind: 'paced', ms: 0, error: `would need ${wait}ms to clear the burst window (cap ${maxPaceMs}ms)` });
        continue;
      }
      await sleep(wait);
    }
    state.recordAttempt(st, pick.chamberId);
    state.save(st);

    const r = await callChamber(pick, messages, { maxTokens: cap, temperature, timeoutMs });

    if (r.ok) {
      state.recordSuccess(st, pick.chamberId);
      state.save(st);
      const avoidedUsd = ledger.estimateAvoidedUsd(routeSpec.claude_equivalent, r.inTok, r.outTok);
      ledger.append({
        workload, route, cls, chamber: pick.chamberId, model: pick.model,
        outcome: 'ok', ms: r.ms, inTok: r.inTok, outTok: r.outTok,
        claudeEquivalent: routeSpec.claude_equivalent, avoidedUsd,
        fellThrough: attempts.length, warnings: verdict.warnings.map((w) => w.rule),
      });
      return {
        code: EXIT.OK, content: r.content, chamber: pick.chamberId, model: pick.model,
        ms: r.ms, inTok: r.inTok, outTok: r.outTok, avoidedUsd,
        attempts, skipped, verdict,
      };
    }

    const kind = r.kind || classifyError(r.status, r);
    const cool = r.retryAfter ?? cfg.policy?.cooldown_seconds?.[kind] ?? 60;
    state.recordFailure(st, pick.chamberId, kind, cool);
    state.save(st);
    attempts.push({ chamber: pick.chamberId, model: pick.model, status: r.status, kind, ms: r.ms, error: r.error });
    ledger.append({ workload, route, cls, chamber: pick.chamberId, model: pick.model, outcome: 'fail', kind, status: r.status, ms: r.ms, error: String(r.error || '').slice(0, 200), warnings: verdict.warnings.map((w) => w.rule), allowed: verdict.allowed });
  }

  ledger.append({ workload, route, cls, chamber: null, outcome: 'all_failed', ms: Date.now() - started, attempts: attempts.length, warnings: verdict.warnings.map((w) => w.rule), allowed: verdict.allowed });
  return { code: EXIT.ALL_FAILED, error: 'every eligible chamber failed', attempts, skipped, verdict };
}

export { guard, state, ledger };
