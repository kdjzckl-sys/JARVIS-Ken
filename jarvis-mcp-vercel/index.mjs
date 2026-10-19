/**
 * JARVIS — Vercel MCP server (self-hosted, Kenneth-owned)
 *
 * WHY THIS EXISTS: Vercel's hosted MCP (mcp.vercel.com) authenticates over
 * OAuth against a resource that advertises only the `openid` scope and no
 * `offline_access`. The grant therefore comes back with an access token, an
 * expiry, and NO refresh token — so Claude Code has nothing to renew with and
 * the server drops back to `authenticate` / `complete_authentication` every
 * time the token lapses. That also makes it structurally unusable from a
 * headless cron dispatch, which has no browser to complete the flow.
 *
 * This is a thin, auditable stdio server over Vercel's REST API using a
 * long-lived Vercel Access Token instead. No OAuth, no expiry, works headless.
 * Endpoint paths and parameters were taken from Vercel's published OpenAPI
 * spec (openapi.vercel.sh), not from memory.
 *
 * Transport: stdio (launched by .mcp.json via `node index.mjs`). No network
 * listener, no inbound surface — outbound HTTPS to api.vercel.com only.
 *
 * Auth: a Vercel Access Token read from the file named by VERCEL_TOKEN_FILE
 * (falls back to a VERCEL_TOKEN env var). The file keeps the token out of the
 * user environment, so child processes and the Vercel CLI don't inherit it
 * (Ultron 2026-10-19 P1-3). The token never appears in args, logs, or results.
 *
 * Posture (Ultron 2026-10-19 audit, conditions C1-C5):
 *   - READ-heavy. Reads are always live.
 *   - Writes (redeploy / promote / rollback / set_env) are DRY-RUN unless
 *     VERCEL_ALLOW_WRITE=1, and even then only on projects named in
 *     VERCEL_WRITE_PROJECTS (empty = none). Dry-run returns the exact payload.
 *   - Every write call reaches Kenneth as a prompt: .claude/hooks/
 *     vercel-write-gate.py asks in interactive sessions and refuses outright
 *     under bypassPermissions, which is how the headless fleet runs.
 *   - promote / rollback / redeploy check that the deployment belongs to the
 *     project and is READY; a rollback target must have been production.
 *   - set_env is CREATE-ONLY. An existing key is refused: a `sensitive` value
 *     can never be read back, so an overwrite would be a delete.
 *   - Every write attempt appends one JSONL line to %LOCALAPPDATA%\jarvis\
 *     vercel-mcp-writes.jsonl. A live write is refused if that append fails.
 *   - NO delete/cancel tools are exposed by design (no delete deployment, no
 *     delete project, no delete env var). Destructive stays a human action.
 *   - ENV VAR VALUES ARE NEVER RETURNED. `vercel_list_env` reports names and
 *     metadata only, always, with no flag to override. An MCP that can dump
 *     production secrets into a transcript is not worth the convenience.
 *
 * Setup: see SETUP.md. Wired in repo-root .mcp.json as the `vercel` server.
 *
 * Tools (read):
 *   vercel_whoami             - the account this token authenticates as
 *   vercel_list_projects      - projects visible to the token
 *   vercel_list_deployments   - deployments, filterable by state/target/branch
 *   vercel_get_deployment     - one deployment's full status
 *   vercel_deployment_logs    - BUILD logs for a deployment
 *   vercel_runtime_logs       - RUNTIME logs for a deployment
 *   vercel_list_env           - env var NAMES + metadata (values never returned)
 *   vercel_list_domains       - domains attached to a project
 *
 * Tools (write — dry-run unless VERCEL_ALLOW_WRITE=1, allowlisted projects only):
 *   vercel_redeploy           - redeploy an existing deployment
 *   vercel_promote            - promote a deployment to production
 *   vercel_rollback           - roll production back to a previous deployment
 *   vercel_set_env            - create a NEW project env var (never overwrites)
 */

import { readFileSync, appendFileSync, mkdirSync } from "node:fs";
import { join, dirname } from "node:path";
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";

import {
  writeGate,
  makeRedactor,
  seg,
  depSeg,
  iso,
  trimLogLines,
  parseEvents,
  eventLine,
  runtimeLine,
  slimDeployment,
  redactEnvList,
  envValue,
  isPlaceholder,
  parseAllowlist,
  judgeProject,
  judgeDeployment,
  envClash,
  controlKeyReason,
  untrusted,
} from "./lib/shape.mjs";

// ── Config ───────────────────────────────────────────────────────────────────

// Every env read goes through envValue(): an unexpanded `${VAR}` placeholder
// reads as unset. Before this, .mcp.json's "${VERCEL_TEAM_SLUG}" went out as
// `slug=${VERCEL_TEAM_SLUG}` on every request and 403'd the whole server.
const ENV_KEYS = ["VERCEL_TOKEN", "VERCEL_TOKEN_FILE", "VERCEL_TEAM_ID", "VERCEL_TEAM_SLUG",
                  "VERCEL_PROJECT_ID", "VERCEL_ALLOW_WRITE", "VERCEL_WRITE_PROJECTS", "VERCEL_PROD_ENV_KEYS"];

/** The token file wins when it is configured; an unreadable file means no token, not the env fallback. */
function loadToken() {
  const file = envValue(process.env.VERCEL_TOKEN_FILE);
  if (!file) return envValue(process.env.VERCEL_TOKEN);
  try {
    return envValue(readFileSync(file, "utf8").replace(/^﻿/, ""));
  } catch {
    console.error(`[vercel-mcp] VERCEL_TOKEN_FILE is set but unreadable: ${file}`);
    return "";
  }
}

const TOKEN = loadToken();
const WRITE_PROJECTS = parseAllowlist(process.env.VERCEL_WRITE_PROJECTS);
// Keys set_env may create in PRODUCTION. Empty (the default) = no production creates.
const PROD_ENV_KEYS = parseAllowlist(process.env.VERCEL_PROD_ENV_KEYS);
// Outside the repo on purpose: the auto-commit Stop hook would push it otherwise.
const AUDIT_LOG = join(process.env.LOCALAPPDATA || process.env.USERPROFILE || ".", "jarvis", "vercel-mcp-writes.jsonl");
const TEAM_ID = envValue(process.env.VERCEL_TEAM_ID);
const TEAM_SLUG = envValue(process.env.VERCEL_TEAM_SLUG);
const DEFAULT_PROJECT = envValue(process.env.VERCEL_PROJECT_ID);
// Names only, never values: tells you which vars the launcher left unexpanded.
const UNEXPANDED = ENV_KEYS.filter((k) => isPlaceholder(process.env[k]));
if (UNEXPANDED.length) {
  console.error(`[vercel-mcp] treating unexpanded placeholder(s) as unset: ${UNEXPANDED.join(", ")}`);
}
const BASE = "https://api.vercel.com";
const TIMEOUT_MS = 20000;

const redact = makeRedactor(TOKEN);

/** Writes leave dry-run only when VERCEL_ALLOW_WRITE is "1" (surrounding whitespace ignored; placeholders read as unset). */
const writesLive = () => writeGate(envValue(process.env.VERCEL_ALLOW_WRITE));

if (!TOKEN) {
  console.error(
    "[vercel-mcp] No token. The server will start but every tool call will " +
      "return an auth error. See SETUP.md: the token lives in the file named by VERCEL_TOKEN_FILE.",
  );
}

// ── REST helper ──────────────────────────────────────────────────────────────

/**
 * Call the Vercel API. Returns { ok, data } on 2xx or { ok:false, error } on any
 * failure. Never throws — the model gets a clean error string, never a stack
 * trace, and the token never reaches the response.
 *
 * teamId/slug are injected on every call so a team-scoped token addresses the
 * right account without each tool having to remember.
 */
async function vercel(method, path, { query, body, raw } = {}) {
  if (!TOKEN) {
    return {
      ok: false,
      error: "No Vercel token is configured on the server. See jarvis-mcp-vercel/SETUP.md.",
    };
  }

  const qs = new URLSearchParams();
  for (const [k, v] of Object.entries(query ?? {})) {
    if (v !== undefined && v !== null && v !== "") qs.set(k, String(v));
  }
  if (TEAM_ID && !qs.has("teamId")) qs.set("teamId", TEAM_ID);
  if (TEAM_SLUG && !qs.has("slug")) qs.set("slug", TEAM_SLUG);
  const url = BASE + path + (qs.toString() ? `?${qs}` : "");

  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), TIMEOUT_MS);
  try {
    const res = await fetch(url, {
      method,
      headers: {
        Authorization: `Bearer ${TOKEN}`,
        "Content-Type": "application/json",
      },
      body: body ? JSON.stringify(body) : undefined,
      signal: controller.signal,
    });

    const text = await res.text();

    if (!res.ok) {
      let json;
      try { json = text ? JSON.parse(text) : {}; } catch { json = {}; }
      const err = json?.error ?? {};
      const msg = err.message ?? json?.message ?? res.statusText ?? "request failed";
      const code = err.code ? ` (${err.code})` : "";
      const hint =
        res.status === 403
          ? " — the token may be scoped to a different project/team, or lack access. Check VERCEL_TEAM_ID / VERCEL_TEAM_SLUG."
          : res.status === 401
            ? " — the token is invalid or was revoked. Mint a new one at vercel.com/account/tokens."
            : "";
      return { ok: false, error: `Vercel ${res.status}${code}: ${redact(msg)}${hint}` };
    }

    if (raw) return { ok: true, text };
    let json;
    try { json = text ? JSON.parse(text) : {}; } catch { json = { raw: text }; }
    return { ok: true, data: json };
  } catch (e) {
    if (e?.name === "AbortError") {
      return { ok: false, error: `Vercel request timed out after ${TIMEOUT_MS / 1000}s.` };
    }
    return { ok: false, error: `Vercel request failed: ${e?.message ?? "unknown error"}` };
  } finally {
    clearTimeout(timer);
  }
}

/** Wrap any value as an MCP text result (pretty JSON), token-redacted. */
function asText(value) {
  const text = typeof value === "string" ? value : JSON.stringify(value, null, 2);
  return { content: [{ type: "text", text: redact(text) }] };
}

/** Resolve the project for a call: explicit arg wins, else VERCEL_PROJECT_ID. */
function resolveProject(explicit) {
  const p = explicit || DEFAULT_PROJECT;
  if (!p) {
    return {
      ok: false,
      error:
        "No project specified and VERCEL_PROJECT_ID is not set. Pass `project`.",
    };
  }
  return seg(p, "project");
}

/**
 * Append one line per write attempt. Never pass a secret in `rec`: set_env logs
 * the value's length, not the value. Returns false if the line could not land.
 */
function audit(rec) {
  try {
    mkdirSync(dirname(AUDIT_LOG), { recursive: true });
    appendFileSync(
      AUDIT_LOG,
      JSON.stringify({ ts: new Date().toISOString(), ppid: process.ppid, live: writesLive(), ...rec }) + "\n",
    );
    return true;
  } catch {
    return false;
  }
}

/**
 * Resolve the project for a write and check it against VERCEL_WRITE_PROJECTS.
 * Resolving through the API means a name and its id can't disagree.
 */
async function writableProject(explicit) {
  const p = resolveProject(explicit);
  if (!p.ok) return p;
  const r = await vercel("GET", `/v9/projects/${p.value}`);
  if (!r.ok) return r;
  return judgeProject(WRITE_PROJECTS, r.data);
}

/** Fetch a deployment and check it belongs to the project and is READY. */
async function usableDeployment(projectId, deployment, opts) {
  const d = depSeg(deployment);
  if (!d.ok) return d;
  const r = await vercel("GET", `/v13/deployments/${d.value}`);
  if (!r.ok) return r;
  const j = judgeDeployment(projectId, r.data, opts);
  if (!j.ok) return j;
  // Write paths use the resolved dpl_ id, never the hostname the caller passed.
  const id = r.data.id ?? r.data.uid;
  const s = depSeg(id ?? "");
  return s.ok ? { ok: true, id, value: s.value } : { ok: false, error: "Refused: the deployment id did not resolve." };
}

/**
 * The write gate. Logs the attempt, then returns a dry-run MCP result when
 * writes are disabled, an error when the log can't be written, or null when
 * the caller should proceed. Fail closed.
 */
function gateWrite(action, plan, rec) {
  const logged = audit({ action, ...rec });
  if (!writesLive()) {
    return asText({ dry_run: true, action, would_send: plan, wrote: "nothing", note: "Writes are disabled on this server." });
  }
  if (!logged) return asText({ error: "Refused: the write log could not be appended, so the write was not sent." });
  return null;
}

/** Record how a live write ended. Best effort: the attempt line already landed. */
function auditResult(action, rec, r) {
  audit({ action, ...rec, result: r.ok ? "ok" : "error", ...(r.ok ? {} : { error: r.error }) });
}

// ── MCP server ───────────────────────────────────────────────────────────────

const server = new McpServer({ name: "vercel", version: "0.1.0" });

// ---------- reads ----------

server.tool(
  "vercel_whoami",
  "Identify the Vercel account this server's token authenticates as, and report the server's configured scope (team, default project) and whether writes are live or dry-run. Use this first to confirm the token works.",
  {},
  async () => {
    const r = await vercel("GET", "/v2/user");
    if (!r.ok) return asText({ error: r.error });
    const u = r.data?.user ?? r.data;
    return asText({
      username: u?.username,
      email: u?.email,
      name: u?.name,
      id: u?.id ?? u?.uid,
      configured_team: TEAM_ID || TEAM_SLUG || "(personal account — no VERCEL_TEAM_ID/SLUG set)",
      default_project: DEFAULT_PROJECT || "(none — pass `project` explicitly)",
      write_mode: writesLive() ? "LIVE (VERCEL_ALLOW_WRITE=1)" : "dry-run (writes are simulated)",
      write_projects: WRITE_PROJECTS.size ? [...WRITE_PROJECTS] : "(none — every project is read-only)",
      prod_env_keys: PROD_ENV_KEYS.size ? [...PROD_ENV_KEYS] : "(none — set_env can't create production vars)",
      token_source: envValue(process.env.VERCEL_TOKEN_FILE) ? "file (VERCEL_TOKEN_FILE)" : "env (VERCEL_TOKEN)",
    });
  },
);

server.tool(
  "vercel_list_projects",
  "List the Vercel projects this token can see, newest first. Returns each project's id, name, framework, and latest production deployment. If the token is project-scoped, only that project appears.",
  {
    search: z.string().optional().describe("Filter projects by name substring."),
    limit: z.number().int().min(1).max(100).default(20).describe("Max projects to return (default 20)."),
  },
  async ({ search, limit }) => {
    const r = await vercel("GET", "/v10/projects", { query: { search, limit } });
    if (!r.ok) return asText({ error: r.error });
    const items = (r.data?.projects ?? []).map((p) => ({
      id: p?.id,
      name: p?.name,
      framework: p?.framework ?? null,
      updated: iso(p?.updatedAt),
      latest_production: p?.targets?.production ? slimDeployment(p.targets.production) : null,
    }));
    return asText({ count: items.length, projects: items });
  },
);

server.tool(
  "vercel_list_deployments",
  "List deployments, newest first. Filter by project, state (BUILDING/ERROR/READY/CANCELED/QUEUED/INITIALIZING/BLOCKED), environment target, or git branch. This is the tool for 'did the last deploy succeed?'.",
  {
    project: z.string().optional().describe("Project id or name. Defaults to VERCEL_PROJECT_ID if set."),
    state: z.string().optional().describe("Comma-separated states, e.g. 'ERROR' or 'BUILDING,QUEUED'."),
    target: z.string().optional().describe("Environment filter, e.g. 'production' or 'preview'."),
    branch: z.string().optional().describe("Filter to deployments from one git branch."),
    limit: z.number().int().min(1).max(100).default(10).describe("Max deployments to return (default 10)."),
  },
  async ({ project, state, target, branch, limit }) => {
    const query = { state, target, branch, limit };
    const p = project || DEFAULT_PROJECT;
    if (p) {
      const s = seg(p, "project");
      if (!s.ok) return asText({ error: s.error });
      query.projectId = p;
    }
    const r = await vercel("GET", "/v7/deployments", { query });
    if (!r.ok) return asText({ error: r.error });
    const items = (r.data?.deployments ?? []).map(slimDeployment);
    return asText(untrusted({ count: items.length, deployments: items }));
  },
);

server.tool(
  "vercel_get_deployment",
  "Get one deployment's full status — state, target, git commit, aliases, build timings, and any error. Accepts a deployment id or its .vercel.app hostname.",
  { deployment: z.string().min(3).describe("Deployment id (dpl_...) or hostname (my-app-abc.vercel.app).") },
  async ({ deployment }) => {
    const d = depSeg(deployment);
    if (!d.ok) return asText({ error: d.error });
    const r = await vercel("GET", `/v13/deployments/${d.value}`);
    if (!r.ok) return asText({ error: r.error });
    const x = r.data;
    return asText(untrusted({
      ...slimDeployment(x),
      aliases: x?.alias ?? [],
      alias_assigned: x?.aliasAssigned ?? null,
      build_error: x?.errorMessage ?? x?.errorCode ?? null,
      regions: x?.regions ?? null,
      project_id: x?.projectId ?? null,
    }));
  },
);

server.tool(
  "vercel_deployment_logs",
  "Get BUILD logs for a deployment — the output of the build step, i.e. why a build failed. Returns the most recent lines (older lines are dropped and the drop is reported). For errors after a successful build, use vercel_runtime_logs instead.",
  {
    deployment: z.string().min(3).describe("Deployment id (dpl_...) or hostname."),
    limit: z.number().int().min(1).max(1000).default(200).describe("Max events to pull from Vercel (default 200)."),
    since: z.string().optional().describe("ISO 8601 or ms-epoch lower bound on event time."),
  },
  async ({ deployment, limit, since }) => {
    const d = depSeg(deployment);
    if (!d.ok) return asText({ error: d.error });
    const sinceMs = since ? (Number.isFinite(Number(since)) ? Number(since) : Date.parse(since)) : undefined;
    if (since && !Number.isFinite(sinceMs)) return asText({ error: "Invalid `since`: use ISO 8601 or ms epoch." });

    const r = await vercel("GET", `/v3/deployments/${d.value}/events`, {
      query: { direction: "backward", follow: 0, builds: 1, limit, since: sinceMs },
      raw: true,
    });
    if (!r.ok) return asText({ error: r.error });

    const lines = parseEvents(r.text).map(eventLine).filter((l) => l && l.length > 1);
    return asText(untrusted({ deployment, kind: "build", ...trimLogLines(lines) }));
  },
);

server.tool(
  "vercel_runtime_logs",
  "Get RUNTIME logs for a deployment — errors thrown by functions/routes after the build succeeded. Requires the project as well as the deployment.",
  {
    deployment: z.string().min(3).describe("Deployment id (dpl_...)."),
    project: z.string().optional().describe("Project id or name. Defaults to VERCEL_PROJECT_ID if set."),
  },
  async ({ deployment, project }) => {
    const p = resolveProject(project);
    if (!p.ok) return asText({ error: p.error });
    const d = depSeg(deployment);
    if (!d.ok) return asText({ error: d.error });

    const r = await vercel("GET", `/v1/projects/${p.value}/deployments/${d.value}/runtime-logs`, { raw: true });
    if (!r.ok) return asText({ error: r.error });

    const lines = parseEvents(r.text).map(runtimeLine).filter((l) => l && l.length > 1);
    return asText(untrusted({ deployment, kind: "runtime", ...trimLogLines(lines) }));
  },
);

server.tool(
  "vercel_list_env",
  "List a project's environment variable NAMES and metadata (type, which environments they target, comment, last updated). VALUES ARE NEVER RETURNED — this tool cannot read secrets, by design. Use it to check whether a variable exists and where it applies.",
  {
    project: z.string().optional().describe("Project id or name. Defaults to VERCEL_PROJECT_ID if set."),
    target: z.string().optional().describe("Only show vars targeting this environment: production, preview, or development."),
  },
  async ({ project, target }) => {
    const p = resolveProject(project);
    if (!p.ok) return asText({ error: p.error });

    // decrypt is pinned false; values are stripped again in redactEnvList anyway.
    const r = await vercel("GET", `/v10/projects/${p.value}/env`, { query: { decrypt: "false" } });
    if (!r.ok) return asText({ error: r.error });

    const envs = r.data?.envs ?? (Array.isArray(r.data) ? r.data : []);
    const items = redactEnvList(envs, target);
    return asText({
      count: items.length,
      project: project || DEFAULT_PROJECT,
      env_vars: items,
      note: "Values are withheld by design. Read them in the Vercel dashboard if you genuinely need one.",
    });
  },
);

server.tool(
  "vercel_list_domains",
  "List the domains attached to a project — which are verified, which are redirects, and the production alias.",
  { project: z.string().optional().describe("Project id or name. Defaults to VERCEL_PROJECT_ID if set.") },
  async ({ project }) => {
    const p = resolveProject(project);
    if (!p.ok) return asText({ error: p.error });
    const r = await vercel("GET", `/v9/projects/${p.value}/domains`);
    if (!r.ok) return asText({ error: r.error });
    const items = (r.data?.domains ?? []).map((d) => ({
      name: d?.name,
      verified: d?.verified,
      redirect: d?.redirect ?? null,
      git_branch: d?.gitBranch ?? null,
      created: iso(d?.createdAt),
    }));
    return asText({ count: items.length, domains: items });
  },
);

// ---------- writes (dry-run unless VERCEL_ALLOW_WRITE=1; VERCEL_WRITE_PROJECTS only) ----------
//
// Order inside every write: resolve and allowlist the project, check the
// deployment, log the attempt, THEN the dry-run/live gate. A dry run therefore
// tells you whether the live call would have been allowed, not just its shape.

server.tool(
  "vercel_redeploy",
  "Redeploy an existing READY deployment of an allowlisted project, inheriting its settings and env vars. Use this to retry a build or to rebuild after adding an env var. DRY-RUN unless VERCEL_ALLOW_WRITE=1. Every call asks Kenneth first.",
  {
    deployment: z.string().min(3).describe("The deployment id to redeploy. Must belong to `project` and be READY."),
    project: z.string().optional().describe("Project id or name. Defaults to VERCEL_PROJECT_ID if set."),
    target: z.enum(["production", "staging"]).optional().describe("Deploy target. Omit for a preview deployment."),
  },
  async ({ deployment, project, target }) => {
    const p = await writableProject(project);
    if (!p.ok) return asText({ error: p.error });
    const d = await usableDeployment(p.id, deployment);
    if (!d.ok) return asText({ error: d.error });
    // The project name comes from the API, never from the caller, so a redeploy
    // can't be pointed at a different project than the one that was checked.
    const body = { deploymentId: d.value, name: p.name, ...(target ? { target } : {}) };
    const rec = { tool: "redeploy", project: p.name, deployment: d.value, target: target ?? "preview" };

    const dry = gateWrite("redeploy", { method: "POST", path: "/v13/deployments", body }, rec);
    if (dry) return dry;

    const r = await vercel("POST", "/v13/deployments", { body });
    auditResult("redeploy", rec, r);
    if (!r.ok) return asText({ error: r.error });
    return asText({ redeployed: true, ...slimDeployment(r.data) });
  },
);

server.tool(
  "vercel_promote",
  "Promote an existing READY deployment of an allowlisted project to production. DRY-RUN unless VERCEL_ALLOW_WRITE=1. Every call asks Kenneth first.",
  {
    deployment: z.string().min(3).describe("The deployment id to promote. Must belong to `project` and be READY."),
    project: z.string().optional().describe("Project id or name. Defaults to VERCEL_PROJECT_ID if set."),
  },
  async ({ deployment, project }) => {
    const p = await writableProject(project);
    if (!p.ok) return asText({ error: p.error });
    const d = await usableDeployment(p.id, deployment);
    if (!d.ok) return asText({ error: d.error });
    const path = `/v10/projects/${encodeURIComponent(p.id)}/promote/${d.value}`;
    const rec = { tool: "promote", project: p.name, deployment: d.value };

    const dry = gateWrite("promote to production", { method: "POST", path }, rec);
    if (dry) return dry;

    const r = await vercel("POST", path);
    auditResult("promote", rec, r);
    if (!r.ok) return asText({ error: r.error });
    return asText({ promoted: true, deployment: d.value, project: p.name, response: r.data });
  },
);

server.tool(
  "vercel_rollback",
  "Roll production back to a previous production deployment of an allowlisted project. The incident tool, for when a bad deploy is live. Vercel then stops auto-promoting new deploys until one is promoted by hand. DRY-RUN unless VERCEL_ALLOW_WRITE=1. Every call asks Kenneth first.",
  {
    deployment: z.string().min(3).describe("The known-good deployment id. Must be a READY previous production deployment of `project`."),
    project: z.string().optional().describe("Project id or name. Defaults to VERCEL_PROJECT_ID if set."),
    reason: z.string().max(200).optional().describe("Short description recorded on the rollback."),
  },
  async ({ deployment, project, reason }) => {
    const p = await writableProject(project);
    if (!p.ok) return asText({ error: p.error });
    const d = await usableDeployment(p.id, deployment, { needProduction: true });
    if (!d.ok) return asText({ error: d.error });
    const path = `/v1/projects/${encodeURIComponent(p.id)}/rollback/${d.value}`;
    const rec = { tool: "rollback", project: p.name, deployment: d.value, reason: reason ?? null };

    const dry = gateWrite("roll production back", { method: "POST", path, query: { description: reason } }, rec);
    if (dry) return dry;

    const r = await vercel("POST", path, { query: { description: reason } });
    auditResult("rollback", rec, r);
    if (!r.ok) return asText({ error: r.error });
    return asText({ rollback_requested: true, deployment: d.value, project: p.name, response: r.data });
  },
);

server.tool(
  "vercel_set_env",
  "Create a NEW environment variable on an allowlisted project. CREATE-ONLY: if the key already exists on any requested environment the call is refused, because a sensitive value can't be read back and an overwrite would destroy it. Change or rotate an existing var in the Vercel dashboard. Refuses runtime/build control keys (NODE_*, npm/package-manager config, VERCEL_*, auth/admin/debug switches) on every target, and refuses production unless the key is in VERCEL_PROD_ENV_KEYS. The value is never echoed back. DRY-RUN unless VERCEL_ALLOW_WRITE=1. Every call asks Kenneth first. Env changes reach a deployment only after a redeploy.",
  {
    key: z
      .string()
      .min(1)
      .max(256)
      .regex(/^[A-Za-z_][A-Za-z0-9_]*$/, "Must be a valid env var name.")
      .describe("Variable name, e.g. NEXT_PUBLIC_API_URL."),
    value: z.string().min(1).describe("The value to store. Never returned by any tool in this server."),
    target: z
      .array(z.enum(["production", "preview", "development"]))
      .min(1)
      .describe("REQUIRED, no default. Which environments this applies to."),
    type: z
      .enum(["sensitive", "encrypted"])
      .default("sensitive")
      .describe("'sensitive' (default) can never be read back by anyone, this token included. 'encrypted' can be decrypted by the token."),
    project: z.string().optional().describe("Project id or name. Defaults to VERCEL_PROJECT_ID if set."),
    comment: z.string().max(500).optional().describe("Context note stored alongside the variable."),
  },
  async ({ key, value, target, type, project, comment }) => {
    const control = controlKeyReason(key);
    if (control) return asText({ error: `Refused: ${key} ${control}. Set it by hand in the Vercel dashboard if you really mean it.` });
    if (target.includes("production") && !PROD_ENV_KEYS.has(key)) {
      return asText({ error: `Refused: ${key} is not in VERCEL_PROD_ENV_KEYS, so it can't be created in production from here. Use preview/development, or the dashboard.` });
    }
    const p = await writableProject(project);
    if (!p.ok) return asText({ error: p.error });
    const path = `/v10/projects/${encodeURIComponent(p.id)}/env`;

    const cur = await vercel("GET", path, { query: { decrypt: "false" } });
    if (!cur.ok) return asText({ error: cur.error });
    // A clash check over a partial listing proves nothing, so a paged listing refuses.
    if (cur.data?.pagination?.next) {
      return asText({ error: "Refused: the env listing is paginated, so this tool can't prove the key is new. Use the dashboard." });
    }
    const clash = envClash(cur.data?.envs ?? (Array.isArray(cur.data) ? cur.data : []), key, target);
    if (clash) {
      return asText({
        error: `Refused: ${key} already exists for ${(clash.target ?? []).join(", ")}. This tool never overwrites; change it in the Vercel dashboard.`,
      });
    }

    const body = { key, value, type, target, ...(comment ? { comment } : {}) };
    const rec = { tool: "set_env", project: p.name, key, target, type, value_len: value.length };

    // The dry-run plan must not leak the value either.
    const dry = gateWrite(
      "create env var",
      { method: "POST", path, body: { ...body, value: `[withheld — ${value.length} chars]` } },
      rec,
    );
    if (dry) return dry;

    // No `upsert` parameter at all: the spec documents only upsert=true, and without
    // it a key that appeared since the check gets Vercel's 403 "already exists".
    const r = await vercel("POST", path, { body });
    auditResult("set_env", rec, r);
    if (!r.ok) return asText({ error: r.error.split(value).join("[withheld]") });
    return asText({
      written: true,
      key,
      type,
      target,
      project: p.name,
      note: "Value stored. Redeploy for it to take effect.",
    });
  },
);


// ── Boot ─────────────────────────────────────────────────────────────────────

const transport = new StdioServerTransport();
await server.connect(transport);
console.error(
  "[vercel-mcp] ready (stdio). " +
    `token: ${TOKEN ? "set" : "MISSING"} | ` +
    `team: ${TEAM_ID || TEAM_SLUG || "personal"} | ` +
    `project: ${DEFAULT_PROJECT || "(none)"} | ` +
    `writes: ${writesLive() ? "LIVE" : "dry-run"}`,
);
