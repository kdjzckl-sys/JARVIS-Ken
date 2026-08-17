/**
 * accounts.mjs — the account registry + credential loader.
 *
 * SOURCE OF TRUTH: config/calendar-accounts.json in the repo root. It holds
 * NO secrets — only account ids, provider, address, timezone, and the path to
 * the credential dir. Refresh tokens live outside the repo (default
 * %LOCALAPPDATA%\jarvis\calendar-mcp\<account>\token.json), same pattern as the
 * Gmail multi-inbox seam.
 *
 * ICS feed URLs count as secrets (an .ics subscription URL is a capability URL —
 * anyone holding it can read the calendar), so the config stores the NAME of an
 * env var, never the URL itself.
 */

import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const HERE = path.dirname(fileURLToPath(import.meta.url));
const DEFAULT_CONFIG = path.resolve(HERE, "..", "..", "config", "calendar-accounts.json");

/** Expand %VAR% (Windows) and $VAR / ${VAR} (POSIX) in a path string. */
export function expandEnvPath(p) {
  if (!p) return p;
  return String(p)
    .replace(/%([^%]+)%/g, (_, v) => process.env[v] ?? `%${v}%`)
    .replace(/\$\{([^}]+)\}/g, (_, v) => process.env[v] ?? `\${${v}}`);
}

let _config = null;

export function loadConfig({ force = false } = {}) {
  if (_config && !force) return _config;
  const file = process.env.CALENDAR_ACCOUNTS_CONFIG || DEFAULT_CONFIG;
  let raw;
  try {
    raw = fs.readFileSync(file, "utf8").replace(/^﻿/, ""); // BOM-safe
  } catch (e) {
    _config = { file, error: `Cannot read ${file}: ${e.message}`, accounts: {}, defaults: {} };
    return _config;
  }
  let json;
  try {
    json = JSON.parse(raw);
  } catch (e) {
    _config = { file, error: `Invalid JSON in ${file}: ${e.message}`, accounts: {}, defaults: {} };
    return _config;
  }

  const defaults = json.defaults ?? {};
  const accounts = {};
  for (const [id, a] of Object.entries(json.accounts ?? {})) {
    if (id.startsWith("_")) continue;
    accounts[id] = {
      id,
      provider: String(a.provider ?? "").toLowerCase(),
      address: a.address ?? null,
      label: a.label ?? id,
      enabled: a.enabled !== false,
      writable: a.writable === true,
      timezone: a.timezone ?? defaults.timezone ?? "UTC",
      calendars: Array.isArray(a.calendars) && a.calendars.length ? a.calendars : ["primary"],
      creds_dir: a.creds_dir ? expandEnvPath(a.creds_dir) : null,
      url_env: a.url_env ?? null,
      purposes: a.purposes ?? [],
      note: a.note ?? null,
    };
  }
  _config = { file, defaults, accounts, rules: json.rules ?? {}, error: null };
  return _config;
}

export function allAccounts() {
  return Object.values(loadConfig().accounts);
}

/** Resolve a list of account ids (or undefined = every enabled account). */
export function resolveAccounts(ids) {
  const cfg = loadConfig();
  if (!ids || ids.length === 0) return Object.values(cfg.accounts).filter((a) => a.enabled);
  const out = [];
  for (const id of ids) {
    const a = cfg.accounts[id];
    if (!a) throw new Error(`Unknown account "${id}". Known: ${Object.keys(cfg.accounts).join(", ") || "(none configured)"}`);
    out.push(a);
  }
  return out;
}

/**
 * Read an account's stored credential blob.
 * Shape (written by get-token.mjs):
 *   google:    { provider, client_id, client_secret, refresh_token, scopes, obtained }
 *   microsoft: { provider, client_id, tenant, refresh_token, scopes, obtained }
 */
export function readCreds(account) {
  if (!account.creds_dir) return { ok: false, error: `Account "${account.id}" has no creds_dir configured.` };
  const file = path.join(account.creds_dir, "token.json");
  try {
    const json = JSON.parse(fs.readFileSync(file, "utf8").replace(/^﻿/, ""));
    if (!json.refresh_token) return { ok: false, error: `No refresh_token in ${file}. Re-run get-token.mjs for "${account.id}".` };
    return { ok: true, creds: json, file };
  } catch (e) {
    if (e.code === "ENOENT") {
      // `missing` separates "never connected" from "connected and now broken".
      // Both are unauthorized, but only the second is an incident: a revoked or
      // corrupt token means a calendar Kenneth BELIEVES is being read isn't.
      return {
        ok: false,
        missing: true,
        error: `Not authorized yet — no token at ${file}. Run: node get-token.mjs ${account.provider} ${account.id}`,
      };
    }
    return { ok: false, error: `Cannot read credentials for "${account.id}": ${e.message}` };
  }
}

export function writeCreds(credsDir, blob) {
  fs.mkdirSync(credsDir, { recursive: true });
  const file = path.join(credsDir, "token.json");
  fs.writeFileSync(file, JSON.stringify(blob, null, 2), { encoding: "utf8", mode: 0o600 });
  return file;
}

/** Auth status for calendar_accounts — never leaks token material. */
export function authStatus(account) {
  if (account.provider === "ics") {
    const url = account.url_env ? process.env[account.url_env] : null;
    return url
      ? { authorized: true, via: `env:${account.url_env}` }
      : {
          authorized: false,
          never_authorized: true,
          why: `Set the feed URL: setx ${account.url_env ?? "CAL_ICS_<NAME>"} "<https://…ics>"`,
        };
  }
  const r = readCreds(account);
  return r.ok
    ? { authorized: true, via: r.file, obtained: r.creds.obtained ?? null, scopes: r.creds.scopes ?? null }
    : { authorized: false, never_authorized: r.missing === true, why: r.error };
}

/** Writes are double-gated: the global env flag AND the per-account writable bit. */
export function writeGate(account) {
  // Most specific reason first, so the refusal message is accurate whether or
  // not the global flag happens to be set.
  if (account.provider === "ics") {
    return { allowed: false, reason: `Account "${account.id}" is an ICS feed — read-only by protocol, no flag can change that.` };
  }
  if (!account.writable) {
    return { allowed: false, reason: `Account "${account.id}" is writable:false in config/calendar-accounts.json.` };
  }
  if (process.env.CALENDAR_ALLOW_WRITE !== "1") {
    return { allowed: false, reason: "CALENDAR_ALLOW_WRITE is not set to 1 — server is in dry-run mode." };
  }
  return { allowed: true, reason: null };
}
