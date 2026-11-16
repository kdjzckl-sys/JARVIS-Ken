/**
 * Key resolution for modellab.
 *
 * This deliberately does NOT widen bin/revolver/lib/keys.mjs's ALLOWED_ENV.
 * That allowlist is an Ultron P1-3 control - it exists because loadKeys() once
 * built a 113-entry secret table for a component that needed nine, and
 * resolveBaseUrl could interpolate any of them into an outbound URL. Adding the
 * fleet's per-agent Gemini keys to it would widen the revolver's blast radius
 * to buy modellab a convenience. So modellab keeps its own list, over the same
 * files, and stays just as narrow.
 *
 * Nothing here logs, prints, or returns a key to anything but a caller putting
 * it straight into a request.
 */

import fs from 'node:fs';
import path from 'node:path';
import { keyFiles, REPO_ROOT } from '../../revolver/lib/keys.mjs';

/**
 * Exactly the provider keys the 16 Hermes profiles and the intent classifier
 * actually bind to. Adding a lane means adding its name here, on purpose.
 */
export const ALLOWED_ENV = new Set([
  'CEREBRAS_API_KEY', 'MISTRAL_API_KEY', 'NVIDIA_API_KEY', 'GROQ_API_KEY',
  // 2026-11-15, staged lane (catalog.json providers.openrouter). modellab's OWN OpenRouter key, not the
  // revolver's OPENROUTER_API_KEY: Kenneth runs two keys on one account so probe/bench burn shows up
  // separately and either key can be revoked alone. Two keys do NOT add free quota (per-account cap).
  'OPENROUTER_API_KEY_MODELLAB',
  'GOOGLE_API_KEY', 'GOOGLE_AI_STUDIO_KEY',
  'GOOGLE_API_KEY_MERCEDES', 'GOOGLE_API_KEY_FERRARI', 'GOOGLE_API_KEY_LAMBO',
  'GOOGLE_API_KEY_EXTRO', 'GOOGLE_API_KEY_FORD', 'GOOGLE_API_KEY_KENNY',
]);

function parseEnvFile(file) {
  const out = {};
  let raw;
  try { raw = fs.readFileSync(file, 'utf8'); } catch { return out; }
  for (const line of raw.split(/\r?\n/)) {
    const m = /^\s*(?:export\s+)?([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(.*)$/.exec(line);
    if (!m) continue;
    let v = m[2].trim();
    if ((v.startsWith('"') && v.endsWith('"')) || (v.startsWith("'") && v.endsWith("'"))) v = v.slice(1, -1);
    if (v && ALLOWED_ENV.has(m[1])) out[m[1]] = v;
  }
  return out;
}

let cache = null;

export function loadKeys({ refresh = false } = {}) {
  if (cache && !refresh) return cache;
  const merged = {};
  for (const f of keyFiles()) {
    for (const [k, v] of Object.entries(parseEnvFile(f))) {
      if (!(k in merged)) merged[k] = v;
    }
  }
  for (const [k, v] of Object.entries(process.env)) {
    if (v && ALLOWED_ENV.has(k) && !(k in merged)) merged[k] = v;
  }
  cache = merged;
  return merged;
}

export function getKey(name) {
  if (!name) return null;
  const v = loadKeys()[name];
  return v && String(v).trim() ? String(v).trim() : null;
}

/** Presence-only report. Never returns a value. */
export function keyReport(names) {
  const keys = loadKeys();
  return names.map((n) => ({
    env: n,
    present: Boolean(n && keys[n] && String(keys[n]).trim()),
    length: n && keys[n] ? String(keys[n]).trim().length : 0,
  }));
}

export { REPO_ROOT, keyFiles };
