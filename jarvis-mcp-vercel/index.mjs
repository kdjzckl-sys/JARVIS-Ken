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
 *
 * Transport: stdio (launched by .mcp.json via `node index.mjs`). No network
 * listener, no inbound surface — outbound HTTPS to api.vercel.com only.
 *
 * Auth: VERCEL_TOKEN env var (a Vercel Access Token). Scope it to a single
 * project when you mint it. The token never appears in args, logs, or results.
 *
 * Posture:
 *   - READ-heavy. Reads are always live.
 *   - Writes (redeploy / promote / rollback / set_env) are DRY-RUN unless
 *     VERCEL_ALLOW_WRITE=1. Dry-run returns the exact payload it would send.
 *   - NO delete/cancel tools are exposed by design (no delete deployment, no
 *     delete project, no delete env var). Destructive stays a human action.
 *   - ENV VAR VALUES ARE NEVER RETURNED. `vercel_list_env` reports names and
 *     metadata only, always, with no flag to override. An MCP that can dump
 *     production secrets into a transcript is not worth the convenience.
 *
 * Setup:
 *   1. setx VERCEL_TOKEN "..."   (user env var, so scheduled runs inherit it)
 *   2. npm install
 *   3. wired in repo-root .mcp.json as the `vercel` server
 *   See SETUP.md.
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
 * Tools (write — dry-run unless VERCEL_ALLOW_WRITE=1):
 *   vercel_redeploy           - redeploy an existing deployment
 *   vercel_promote            - promote a deployment to production
 *   vercel_rollback           - roll production back to a previous deployment
 *   vercel_set_env            - create/update a project env var
 */

import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";

// ── Config ───────────────────────────────────────────────────────────────────

const TOKEN = process.env.VERCEL_TOKEN ?? "";
const TEAM_ID = process.env.VERCEL_TEAM_ID ?? "";
const TEAM_SLUG = process.env.VERCEL_TEAM_SLUG ?? "";
const DEFAULT_PROJECT = process.env.VERCEL_PROJECT_ID ?? "";
const BASE = "https://api.vercel.com";
const TIMEOUT_MS = 20000;

/** Writes only leave dry-run when this is exactly "1". Fail closed. */
const writesLive = () => process.env.VERCEL_ALLOW_WRITE === "1";

if (!TOKEN) {
  console.error(
    "[vercel-mcp] VERCEL_TOKEN is not set. The server will start but every " +
      "tool call will return an auth error. Mint a token at " +
      "vercel.com/account/tokens (scope it to one project, omit the expiry) " +
      "and set it with: setx VERCEL_TOKEN \"...\"",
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
      error:
        "VERCEL_TOKEN is not configured on the server. Mint one at vercel.com/account/tokens and set it via setx.",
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

/**
 * Belt-and-braces: strip the bearer token from any string that is about to
 * leave this process, in case an upstream error echoes it back.
 */
function redact(s) {
  if (!TOKEN || typeof s !== "string") return s;
  return s.split(TOKEN).join("[REDACTED]");
}

/** Wrap any value as an MCP text result (pretty JSON), token-redacted. */
function asText(value) {
  const text = typeof value === "string" ? value : JSON.stringify(value, null, 2);
  return { content: [{ type: "text", text: redact(text) }] };
}

/** Path segments come from the model — keep them to a safe charset. */
function seg(v, label) {
  const safe = String(v ?? "").trim();
  if (!safe || !/^[A-Za-z0-9._~-]+$/.test(safe)) {
    return { ok: false, error: `Invalid ${label}: must be a plain id/name (letters, digits, . _ ~ -).` };
  }
  return { ok: true, value: encodeURIComponent(safe) };
}

/** Deployment ids may be a bare id OR a hostname (my-app-abc.vercel.app). */
function depSeg(v) {
  const safe = String(v ?? "").trim().replace(/^https?:\/\//, "").replace(/\/.*$/, "");
  if (!safe || !/^[A-Za-z0-9._~-]+$/.test(safe)) {
    return { ok: false, error: "Invalid deployment id/url: pass a deployment id or its .vercel.app hostname." };
  }
  return { ok: true, value: encodeURIComponent(safe) };
}

/** Resolve the project for a call: explicit arg wins, else VERCEL_PROJECT_ID. */
function resolveProject(explicit) {
  const p = explicit || DEFAULT_PROJECT;
  if (!p) {
    return {
      ok: false,
      error:
        "No project specified and VERCEL_PROJECT_ID is not set. Pass `project`, or set a default with setx VERCEL_PROJECT_ID.",
    };
  }
  return seg(p, "project");
}

/** ms epoch → ISO, tolerating already-ISO and missing values. */
function iso(v) {
  if (v === undefined || v === null || v === "") return null;
  if (typeof v === "string" && v.includes("-")) return v;
  const n = Number(v);
  return Number.isFinite(n) ? new Date(n).toISOString() : null;
}

/**
 * Log payloads are the single biggest token risk in this server — a failed
 * Next.js build emits megabytes. Cap lines and per-line length, and say so.
 */
const MAX_LOG_LINES = 200;
const MAX_LINE_CHARS = 500;

function trimLogLines(lines) {
  const total = lines.length;
  const kept = lines.slice(-MAX_LOG_LINES).map((l) => {
    const s = typeof l === "string" ? l : JSON.stringify(l);
    return s.length > MAX_LINE_CHARS ? `${s.slice(0, MAX_LINE_CHARS)}… [line truncated]` : s;
  });
  return {
    lines: kept,
    returned: kept.length,
    total,
    truncated: total > kept.length,
    note:
      total > kept.length
        ? `Showing the last ${kept.length} of ${total} lines (oldest dropped). Narrow with \`limit\` or \`since\`.`
        : undefined,
  };
}

/** Deployment events come back as a JSON array or as NDJSON. Handle both. */
function parseEvents(text) {
  const t = (text ?? "").trim();
  if (!t) return [];
  try {
    const j = JSON.parse(t);
    if (Array.isArray(j)) return j;
    if (Array.isArray(j?.events)) return j.events;
    return [j];
  } catch {
    return t
      .split("\n")
      .map((l) => l.trim())
      .filter(Boolean)
      .map((l) => { try { return JSON.parse(l); } catch { return { text: l }; } });
  }
}

/** One deployment event → one readable log line. */
function eventLine(e) {
  const when = iso(e?.created ?? e?.date) ?? "";
  const payloadText =
    typeof e?.payload?.text === "string" ? e.payload.text
    : typeof e?.text === "string" ? e.text
    : typeof e?.payload === "string" ? e.payload
    : "";
  const type = e?.type ? `[${e.type}]` : "";
  return `${when} ${type} ${String(payloadText).replace(/\s+$/, "")}`.trim();
}

/** Shape a deployment record down to the fields that actually get read. */
function slimDeployment(d) {
  return {
    id: d?.uid ?? d?.id,
    url: d?.url ? `https://${d.url}` : null,
    name: d?.name,
    state: d?.state ?? d?.readyState,
    target: d?.target ?? null,
    created: iso(d?.created ?? d?.createdAt),
    ready: iso(d?.ready ?? d?.readyAt),
    creator: d?.creator?.username ?? d?.creator?.email ?? null,
    branch: d?.meta?.githubCommitRef ?? d?.meta?.gitBranch ?? null,
    commit_sha: d?.meta?.githubCommitSha ?? null,
    commit_message: d?.meta?.githubCommitMessage ?? null,
    inspector_url: d?.inspectorUrl ?? null,
  };
}

/**
 * The write gate. Returns a dry-run result object when writes are disabled, or
 * null when the caller should proceed. Fail closed: anything other than
 * VERCEL_ALLOW_WRITE=1 is a dry run.
 */
function gateWrite(action, plan) {
  if (writesLive()) return null;
  return asText({
    dry_run: true,
    action,
    would_send: plan,
    wrote: "nothing",
    note: "Writes are disabled. To go live: setx VERCEL_ALLOW_WRITE 1 and restart Claude Code (env is read at server launch).",
  });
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
      latest_production: (p?.targets?.production && slimDeployment(p.targets.production)) ?? null,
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
    return asText({ count: items.length, deployments: items });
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
    return asText({
      ...slimDeployment(x),
      aliases: x?.alias ?? [],
      alias_assigned: x?.aliasAssigned ?? null,
      build_error: x?.errorMessage ?? x?.errorCode ?? null,
      regions: x?.regions ?? null,
      project_id: x?.projectId ?? null,
    });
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

    const events = parseEvents(r.text);
    const lines = events.map(eventLine).filter((l) => l && l.length > 1);
    const out = trimLogLines(lines);
    return asText({ deployment, kind: "build", ...out });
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

    const rows = parseEvents(r.text);
    const lines = rows.map((e) => {
      if (typeof e?.message === "string") {
        return `${iso(e.timestamp ?? e.timestampInMs) ?? ""} [${e.level ?? e.source ?? "log"}] ${e.message}`.trim();
      }
      return eventLine(e);
    });
    const out = trimLogLines(lines.filter((l) => l && l.length > 1));
    return asText({ deployment, kind: "runtime", ...out });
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

    // decrypt is pinned false; values are then stripped again below regardless.
    const r = await vercel("GET", `/v10/projects/${p.value}/env`, { query: { decrypt: "false" } });
    if (!r.ok) return asText({ error: r.error });

    let envs = r.data?.envs ?? (Array.isArray(r.data) ? r.data : []);
    if (target) envs = envs.filter((e) => (e?.target ?? []).includes(target));

    const items = envs.map((e) => ({
      id: e?.id,
      key: e?.key,
      type: e?.type,
      target: e?.target ?? [],
      git_branch: e?.gitBranch ?? null,
      comment: e?.comment ?? null,
      updated: iso(e?.updatedAt),
      // Deliberate: the value is dropped here and never reaches the model.
      value: "[REDACTED — this server never returns env var values]",
    }));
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

// ---------- writes (dry-run unless VERCEL_ALLOW_WRITE=1) ----------

server.tool(
  "vercel_redeploy",
  "Redeploy an existing deployment, inheriting its settings and env vars. Use this to retry a failed build or to rebuild after changing an env var. DRY-RUN unless VERCEL_ALLOW_WRITE=1.",
  {
    deployment: z.string().min(3).describe("The deployment id to redeploy."),
    name: z.string().min(1).describe("The project name for the new deployment (required by Vercel)."),
    target: z.enum(["production", "staging"]).optional().describe("Deploy target. Omit for a preview deployment."),
  },
  async ({ deployment, name, target }) => {
    const d = depSeg(deployment);
    if (!d.ok) return asText({ error: d.error });
    const body = { deploymentId: d.value, name, ...(target ? { target } : {}) };

    const dry = gateWrite("redeploy", { method: "POST", path: "/v13/deployments", body });
    if (dry) return dry;

    const r = await vercel("POST", "/v13/deployments", { body });
    if (!r.ok) return asText({ error: r.error });
    return asText({ redeployed: true, ...slimDeployment(r.data) });
  },
);

server.tool(
  "vercel_promote",
  "Promote an existing deployment to production. DRY-RUN unless VERCEL_ALLOW_WRITE=1.",
  {
    deployment: z.string().min(3).describe("The deployment id to promote."),
    project: z.string().optional().describe("Project id or name. Defaults to VERCEL_PROJECT_ID if set."),
  },
  async ({ deployment, project }) => {
    const p = resolveProject(project);
    if (!p.ok) return asText({ error: p.error });
    const d = depSeg(deployment);
    if (!d.ok) return asText({ error: d.error });
    const path = `/v10/projects/${p.value}/promote/${d.value}`;

    const dry = gateWrite("promote to production", { method: "POST", path });
    if (dry) return dry;

    const r = await vercel("POST", path);
    if (!r.ok) return asText({ error: r.error });
    return asText({ promoted: true, deployment, project: project || DEFAULT_PROJECT, response: r.data });
  },
);

server.tool(
  "vercel_rollback",
  "Roll production back to a previous deployment. The incident tool — use when a bad deploy is live. DRY-RUN unless VERCEL_ALLOW_WRITE=1.",
  {
    deployment: z.string().min(3).describe("The known-good deployment id to roll back to."),
    project: z.string().optional().describe("Project id or name. Defaults to VERCEL_PROJECT_ID if set."),
    reason: z.string().max(200).optional().describe("Short description recorded on the rollback."),
  },
  async ({ deployment, project, reason }) => {
    const p = resolveProject(project);
    if (!p.ok) return asText({ error: p.error });
    const d = depSeg(deployment);
    if (!d.ok) return asText({ error: d.error });
    const path = `/v1/projects/${p.value}/rollback/${d.value}`;

    const dry = gateWrite("roll production back", { method: "POST", path, query: { description: reason } });
    if (dry) return dry;

    const r = await vercel("POST", path, { query: { description: reason } });
    if (!r.ok) return asText({ error: r.error });
    return asText({ rollback_requested: true, deployment, project: project || DEFAULT_PROJECT, response: r.data });
  },
);

server.tool(
  "vercel_set_env",
  "Create or update a project environment variable. The value is written to Vercel and never echoed back. Existing keys are upserted. DRY-RUN unless VERCEL_ALLOW_WRITE=1. Note: env changes only reach production after a redeploy.",
  {
    key: z.string().min(1).max(256).regex(/^[A-Za-z_][A-Za-z0-9_]*$/, "Must be a valid env var name.").describe("Variable name, e.g. NEXT_PUBLIC_API_URL."),
    value: z.string().min(1).describe("The value to store. Never returned by any tool in this server."),
    target: z.array(z.enum(["production", "preview", "development"])).min(1).default(["production", "preview", "development"]).describe("Which environments this applies to."),
    type: z.enum(["encrypted", "plain", "sensitive"]).default("encrypted").describe("Storage type. 'encrypted' is the safe default; 'sensitive' is write-only in the dashboard too."),
    project: z.string().optional().describe("Project id or name. Defaults to VERCEL_PROJECT_ID if set."),
    comment: z.string().max(500).optional().describe("Context note stored alongside the variable."),
  },
  async ({ key, value, target, type, project, comment }) => {
    const p = resolveProject(project);
    if (!p.ok) return asText({ error: p.error });
    const path = `/v10/projects/${p.value}/env`;
    const body = { key, value, type, target, ...(comment ? { comment } : {}) };

    // The dry-run plan must not leak the value either.
    const dry = gateWrite("set env var", {
      method: "POST",
      path,
      query: { upsert: "true" },
      body: { ...body, value: `[withheld — ${value.length} chars]` },
    });
    if (dry) return dry;

    const r = await vercel("POST", path, { query: { upsert: "true" }, body });
    if (!r.ok) return asText({ error: r.error });
    return asText({
      written: true,
      key,
      type,
      target,
      project: project || DEFAULT_PROJECT,
      note: "Value stored. Redeploy for it to take effect in production.",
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

export { parseEvents, eventLine, trimLogLines, slimDeployment, seg, depSeg, iso, redact, MAX_LOG_LINES, MAX_LINE_CHARS };
