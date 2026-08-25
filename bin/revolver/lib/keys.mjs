/**
 * Key resolution for the revolver.
 *
 * Order matters and is deliberate. A 2026-07-28 repo restore deleted every
 * gitignored file in the tree, including jarvis-voice/.env - and the keys
 * survived only because they also live OUTSIDE the repo in %LOCALAPPDATA%\hermes.
 * So the out-of-repo store is consulted first and treated as the source of
 * truth; the in-repo .env is a convenience copy that a restore may eat.
 *
 * Nothing here logs, prints, or returns a key value. Callers get a string they
 * put straight in an Authorization header, or null.
 */

import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const REPO_ROOT = path.resolve(fileURLToPath(new URL('../../..', import.meta.url)));

function localAppData() {
  return process.env.LOCALAPPDATA || path.join(process.env.USERPROFILE || '', 'AppData', 'Local');
}

/** Candidate env files, most authoritative first. */
export function keyFiles() {
  const lad = localAppData();
  return [
    path.join(lad, 'jarvis', 'revolver', 'keys.env'),  // revolver-owned, survives a restore
    path.join(lad, 'hermes', '.env'),                  // the fleet key store, survives a restore
    path.join(REPO_ROOT, 'jarvis-voice', '.env'),      // convenience copy, restore-fragile
  ];
}

function parseEnvFile(file) {
  const out = {};
  let raw;
  try {
    raw = fs.readFileSync(file, 'utf8');
  } catch {
    return out;
  }
  for (const line of raw.split(/\r?\n/)) {
    const m = /^\s*(?:export\s+)?([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(.*)$/.exec(line);
    if (!m) continue;
    let v = m[2].trim();
    if ((v.startsWith('"') && v.endsWith('"')) || (v.startsWith("'") && v.endsWith("'"))) v = v.slice(1, -1);
    if (v) out[m[1]] = v;
  }
  return out;
}

/**
 * The ONLY env names the revolver may hold in memory.
 *
 * Ultron P1-3 (2026-08-17): this used to merge every variable from the hermes
 * store, jarvis-voice/.env, and then the entire ambient process.env - a
 * 113-entry secret table on this box, for a component that needs nine. That
 * table was reachable by `resolveBaseUrl`'s templating, which turned a config
 * edit into a credential-exfiltration primitive (proven live against
 * JARVIS_HTTP_TOKEN and ELEVENLABS_API_KEY).
 *
 * Adding a chamber means adding its env name here AND to ALLOWED_ENV in
 * revolver.mjs. Two edits is the point: a new secret entering this process is
 * a deliberate act, not a side effect.
 */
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

let _cache = null;

/**
 * Merged key table: files first (authoritative), then process.env fills gaps.
 * Everything outside ALLOWED_ENV is dropped before it is ever stored.
 */
export function loadKeys({ refresh = false } = {}) {
  if (_cache && !refresh) return _cache;
  const merged = {};
  for (const f of keyFiles()) {
    for (const [k, v] of Object.entries(parseEnvFile(f))) {
      if (ALLOWED_ENV.has(k)) merged[k] = v;
    }
  }
  for (const [k, v] of Object.entries(process.env)) {
    if (v && ALLOWED_ENV.has(k) && !(k in merged)) merged[k] = v;
  }
  _cache = merged;
  return merged;
}

/** @returns {string|null} the key value, or null when absent/blank. */
export function getKey(name) {
  if (!name) return null;
  const v = loadKeys()[name];
  return v && String(v).trim() ? String(v).trim() : null;
}

/** Presence-only report. Never returns or prints a value. */
export function keyReport(names) {
  const keys = loadKeys();
  return names.map((n) => {
    const v = n ? keys[n] : null;
    return {
      env: n,
      present: Boolean(v && String(v).trim()),
      length: v ? String(v).trim().length : 0,
      source: n ? sourceOf(n) : 'n/a (no key required)',
    };
  });
}

function sourceOf(name) {
  for (const f of keyFiles()) {
    if (parseEnvFile(f)[name]) return f;
  }
  return process.env[name] ? 'process environment' : 'not found';
}

export { REPO_ROOT };
