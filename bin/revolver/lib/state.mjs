/**
 * Chamber health + quota state.
 *
 * One JSON file, written atomically (temp file in the same directory, then
 * rename) so a concurrent reader can never observe a partial write - the same
 * discipline routing/apply.ps1 uses, for the same reason.
 *
 * Written UTF-8 with NO BOM. A BOM here would break every Node-side JSON reader
 * that touches it; that is the deals.json incident and it is not reintroduced.
 *
 * What it tracks per chamber:
 *   calls     - sliding timestamps, trimmed to the last 24h, for rpm/rpd math
 *   cooldown  - epoch ms until which the chamber is skipped, and why
 *   fails     - consecutive failures, reset on any success
 *   lastUsed  - drives round-robin rotation inside a tier
 */

import fs from 'node:fs';
import path from 'node:path';
import { REPO_ROOT } from './keys.mjs';

export const STATE_DIR = path.join(REPO_ROOT, 'runtime', 'revolver');
export const STATE_FILE = path.join(STATE_DIR, 'state.json');

const DAY_MS = 24 * 60 * 60 * 1000;
const MIN_MS = 60 * 1000;

function emptyState() {
  return { version: 1, chambers: {} };
}

/**
 * Ultron P3-1: this used to swallow every error and return an empty state, so a
 * truncated state.json silently forgot every cooldown and the whole 24h quota
 * window - a chamber parked for 86400s after a `misconfigured` failure came
 * straight back. "File is absent" and "file is corrupt" are different facts.
 * The same distinction readDecisions() learned in network.ts on 2026-08-02.
 */
export function load() {
  let raw;
  try {
    raw = fs.readFileSync(STATE_FILE, 'utf8').replace(/^﻿/, '');
  } catch (e) {
    if (e.code === 'ENOENT') return emptyState();   // first run - genuinely empty
    throw new Error(`revolver state file is unreadable (${e.code}): ${STATE_FILE}`);
  }
  if (!raw.trim()) return emptyState();
  let s;
  try { s = JSON.parse(raw); }
  catch { throw new Error(`revolver state file is present but unparseable - refusing to run with no quota or cooldown memory: ${STATE_FILE}`); }
  if (!s || typeof s !== 'object' || !s.chambers) {
    throw new Error(`revolver state file has the wrong shape - refusing to silently reset it: ${STATE_FILE}`);
  }
  return s;
}

export function save(state) {
  fs.mkdirSync(STATE_DIR, { recursive: true });
  const tmp = path.join(STATE_DIR, `.state.${process.pid}.${Date.now()}.tmp`);
  fs.writeFileSync(tmp, JSON.stringify(state, null, 2), { encoding: 'utf8' });
  fs.renameSync(tmp, STATE_FILE);
}

function entry(state, id) {
  if (!state.chambers[id]) state.chambers[id] = { calls: [], cooldownUntil: 0, cooldownReason: null, fails: 0, lastUsed: 0, totals: { ok: 0, fail: 0 } };
  return state.chambers[id];
}

/** Drop call timestamps older than 24h so the file cannot grow without bound. */
function trim(e, now) {
  e.calls = (e.calls || []).filter((t) => now - t < DAY_MS);
  return e;
}

/**
 * @returns {{available: boolean, reason: string|null, usedMinute: number, usedDay: number}}
 */
export function availability(state, id, limits, now = Date.now(), { ignoreCooldown = false } = {}) {
  const e = trim(entry(state, id), now);
  const usedMinute = e.calls.filter((t) => now - t < MIN_MS).length;
  const usedDay = e.calls.length;

  // Cooldown is right for production - a failing chamber should step aside. It
  // is wrong for a sweep (eval, doctor), where one early failure would silently
  // skip every remaining task for that chamber and read as "not evaluated"
  // rather than as the failure it is. Quota is never ignored: that is the
  // provider's real ceiling, not our backoff policy.
  if (!ignoreCooldown && e.cooldownUntil > now) {
    const secs = Math.ceil((e.cooldownUntil - now) / 1000);
    return { available: false, reason: `cooling down ${secs}s (${e.cooldownReason || 'unknown'})`, usedMinute, usedDay };
  }
  if (limits?.rpm && usedMinute >= limits.rpm) {
    return { available: false, reason: `rpm quota spent (${usedMinute}/${limits.rpm})`, usedMinute, usedDay };
  }
  if (limits?.rpd && usedDay >= limits.rpd) {
    return { available: false, reason: `rpd quota spent (${usedDay}/${limits.rpd})`, usedMinute, usedDay };
  }
  return { available: true, reason: null, usedMinute, usedDay };
}

export function recordAttempt(state, id, now = Date.now()) {
  const e = trim(entry(state, id), now);
  e.calls.push(now);
  e.lastUsed = now;
  return state;
}

export function recordSuccess(state, id, now = Date.now()) {
  const e = entry(state, id);
  e.fails = 0;
  e.cooldownUntil = 0;
  e.cooldownReason = null;
  e.totals.ok = (e.totals.ok || 0) + 1;
  e.lastUsed = now;
  return state;
}

/**
 * @param {'rate_limited'|'transport'|'misconfigured'} kind
 */
export function recordFailure(state, id, kind, cooldownSeconds, now = Date.now()) {
  const e = entry(state, id);
  e.fails = (e.fails || 0) + 1;
  e.totals.fail = (e.totals.fail || 0) + 1;
  // Back off harder the longer a chamber keeps failing, capped at an hour.
  const backoff = Math.min(cooldownSeconds * Math.max(1, e.fails), 3600);
  e.cooldownUntil = now + backoff * 1000;
  e.cooldownReason = kind;
  return state;
}

export function lastUsed(state, id) {
  return state.chambers[id]?.lastUsed || 0;
}

export function clearCooldown(state, id) {
  const e = entry(state, id);
  e.cooldownUntil = 0;
  e.cooldownReason = null;
  e.fails = 0;
  return state;
}
