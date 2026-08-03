/**
 * JARVIS Office — feed server.
 *
 * Reads the fleet's real runtime state off disk and serves it as one JSON
 * document the 3D office renders. It is the ONLY thing in this app that knows
 * where JARVIS keeps its state; the client never reads a path.
 *
 * Ground truth, in the order the state machine trusts it:
 *   runtime/locks/<agent>-<pid>.lock   a process holds the agent right now
 *   runtime/pending-questions/*.json   the agent is blocked on Kenneth
 *   runtime/agent-bus.jsonl            dispatches / escalations / replies
 *   runtime/agent-usage.log            what actually completed, and what it cost
 *   .claude/agents/*.md                the roster (same source the cockpit uses)
 *
 * status.json is deliberately NOT the state source. It has lied in both
 * directions before (see the StatusBus phantom-errors fix); the usage log and
 * the lock files are the things that only exist when something really happened.
 * It is read for one thing only: whether the voice daemon is up.
 */

import { createServer } from "node:http";
import { readFile, readdir, stat } from "node:fs/promises";
import { createReadStream } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const REPO = path.resolve(__dirname, "..");
const PORT = Number(process.env.PORT || 3040);
const DIST = path.join(__dirname, "dist");

const P = {
  locks: path.join(REPO, "runtime", "locks"),
  questions: path.join(REPO, "runtime", "pending-questions"),
  bus: path.join(REPO, "runtime", "agent-bus.jsonl"),
  usage: path.join(REPO, "runtime", "agent-usage.log"),
  agentDefs: path.join(REPO, ".claude", "agents"),
  agentRuns: path.join(REPO, "runtime", "agents"),
  registry: path.join(REPO, "jarvis-ui", "apps", "web", "config", "agents.ts"),
  status: path.join(REPO, "jarvis-voice", "runtime", "status.json"),
};

/** How long after a completion an agent still reads as "just finished". */
const RECENT_DONE_MS = 10 * 60 * 1000;
/** How long a dispatch with no completion still reads as "queued". */
const DISPATCH_TTL_MS = 45 * 60 * 1000;
/** Tail size for the append-only files — enough for a day, cheap to read. */
const TAIL_BYTES = 512 * 1024;
/** Past this, a lock is a fossil even if its PID happens to be recycled. */
const LOCK_MAX_AGE_MS = 6 * 60 * 60 * 1000;

// ── small fs helpers ─────────────────────────────────────────────────────────

async function readTail(file, bytes = TAIL_BYTES) {
  try {
    const { size } = await stat(file);
    const start = Math.max(0, size - bytes);
    const chunks = [];
    for await (const c of createReadStream(file, { start })) chunks.push(c);
    let text = Buffer.concat(chunks).toString("utf8");
    // A mid-file start can slice a line in half, and PowerShell writers leave a
    // UTF-8 BOM that would otherwise poison the first key we parse.
    if (start > 0) text = text.slice(text.indexOf("\n") + 1);
    return text.replace(/^﻿/, "");
  } catch {
    return "";
  }
}

async function readJson(file) {
  try {
    return JSON.parse((await readFile(file, "utf8")).replace(/^﻿/, ""));
  } catch {
    return null;
  }
}

async function listDir(dir) {
  try {
    return await readdir(dir);
  } catch {
    return [];
  }
}

// ── roster ───────────────────────────────────────────────────────────────────

const NON_AGENTS = new Set(["readme", "template"]);

/**
 * Pull one `export const <name> = { ... }` object literal out of a TS source
 * file by matching braces. Returns the body between the outermost pair.
 */
function extractObjectLiteral(src, mapName) {
  const decl = src.indexOf(`export const ${mapName}`);
  if (decl === -1) return "";
  const open = src.indexOf("{", decl);
  if (open === -1) return "";
  let depth = 0;
  for (let i = open; i < src.length; i++) {
    if (src[i] === "{") depth++;
    else if (src[i] === "}" && --depth === 0) return src.slice(open + 1, i);
  }
  return "";
}

/**
 * Split a registry body into `codename -> block` by walking braces.
 *
 * Skipping to the end of each entry is what keeps nested literals (`orbPalette:
 * { primary: ... }`) from being mistaken for agents.
 */
function splitRegistryEntries(body) {
  const out = {};
  const KEY = /(?:"([^"]+)"|([A-Za-z_$][\w$-]*))\s*:\s*\{/g;
  let m;
  while ((m = KEY.exec(body))) {
    const codename = (m[1] || m[2]).toLowerCase();
    const open = m.index + m[0].length - 1;
    let depth = 0;
    let end = -1;
    for (let i = open; i < body.length; i++) {
      if (body[i] === "{") depth++;
      else if (body[i] === "}" && --depth === 0) {
        end = i;
        break;
      }
    }
    if (end === -1) break;
    out[codename] = body.slice(open + 1, end);
    KEY.lastIndex = end;
  }
  return out;
}

/**
 * Colours and business come from the cockpit's agent registry so the office and
 * the orb scene render the same fleet in the same palette.
 *
 * It's a TS literal, not JSON, so this is a deliberate shallow parse — but it
 * reads BOTH maps: `AGENTS` (the sixteen orb agents) and `SUPPORT_AGENTS`
 * (everyone else). The previous single regex keyed on two-space indentation and
 * exactly one space before the brace, which silently matched only the orb
 * sixteen: support entries are written on one line with aligned padding
 * (`dyno:      { ... },`) and two of them are quoted (`"hermes-mail": {`). The
 * other seventeen agents fell through to grey with business "other", which is
 * also what made the floor un-zoneable. Brace matching has no opinion about
 * whitespace.
 *
 * Anything still not found falls back to a neutral grey — never an error.
 */
async function readRegistry() {
  const out = {};
  let src;
  try {
    src = await readFile(P.registry, "utf8");
  } catch {
    return out;
  }

  const entries = {
    ...splitRegistryEntries(extractObjectLiteral(src, "AGENTS")),
    ...splitRegistryEntries(extractObjectLiteral(src, "SUPPORT_AGENTS")),
  };

  for (const [codename, block] of Object.entries(entries)) {
    const pick = (key) => (block.match(new RegExp(`\\b${key}: "([^"]*)"`)) || [])[1];
    out[codename] = {
      business: pick("business") || "other",
      // Mirror the cockpit's `glow ?? color` rule. Mercedes (#0a0a0a) and
      // Pagani (#1a1a1a) are near-black by design; rendered raw they are
      // characters you cannot see against a dark floor.
      color: pick("glow") || pick("color") || "#8a8a8a",
      label: pick("label") || codename,
      role: pick("role") || "",
    };
  }
  return out;
}

/** One line of purpose per agent, from its persona file's frontmatter. */
function parseDescription(md) {
  const fm = md.match(/^---\r?\n([\s\S]*?)\r?\n---/);
  if (!fm) return "";
  const line = fm[1].match(/^description:\s*(.*)$/m);
  if (!line) return "";
  return line[1].replace(/^["']|["']$/g, "").split(". ")[0].slice(0, 240);
}

function titleCase(s) {
  return s.split("-").map((p) => (p ? p[0].toUpperCase() + p.slice(1) : p)).join(" ");
}

let rosterCache = { at: 0, value: null };

async function readRoster() {
  if (rosterCache.value && Date.now() - rosterCache.at < 60_000) return rosterCache.value;

  const registry = await readRegistry();
  const files = (await listDir(P.agentDefs)).filter((f) => f.endsWith(".md"));
  const roster = [];

  for (const file of files) {
    const codename = file.replace(/\.md$/, "").toLowerCase().trim();
    if (!codename || NON_AGENTS.has(codename)) continue;
    let description = "";
    try {
      description = parseDescription(await readFile(path.join(P.agentDefs, file), "utf8"));
    } catch {
      /* a persona file we can't read is still a real agent — keep it, blank */
    }
    const reg = registry[codename] || {};
    roster.push({
      codename,
      label: reg.label || titleCase(codename),
      business: reg.business || "other",
      color: reg.color || "#8a8a8a",
      role: reg.role || "",
      description,
    });
  }

  roster.sort((a, b) => a.codename.localeCompare(b.codename));
  rosterCache = { at: Date.now(), value: roster };
  return roster;
}

// ── runtime signals ──────────────────────────────────────────────────────────

/**
 * Is that PID still a live process? `signal 0` performs the permission check
 * without delivering anything: ESRCH means gone, EPERM means alive but owned
 * by someone else. Anything else, assume alive rather than erase real work.
 */
function pidAlive(pid) {
  if (!pid) return false;
  try {
    process.kill(pid, 0);
    return true;
  } catch (err) {
    return err.code !== "ESRCH";
  }
}

/**
 * Agents currently held by a running process, from runtime/locks/.
 *
 * A lock file is a claim, not proof. A crashed or reaped run leaves its lock
 * behind, and an office that renders those as people typing is worse than no
 * office at all — so every lock is checked against its PID and aged out. Stale
 * ones are still returned, flagged, because "bmw left a lock 3h ago" is itself
 * worth seeing.
 */
async function readLocks() {
  const held = new Map();
  const now = Date.now();
  for (const f of await listDir(P.locks)) {
    const m = f.match(/^(.+)-(\d+)\.lock$/);
    if (!m) continue;
    const pid = Number(m[2]);
    let since = null;
    try {
      since = (await stat(path.join(P.locks, f))).mtimeMs;
    } catch {
      /* lock vanished between listing and stat — the agent just finished */
    }
    const alive = pidAlive(pid);
    const aged = since !== null && now - since > LOCK_MAX_AGE_MS;
    held.set(m[1].toLowerCase(), { pid, since, stale: !alive || aged });
  }
  return held;
}

/** Agents blocked on a question only Kenneth can answer. */
async function readBlocked() {
  const blocked = new Map();
  for (const f of await listDir(P.questions)) {
    if (!f.endsWith(".json")) continue;
    const q = await readJson(path.join(P.questions, f));
    if (!q) continue;
    const who = String(q.from || q.agent || "").toLowerCase();
    if (who) blocked.set(who, q.question || q.text || q.task || "waiting on an answer");
  }
  return blocked;
}

const TS = /^(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2})/;

/** Local-time ISO stamps (no zone suffix) — parse them as local, not UTC. */
function parseStamp(s) {
  if (!s) return null;
  const m = String(s).match(TS);
  if (!m) return null;
  const t = new Date(m[1]).getTime();
  return Number.isNaN(t) ? null : t;
}

/**
 * The last completion per agent, plus today's spend. Format:
 *   2026-07-31T16:22:17 agent=bmw status=ok cost_usd=37.38 turns=9 brief=...
 */
async function readUsage() {
  const last = new Map();
  const spendToday = new Map();
  const runsToday = new Map();
  const today = new Date().toISOString().slice(0, 10);

  for (const line of (await readTail(P.usage)).split("\n")) {
    if (!line.trim()) continue;
    const ts = parseStamp(line);
    const fields = {};
    for (const m of line.matchAll(/(\w+)=("[^"]*"|\S+)/g)) {
      fields[m[1]] = m[2].replace(/^"|"$/g, "");
    }
    const agent = (fields.agent || "").toLowerCase();
    if (!agent) continue;

    last.set(agent, {
      ts,
      status: fields.status || "unknown",
      cost: Number(fields.cost_usd || 0) || 0,
      durationMs: Number(fields.duration_ms || 0) || 0,
      turns: Number(fields.turns || 0) || 0,
      brief: fields.brief || null,
      reason: fields.reason || null,
    });

    if (line.startsWith(today)) {
      spendToday.set(agent, (spendToday.get(agent) || 0) + (Number(fields.cost_usd || 0) || 0));
      if (fields.status === "ok") runsToday.set(agent, (runsToday.get(agent) || 0) + 1);
    }
  }
  return { last, spendToday, runsToday };
}

/** Recent bus traffic — the office's event log and its dispatch signal. */
async function readBus() {
  const events = [];
  for (const line of (await readTail(P.bus)).split("\n")) {
    if (!line.trim()) continue;
    let e;
    try {
      e = JSON.parse(line);
    } catch {
      continue;
    }
    events.push({
      id: e.id,
      ts: parseStamp(e.ts),
      from: String(e.from || "").toLowerCase(),
      to: String(e.to || "").toLowerCase(),
      type: e.type || "",
      status: e.status || null,
      task: e.task || e.detail || e.question || "",
      brief: e.context_brief || null,
    });
  }
  return events;
}

// ── state machine ────────────────────────────────────────────────────────────

/**
 * One agent's on-screen state. Order matters: a held lock beats everything
 * (it's a live process), a blocking question beats a stale dispatch, and an
 * old completion never outranks current work.
 */
function deriveState(codename, { locks, blocked, usage, dispatches, now }) {
  const lock = locks.get(codename);
  if (lock && !lock.stale) {
    return {
      state: "running",
      detail: lock.since ? `working — ${Math.round((now - lock.since) / 60000)}m in` : "working",
      since: lock.since,
    };
  }

  if (blocked.has(codename)) {
    return { state: "blocked", detail: blocked.get(codename), since: null };
  }

  const dispatch = dispatches.get(codename);
  const last = usage.last.get(codename);

  // A dead lock with nothing logged after it means the run died holding it —
  // the silent-loop-death failure mode. Show it as its own state, not as idle.
  if (lock?.stale && lock.since && !(last?.ts >= lock.since)) {
    return {
      state: "stalled",
      detail: `lock held since ${new Date(lock.since).toLocaleString()} — pid ${lock.pid} is gone`,
      since: lock.since,
    };
  }
  const finishedSinceDispatch = last && dispatch && last.ts && last.ts >= dispatch.ts;
  if (dispatch && !finishedSinceDispatch && now - dispatch.ts < DISPATCH_TTL_MS) {
    return { state: "dispatched", detail: dispatch.task.slice(0, 200), since: dispatch.ts };
  }

  if (last && last.ts && now - last.ts < RECENT_DONE_MS) {
    if (last.status === "ok") {
      return { state: "done", detail: "just delivered a brief", since: last.ts };
    }
    if (last.status === "cached") {
      return { state: "cached", detail: "served from cache — no spend", since: last.ts };
    }
    if (last.status === "skipped") {
      return { state: "skipped", detail: last.reason || "skipped", since: last.ts };
    }
    return { state: "error", detail: last.reason || last.status, since: last.ts };
  }

  return { state: "idle", detail: "", since: last?.ts ?? null };
}

async function buildOffice() {
  const now = Date.now();
  const [roster, locks, blocked, usage, bus, status] = await Promise.all([
    readRoster(),
    readLocks(),
    readBlocked(),
    readUsage(),
    readBus(),
    readJson(P.status),
  ]);

  // Latest live dispatch per target agent.
  const dispatches = new Map();
  for (const e of bus) {
    if (e.type !== "agent.dispatch" || !e.to || !e.ts) continue;
    const prev = dispatches.get(e.to);
    if (!prev || e.ts > prev.ts) dispatches.set(e.to, e);
  }

  const known = new Set(roster.map((a) => a.codename));
  const agents = roster.map((a) => {
    const s = deriveState(a.codename, { locks, blocked, usage, dispatches, now });
    const last = usage.last.get(a.codename) || null;
    return {
      ...a,
      ...s,
      lastRun: last?.ts ?? null,
      lastStatus: last?.status ?? null,
      lastBrief: last?.brief ?? null,
      lastCost: last?.cost ?? 0,
      lastTurns: last?.turns ?? 0,
      lastDurationMs: last?.durationMs ?? 0,
      spendToday: usage.spendToday.get(a.codename) || 0,
      runsToday: usage.runsToday.get(a.codename) || 0,
    };
  });

  const events = bus
    .filter((e) => e.ts && (known.has(e.from) || known.has(e.to)))
    .slice(-120)
    .reverse();

  const spendToday = [...usage.spendToday.values()].reduce((a, b) => a + b, 0);

  return {
    ts: now,
    daemon: { online: Boolean(status?.online), main: status?.main ?? null },
    agents,
    events,
    stats: {
      total: agents.length,
      running: agents.filter((a) => a.state === "running").length,
      dispatched: agents.filter((a) => a.state === "dispatched").length,
      blocked: agents.filter((a) => a.state === "blocked").length,
      stalled: agents.filter((a) => a.state === "stalled").length,
      spendToday,
    },
  };
}

// ── http ─────────────────────────────────────────────────────────────────────

const MIME = {
  ".html": "text/html; charset=utf-8",
  ".js": "text/javascript; charset=utf-8",
  ".css": "text/css; charset=utf-8",
  ".json": "application/json; charset=utf-8",
  ".glb": "model/gltf-binary",
  ".wasm": "application/wasm",
  ".svg": "image/svg+xml",
  ".png": "image/png",
  ".jpg": "image/jpeg",
  ".ico": "image/x-icon",
};

async function serveStatic(req, res) {
  const url = new URL(req.url, "http://localhost");
  const rel = url.pathname === "/" ? "index.html" : decodeURIComponent(url.pathname).replace(/^\/+/, "");
  const file = path.join(DIST, rel);
  // Never let a crafted path climb out of dist/.
  if (!file.startsWith(DIST)) {
    res.writeHead(403).end("forbidden");
    return;
  }
  try {
    const body = await readFile(file);
    res.writeHead(200, { "content-type": MIME[path.extname(file)] || "application/octet-stream" });
    res.end(body);
  } catch {
    try {
      // SPA fallback.
      const body = await readFile(path.join(DIST, "index.html"));
      res.writeHead(200, { "content-type": MIME[".html"] }).end(body);
    } catch {
      res.writeHead(404).end("not built — run `npm run build` or use `npm run dev`");
    }
  }
}

createServer(async (req, res) => {
  res.setHeader("access-control-allow-origin", "*");

  if (req.url.startsWith("/api/office")) {
    try {
      const body = JSON.stringify(await buildOffice());
      res.writeHead(200, { "content-type": MIME[".json"], "cache-control": "no-store" });
      res.end(body);
    } catch (err) {
      res.writeHead(500, { "content-type": MIME[".json"] });
      res.end(JSON.stringify({ error: String(err) }));
    }
    return;
  }

  if (req.url.startsWith("/api/health")) {
    res.writeHead(200, { "content-type": MIME[".json"] }).end(JSON.stringify({ ok: true, repo: REPO }));
    return;
  }

  await serveStatic(req, res);
}).listen(PORT, () => {
  console.log(`[jarvis-office] feed + static on http://localhost:${PORT}  (repo: ${REPO})`);
});
