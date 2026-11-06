// Nap Time Network poster: shared plumbing. Zero dependencies, Node ESM.
// Safety model: DRY-RUN default, creds only from %LOCALAPPDATA%\jarvis\ai-baby-reels\secrets.env,
// realpath allowlist, PAUSE kill files, per-platform daily cap, shared banned-term scan.
import fs from "node:fs";
import fsp from "node:fs/promises";
import path from "node:path";
import crypto from "node:crypto";
import os from "node:os";
import { fileURLToPath } from "node:url";

const HERE = path.dirname(fileURLToPath(import.meta.url));
export const DEFAULT_ROOT = path.resolve(HERE, "..", "..");
export const ROOT = path.resolve(process.env.NAPTIME_ROOT || DEFAULT_ROOT);
export const POSTER_DIR = HERE;
export const PLATFORMS = ["youtube", "instagram", "facebook", "tiktok"];
export const TZ = "America/New_York";
export const DAILY_CAP = Number(process.env.NAPTIME_DAILY_CAP || 2); // STRATEGY s5: 2 posts/day/platform
export const BACKOFF_MIN = [5, 20, 60];
export const MAX_ATTEMPTS = 3;
export const MAX_BYTES = 100 * 1024 * 1024;

// ---------- secrets (names only ever leave this module via has()) ----------
// Everything the poster must trust (secrets, live switches, idempotency ledger) lives OUTSIDE the repo tree,
// where a spec/manifest/log edit (or the auto-commit hook) cannot reach it.
const LOCAL_DIR = path.join(process.env.LOCALAPPDATA || path.join(os.homedir(), "AppData", "Local"), "jarvis", "ai-baby-reels");
const SECRETS_FILE = path.join(LOCAL_DIR, "secrets.env");
export const LEDGER_FILE = path.join(LOCAL_DIR, "poster-state.jsonl");
let _secrets = null;
export function loadSecrets() {
  if (_secrets) return _secrets;
  _secrets = {};
  try {
    for (const line of fs.readFileSync(SECRETS_FILE, "utf8").split(/\r?\n/)) {
      const m = line.match(/^\s*([A-Z0-9_]+)\s*=\s*(.*?)\s*$/);
      if (!m || line.trim().startsWith("#")) continue;
      _secrets[m[1]] = m[2].replace(/^(['"])(.*)\1$/, "$2");
    }
  } catch { /* absent file is fine in dry-run */ }
  return _secrets;
}
export const secret = (k) => (loadSecrets()[k] ?? "");
export const has = (k) => Boolean(secret(k));
export const secretsFilePath = () => SECRETS_FILE;
/** Live switches are read from secrets.env ONLY (Ultron P2). Process env, argv and manifests can never throw them. */
export function flag(k) { return secret(k) === "1"; }
export function platformLive(p) {
  return flag("NAPTIME_ALLOW_POST") && flag(`NAPTIME_ENABLE_${p.toUpperCase()}`);
}
/** Posting route, from secrets.env only. "upload-post" (Kenneth's pick B) is the default; "direct" revives the dormant YT/IG/FB adapters. */
export function route() { return secret("NAPTIME_ROUTE") === "direct" ? "direct" : "upload-post"; }

// ---------- idempotency ledger (append-only JSONL in %LOCALAPPDATA%, not the repo) ----------
export function readLedger() {
  try { return fs.readFileSync(LEDGER_FILE, "utf8").split(/\r?\n/).filter(Boolean).map((l) => { try { return JSON.parse(l); } catch { return null; } }).filter(Boolean); } catch { return []; }
}
export async function ledgerAdd(ev, now = new Date()) {
  await fsp.mkdir(path.dirname(LEDGER_FILE), { recursive: true });
  await fsp.appendFile(LEDGER_FILE, redact({ ts: now.toISOString(), ...ev }) + "\n", "utf8");
}

// ---------- approval binding (Ultron P1) ----------
/** Fields that legitimately change after approval (lifecycle bookkeeping). Everything else is hashed. */
const SPEC_HASH_EXCLUDE = new Set(["status", "status_history", "updated_at"]);
const canon = (v) => Array.isArray(v) ? v.map(canon) : v && typeof v === "object" ? Object.fromEntries(Object.keys(v).sort().map((k) => [k, canon(v[k])])) : v;
/** sha256 of the canonical spec minus lifecycle fields and the stored approval hash itself. */
export function specHash(spec) {
  const o = {};
  for (const k of Object.keys(spec)) if (!SPEC_HASH_EXCLUDE.has(k)) o[k] = spec[k];
  if (o.compliance) { o.compliance = { ...o.compliance }; delete o.compliance.approved_spec_sha256; }
  return crypto.createHash("sha256").update(JSON.stringify(canon(o))).digest("hex");
}

// ---------- redaction ----------
export function redact(s) {
  let out = typeof s === "string" ? s : JSON.stringify(s);
  for (const v of Object.values(loadSecrets())) if (v && v.length >= 6) out = out.split(v).join("***");
  out = out.replace(/(Bearer|OAuth|Apikey)\s+[A-Za-z0-9._~+\/=-]{8,}/g, "$1 ***");
  out = out.replace(/((?:access_token|refresh_token|client_secret|token|key)["']?\s*[=:]\s*["']?)[A-Za-z0-9._~+\/=-]{8,}/gi, "$1***");
  out = out.replace(/(upload_id=)[^&"'\s]+/g, "$1***");
  return out;
}

// ---------- ET time ----------
export function etParts(d) {
  const f = new Intl.DateTimeFormat("en-CA", { timeZone: TZ, hourCycle: "h23", year: "numeric", month: "2-digit", day: "2-digit", hour: "2-digit", minute: "2-digit", second: "2-digit" });
  const o = Object.fromEntries(f.formatToParts(d).map((p) => [p.type, p.value]));
  return { date: `${o.year}-${o.month}-${o.day}`, time: `${o.hour}:${o.minute}`, hms: `${o.hour}:${o.minute}:${o.second}` };
}
export const etDate = (d) => etParts(d).date;
export function etIso(d) { // ISO with explicit ET offset
  const p = etParts(d);
  const utc = Date.parse(`${p.date}T${p.hms}Z`);
  const off = Math.round((utc - Math.floor(d.getTime() / 1000) * 1000) / 60000);
  const sign = off <= 0 ? "-" : "+";
  const a = Math.abs(off);
  return `${p.date}T${p.hms}${sign}${String(Math.floor(a / 60)).padStart(2, "0")}:${String(a % 60).padStart(2, "0")}`;
}

// ---------- fs helpers ----------
export async function atomicWriteJson(file, obj) {
  const tmp = `${file}.${process.pid}.tmp`;
  await fsp.writeFile(tmp, JSON.stringify(obj, null, 2) + "\n", "utf8");
  await fsp.rename(tmp, file);
}
const lower = (s) => (process.platform === "win32" ? s.toLowerCase() : s);
export function isInside(child, parent) {
  const c = lower(child), p = lower(parent);
  return c === p || c.startsWith(p.endsWith(path.sep) ? p : p + path.sep);
}
/** Resolve a manifest-supplied path against ROOT; must realpath inside one of the allowed dirs. */
export async function safeResolve(rel, allowedSubdirs, { exts } = {}) {
  if (!rel || typeof rel !== "string") throw new Error("path missing");
  if (path.isAbsolute(rel) || /^[a-zA-Z]:/.test(rel)) throw new Error(`absolute path refused: ${rel}`);
  let abs;
  try { abs = await fsp.realpath(path.resolve(ROOT, rel)); } catch { throw new Error(`file not found: ${rel}`); }
  const roots = [];
  for (const d of allowedSubdirs) { try { roots.push(await fsp.realpath(path.join(ROOT, d))); } catch { /* missing root matches nothing */ } }
  if (!roots.some((r) => isInside(abs, r))) throw new Error(`refused: ${rel} resolves outside allowed dirs [${allowedSubdirs.join(", ")}]`);
  if (exts && !exts.includes(path.extname(abs).toLowerCase())) throw new Error(`refused extension: ${path.extname(abs)}`);
  const st = await fsp.stat(abs);
  if (!st.isFile() || st.size === 0) throw new Error(`not a non-empty file: ${rel}`);
  return { abs, size: st.size };
}
export function sha256File(abs) {
  return new Promise((res, rej) => {
    const h = crypto.createHash("sha256");
    fs.createReadStream(abs).on("data", (c) => h.update(c)).on("end", () => res(h.digest("hex"))).on("error", rej);
  });
}
export async function looksLikeMp4(abs) {
  const fh = await fsp.open(abs, "r");
  try { const b = Buffer.alloc(12); await fh.read(b, 0, 12, 0); return b.slice(4, 8).toString("latin1") === "ftyp"; } finally { await fh.close(); }
}

// ---------- logging ----------
export async function log(entry, now = new Date()) {
  const line = redact({ ts: etIso(now), ...entry });
  try {
    const dir = path.join(ROOT, "logs");
    await fsp.mkdir(dir, { recursive: true });
    await fsp.appendFile(path.join(dir, `distribution-${etDate(now)}.log`), line + "\n", "utf8");
  } catch { /* logging must never break posting */ }
  if (process.env.NAPTIME_QUIET !== "1") console.error(line);
}

// ---------- kill switches ----------
export const pausedGlobal = () => fs.existsSync(path.join(ROOT, "queue", "PAUSE"));
export const pausedPlatform = (p) => fs.existsSync(path.join(ROOT, "queue", `PAUSE.${p}`));

// ---------- banned-term scan (queue.md s6; extend via banned.txt, never shrink) ----------
export const BANNED_BASE = ["kids", "for kids", "nursery", "baby song", "toddler songs", "cocomelon", "real baby", "newborn", "hurt", "crying", "danger", "rescue", "drown", "falls off", "bath", "naked", "beer", "wine", "vodka", "gun"];
export function bannedTerms() {
  let extra = [];
  try { extra = fs.readFileSync(path.join(POSTER_DIR, "banned.txt"), "utf8").split(/\r?\n/).map((s) => s.trim().toLowerCase()).filter((s) => s && !s.startsWith("#")); } catch { /* none */ }
  return [...new Set([...BANNED_BASE, ...extra])];
}
/** Word-boundary match on prose, substring match on hashtag tokens. Stricter than nothing, avoids "begun"/"swine". */
export function bannedHits(texts) {
  const terms = bannedTerms();
  const hits = new Set();
  for (const t of texts) {
    const s = String(t ?? "").toLowerCase();
    for (const term of terms) {
      const esc = term.replace(/[.*+?^${}()|[\]\\]/g, "\\$&").replace(/ /g, "[\\s_-]+");
      if (new RegExp(`(^|[^a-z0-9])${esc}(s|ed|ing)?([^a-z0-9]|$)`).test(s)) hits.add(term);
    }
    for (const tag of s.match(/#[a-z0-9_]+/g) || []) for (const term of terms) if (!term.includes(" ") && tag.slice(1).includes(term)) hits.add(`${term} (in ${tag})`);
  }
  return [...hits];
}

// ---------- HTTP (single choke point; dry-run records instead of sending) ----------
const sleepReal = (ms) => new Promise((r) => setTimeout(r, ms));
export function makeCtx({ dry, now, reelId, platform }) {
  const planned = [];
  const ctx = {
    dry, reelId, platform, planned, now,
    sleep: (ms) => (dry ? Promise.resolve() : sleepReal(ms)),
    /** req: {label, method, url, headers, body}; body may be string|object(json)|URLSearchParams-able {form:{}}|{binary:Buffer}|{file:{path,bytes,note}} */
    async http(req, { fake } = {}) {
      const headers = { ...(req.headers || {}) };
      let body;
      if (req.form) { body = new URLSearchParams(Object.entries(req.form).filter(([, v]) => v !== undefined && v !== null && v !== "").map(([k, v]) => [k, String(v)])); headers["Content-Type"] = "application/x-www-form-urlencoded"; }
      else if (req.json) { body = JSON.stringify(req.json); headers["Content-Type"] ||= "application/json; charset=UTF-8"; }
      else if (req.binary) body = req.binary;
      else if (req.multipart && !dry) { // {fields:{k:v}, file:{field, path, filename, type, size}}; dry-run never reads the file
        const fd = new FormData();
        for (const [k, v] of Object.entries(req.multipart.fields)) if (v !== undefined && v !== null && v !== "") fd.append(k, String(v));
        const f = req.multipart.file;
        if (f) fd.append(f.field, new Blob([await fsp.readFile(f.path)], { type: f.type }), f.filename);
        body = fd; // fetch sets the multipart boundary itself
      }
      if (dry) {
        planned.push({
          label: req.label, method: req.method, url: redact(req.url),
          headers: Object.fromEntries(Object.entries(headers).map(([k, v]) => [k, /authorization/i.test(k) ? String(v).replace(/(Bearer|OAuth|Apikey)\s+.*/, "$1 ***") : v])),
          body: req.multipart ? { fields: req.multipart.fields, file: req.multipart.file ? { field: req.multipart.file.field, filename: req.multipart.file.filename, bytes: req.multipart.file.size } : undefined } : req.form ? req.form : req.json ? req.json : req.binary ? { binary_bytes: req.binary.length, note: req.note } : req.note ? { note: req.note } : undefined,
        });
        return { ok: true, status: 200, json: fake ?? {}, headers: new Headers(), dry: true };
      }
      const ctl = new AbortController();
      const timer = setTimeout(() => ctl.abort(), req.timeoutMs || 120000);
      try {
        const res = await fetch(req.url, { method: req.method, headers, body, signal: ctl.signal });
        const text = await res.text();
        let json; try { json = text ? JSON.parse(text) : {}; } catch { json = { raw: text.slice(0, 400) }; }
        return { ok: res.ok && !json?.error, status: res.status, json, headers: res.headers };
      } catch (e) {
        return { ok: false, status: 0, json: { error: { message: e?.name === "AbortError" ? "timeout" : String(e?.message || e) } }, headers: new Headers() };
      } finally { clearTimeout(timer); }
    },
  };
  return ctx;
}
export const errText = (r) => redact(`HTTP ${r.status}: ${r.json?.error?.message || r.json?.error_description || (typeof r.json?.error === "string" ? r.json.error : "") || r.json?.raw || "request failed"}${r.json?.error?.code ? ` (code ${r.json.error.code}${r.json.error.error_subcode ? "/" + r.json.error.error_subcode : ""})` : ""}`);
