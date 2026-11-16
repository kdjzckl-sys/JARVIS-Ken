#!/usr/bin/env node
/**
 * Check the two OpenRouter keys: present, different from each other, and accepted by OpenRouter.
 *
 *   node bin/revolver/openrouter-keys.mjs
 *
 * Slots (both in %LOCALAPPDATA%\jarvis\revolver\keys.env):
 *   OPENROUTER_API_KEY           the revolver's, read through bin/revolver/lib/keys.mjs
 *   OPENROUTER_API_KEY_MODELLAB  modellab's, read through bin/modellab/lib/keys.mjs
 * Each slot is resolved by its OWN component's loader, so this checks exactly what that
 * component will see. Neither allowlist holds the other's name.
 *
 * Prints label, credit limit, usage and free-tier flag from OpenRouter's key endpoint. NEVER
 * prints a key, a prefix, or a length. This is a key check, not a model-liveness check:
 * `node bin/modellab/probe.mjs` is what says whether a model id answers.
 *
 * Exit: 0 both OK | 1 a key missing or the same key in both slots | 2 a key rejected or unreachable.
 */
import { createHash } from 'node:crypto';
import * as revolverKeys from './lib/keys.mjs';
import * as modellabKeys from '../modellab/lib/keys.mjs';

const SLOTS = [
  { env: 'OPENROUTER_API_KEY', owner: 'revolver', get: () => revolverKeys.getKey('OPENROUTER_API_KEY') },
  { env: 'OPENROUTER_API_KEY_MODELLAB', owner: 'modellab', get: () => modellabKeys.getKey('OPENROUTER_API_KEY_MODELLAB') },
];
const ENDPOINTS = ['https://openrouter.ai/api/v1/key', 'https://openrouter.ai/api/v1/auth/key'];

async function keyInfo(key) {
  let last = null;
  for (const url of ENDPOINTS) {
    let res;
    try {
      res = await fetch(url, {
        headers: { Authorization: `Bearer ${key}` },
        redirect: 'error',
        signal: AbortSignal.timeout(15000),
      });
    } catch (e) {
      last = { ok: false, why: `unreachable (${e.name})` };
      continue;
    }
    if (res.status === 404) { last = { ok: false, why: 'HTTP 404' }; continue; }
    if (!res.ok) return { ok: false, why: `HTTP ${res.status}` };
    let body;
    try { body = await res.json(); } catch { return { ok: false, why: 'response was not JSON' }; }
    const d = body && body.data ? body.data : {};
    return {
      ok: true,
      label: typeof d.label === 'string' ? d.label.slice(0, 40) : '?',
      limit: d.limit ?? 'none',
      usage: d.usage ?? '?',
      free_tier: d.is_free_tier ?? '?',
    };
  }
  return last || { ok: false, why: 'no endpoint answered' };
}

const keys = SLOTS.map((s) => ({ ...s, key: s.get() }));
let code = 0;
for (const s of keys) if (!s.key) { console.log(`MISSING  ${s.env} (${s.owner})`); code = 1; }

const digests = keys.filter((s) => s.key).map((s) => createHash('sha256').update(s.key).digest('hex'));
if (digests.length === 2 && digests[0] === digests[1]) {
  console.log('SAME KEY in both slots. Create a second key at openrouter.ai/settings/keys; one key in two slots buys nothing.');
  code = 1;
}

for (const s of keys) {
  if (!s.key) continue;
  const r = await keyInfo(s.key);
  if (r.ok) console.log(`OK       ${s.env} (${s.owner})  label=${r.label}  limit=${r.limit}  usage=${r.usage}  free_tier=${r.free_tier}`);
  else { console.log(`REJECTED ${s.env} (${s.owner})  ${r.why}`); if (code === 0) code = 2; }
}
if (code === 0) console.log('Both keys OK. Same account = one shared free quota; the split is for tracking and revocation.');
process.exit(code);
