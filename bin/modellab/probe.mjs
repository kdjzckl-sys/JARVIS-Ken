#!/usr/bin/env node
/**
 * Liveness probe - the cheapest and most load-bearing part of this layer.
 *
 * A capability score is worthless if the id it names 404s. On 2026-08-26 NVIDIA
 * EOL'd every id the fleet used and returned 410 Gone on eight seats; on
 * 2026-08-28 a Mistral id accepted connections and never answered, which read as
 * a 720s agent timeout rather than as a dead model. Both were discovered by a
 * human noticing an agent was quiet. This probe is how they get discovered in
 * 40 seconds instead.
 *
 * Two passes per provider:
 *   LIST  GET /models. Says which ids the provider still serves. Authoritative.
 *   CALL  one tiny completion per candidate, hard-timed. Says which of those ids
 *         will actually answer THIS key on THIS box - the listing and the
 *         entitlement are different facts, and only the second one dispatches.
 *
 *   node bin/modellab/probe.mjs                    # pins + discovered candidates
 *   node bin/modellab/probe.mjs --pins-only        # just prove the fleet is alive
 *   node bin/modellab/probe.mjs --provider nvidia
 *   node bin/modellab/probe.mjs --sync-pins        # refresh fleet.json from the profiles
 */

import fs from 'node:fs';
import path from 'node:path';
import { chat, listModels, PROVIDERS } from './lib/call.mjs';
import { REPO_ROOT } from './lib/keys.mjs';

const args = {};
for (let i = 2; i < process.argv.length; i++) {
  const a = process.argv[i];
  if (a.startsWith('--')) args[a.slice(2)] = (process.argv[i + 1] && !process.argv[i + 1].startsWith('--')) ? process.argv[++i] : true;
}

const LAB = path.join(REPO_ROOT, 'bin', 'modellab');
const OUT_DIR = path.join(REPO_ROOT, 'runtime', 'modellab');
const fleet = JSON.parse(fs.readFileSync(path.join(LAB, 'fleet.json'), 'utf8'));
const catalog = JSON.parse(fs.readFileSync(path.join(LAB, 'catalog.json'), 'utf8'));

/* ── read the real pins out of the Hermes profiles ─────────────────────────── */

function profileDir() {
  const lad = process.env.LOCALAPPDATA || path.join(process.env.USERPROFILE || '', 'AppData', 'Local');
  return path.join(lad, 'hermes', 'profiles');
}

/** Minimal reader for the `model:` block. Not a YAML parser - it does not need to be. */
function readPin(agent) {
  const f = path.join(profileDir(), agent, 'config.yaml');
  let raw;
  try { raw = fs.readFileSync(f, 'utf8'); } catch { return null; }
  const lines = raw.split(/\r?\n/);
  const start = lines.findIndex((l) => /^model:\s*$/.test(l));
  if (start < 0) return null;
  const pin = { file: f };
  for (let i = start + 1; i < lines.length; i++) {
    const l = lines[i];
    if (/^\S/.test(l) && !/^\s/.test(l)) break;           // dedent = block over
    const m = /^\s+(default|provider|base_url|api_key)\s*:\s*"?([^"#]*)"?\s*$/.exec(l);
    if (m) pin[m[1] === 'default' ? 'model' : m[1]] = m[2].trim();
  }
  if (!pin.model) return null;
  // `provider: custom` + a base_url is how the profiles express "OpenAI-shaped,
  // at this host". Resolve it to a known provider so the probe can key it.
  if (pin.provider === 'custom' && pin.base_url) {
    const hit = Object.entries(PROVIDERS).find(([, p]) => pin.base_url.startsWith(p.base));
    pin.provider = hit ? hit[0] : pin.provider;
  }
  const keyRef = /\$\{([A-Z0-9_]+)\}/.exec(pin.api_key || '');
  if (keyRef) pin.key_env = keyRef[1];
  return pin;
}

function syncPins() {
  let changed = 0;
  for (const [agent, seat] of Object.entries(fleet.seats)) {
    if (seat.engine !== 'hermes') continue;
    const pin = readPin(agent);
    const next = pin ? { provider: pin.provider, model: pin.model, key_env: pin.key_env || null } : null;
    if (JSON.stringify(seat.pinned) !== JSON.stringify(next)) { seat.pinned = next; changed++; }
  }
  fleet.updated = new Date().toISOString().slice(0, 10);
  fs.writeFileSync(path.join(LAB, 'fleet.json'), JSON.stringify(fleet, null, 2) + '\n');
  return changed;
}

/* ── the probe ─────────────────────────────────────────────────────────────── */

const PROBE = {
  system: 'Reply with exactly one word and nothing else.',
  prompt: 'What colour is a clear midday sky? One word.',
  maxTokens: 512,   // thinking models spend hidden tokens; too small a cap reads as `empty`
  timeoutMs: 45000, // longer than a healthy call, far shorter than the 720s a hang used to cost
};

async function probeOne(provider, model, keyEnv) {
  const r = await chat(provider, model, { ...PROBE, keyEnv });
  return {
    provider, model, key_env: keyEnv || PROVIDERS[provider]?.key || null,
    alive: r.ok,
    kind: r.ok ? 'ok' : r.kind,
    status: r.status ?? 0,
    ms: r.ms,
    sample: r.ok ? String(r.text).trim().slice(0, 60) : null,
    error: r.ok ? null : String(r.error || '').slice(0, 200),
  };
}

/** Candidate ids to try beyond the pins, chosen FROM the live listing, never guessed. */
function candidatesFrom(provider, ids) {
  const fams = catalog.providers[provider]?.candidate_patterns || [];
  const out = [];
  for (const pat of fams) {
    const re = new RegExp(pat, 'i');
    for (const id of ids) if (re.test(id) && !out.includes(id)) out.push(id);
  }
  const cap = Number(args.max || catalog.providers[provider]?.max_candidates || 6);
  return out.slice(0, cap);
}

async function main() {
  if (args['sync-pins']) {
    const n = syncPins();
    console.log(`fleet.json pins synced from the Hermes profiles - ${n} changed.`);
    if (!args.probe) return;
  }

  const wantProvider = args.provider || null;
  const pins = new Map(); // provider -> Set of "model|keyEnv"
  for (const [agent, seat] of Object.entries(fleet.seats)) {
    const p = seat.pinned;
    if (!p || !p.provider || !p.model) continue;
    if (wantProvider && p.provider !== wantProvider) continue;
    if (!pins.has(p.provider)) pins.set(p.provider, new Map());
    const k = `${p.model}|${p.key_env || ''}`;
    const seats = pins.get(p.provider).get(k) || [];
    seats.push(agent);
    pins.get(p.provider).set(k, seats);
  }

  // A single-provider probe MERGES into the previous report rather than
  // replacing it. Otherwise `--provider mistral` silently erases the evidence
  // that eight seats are dead on NVIDIA, and the next reader concludes the
  // fleet is healthy because the file says so.
  // A NARROWER probe merges into the previous report rather than replacing it.
  // Two ways to get this wrong, both found by getting it wrong:
  //   --provider mistral   would erase the evidence that eight seats are dead
  //                        on NVIDIA, and the next reader concludes the fleet
  //                        is healthy because the file says so.
  //   --pins-only          (the weekly cron) would erase every candidate, and
  //                        bench.mjs's default roster reads candidates - so the
  //                        alarm would quietly disarm the thing it alarms for.
  const outFile = path.join(OUT_DIR, 'liveness.json');
  let report = { probed_at: new Date().toISOString(), providers: {}, pins: [], candidates: [] };
  const narrowing = Boolean(wantProvider || args['pins-only']);
  if (narrowing && fs.existsSync(outFile)) {
    const prev = JSON.parse(fs.readFileSync(outFile, 'utf8'));
    // Carry a row forward ONLY if this run did not re-probe it. Pins are
    // re-probed for every provider the run touches - so a --pins-only run with
    // no --provider re-probes ALL of them and must carry NONE. The first
    // version filtered on wantProvider alone, which made `keep` the identity
    // function on exactly the weekly-cron path: it appended the fresh pins to
    // the stale ones instead of replacing them. On 2026-08-30 that reported
    // "9 pins probed, 2 dead, 11 seats affected" and named eight seats that had
    // just been repinned to live models - every printed PIN line said ALIVE -
    // and wrote a false dead-pin alarm into inbox.md. A monitor that cries wolf
    // gets ignored, which is the failure it exists to prevent.
    const untouched = (r) => Boolean(wantProvider) && r.provider !== wantProvider;
    report = {
      probed_at: new Date().toISOString(),
      previous_probed_at: prev.probed_at,
      providers: prev.providers || {},
      pins: (prev.pins || []).filter(untouched),
      // Candidates are not probed at all on a --pins-only run, so those carry
      // forward; on a provider-narrowed full run that provider's candidates ARE
      // re-probed and must not be duplicated. Carried rows are stamped so
      // nobody mistakes them for fresh.
      candidates: (prev.candidates || [])
        .filter((r) => untouched(r) || Boolean(args['pins-only']))
        .map((r) => ({ ...r, stale_as_of: prev.probed_at })),
    };
  }

  const providerIds = wantProvider ? [wantProvider] : Object.keys(PROVIDERS);
  for (const provider of providerIds) {
    process.stdout.write(`\n── ${provider} ──\n`);
    const keyEnv = catalog.providers[provider]?.list_key_env || null;
    const list = await listModels(provider, { keyEnv });
    report.providers[provider] = list.ok
      ? { ok: true, count: list.ids.length, ms: list.ms, ids: list.ids }
      : { ok: false, kind: list.kind, status: list.status ?? 0, ms: list.ms, error: String(list.error || '').slice(0, 200) };
    console.log(list.ok ? `  catalog: ${list.ids.length} ids served (${list.ms}ms)` : `  catalog: UNREADABLE - ${list.kind} ${list.status ?? ''} ${String(list.error || '').slice(0, 120)}`);

    // 1. the pins - does the fleet's current wiring answer at all
    for (const [k, seats] of (pins.get(provider) || new Map())) {
      const [model, ke] = k.split('|');
      const r = await probeOne(provider, model, ke || keyEnv);
      r.seats = seats;
      r.listed = list.ok ? list.ids.includes(model) : null;
      report.pins.push(r);
      const mark = r.alive ? 'ALIVE' : r.kind.toUpperCase();
      console.log(`  PIN  ${mark.padEnd(14)} ${model.padEnd(34)} ${String(r.ms).padStart(6)}ms  ${seats.join(', ')}`);
      if (!r.alive) console.log(`       ${r.status} ${r.error}`);
    }

    // 2. the candidates - what could replace a dead pin, drawn from the listing
    if (!args['pins-only'] && list.ok) {
      for (const model of candidatesFrom(provider, list.ids)) {
        if ((pins.get(provider) || new Map()).has(`${model}|${keyEnv || ''}`)) continue;
        const r = await probeOne(provider, model, keyEnv);
        report.candidates.push(r);
        console.log(`  CAND ${(r.alive ? 'ALIVE' : r.kind.toUpperCase()).padEnd(14)} ${model.padEnd(34)} ${String(r.ms).padStart(6)}ms`);
        if (!r.alive) console.log(`       ${r.status} ${String(r.error).slice(0, 120)}`);
      }
    }
  }

  fs.mkdirSync(OUT_DIR, { recursive: true });
  const out = outFile;
  fs.writeFileSync(out, JSON.stringify(report, null, 2) + '\n');

  // A 429 means WAIT, not REPIN (call.mjs keeps the two apart for exactly this).
  // Counting it as dead raised a false P0 on 2026-11-03: three Mistral pins were
  // rate-limited mid-sweep and inbox.md was told eight seats had no model.
  const waiting = report.pins.filter((p) => !p.alive && p.kind === 'rate_limited');
  const dead = report.pins.filter((p) => !p.alive && p.kind !== 'rate_limited');
  const deadSeats = [...new Set(dead.flatMap((p) => p.seats))];
  console.log(`\n${report.pins.length} pins probed, ${dead.length} dead, ${waiting.length} rate-limited, ${deadSeats.length} seats affected.`);
  if (deadSeats.length) console.log(`DEAD SEATS: ${deadSeats.join(', ')}`);
  if (waiting.length) console.log(`RATE-LIMITED (wait, not dead): ${[...new Set(waiting.flatMap((p) => p.seats))].join(', ')}`);
  console.log(`Written: ${path.relative(REPO_ROOT, out)}`);
  process.exitCode = dead.length ? 3 : 0;
}

main().catch((e) => { console.error(e); process.exit(1); });
