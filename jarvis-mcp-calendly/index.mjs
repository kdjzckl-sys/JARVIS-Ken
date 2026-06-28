/**
 * JARVIS — Calendly MCP server (self-hosted, Kenneth-owned)
 *
 * Calendly ships no official MCP server, so rather than pull a random
 * community package (supply-chain risk — CLAUDE.md §6), this is a thin,
 * auditable stdio server over Calendly's REST API v2.
 *
 * Transport: stdio (launched by .mcp.json via `node index.mjs`). No network
 * listener, no inbound surface — it only makes outbound HTTPS calls to
 * api.calendly.com with the personal access token from the environment.
 *
 * Auth: CALENDLY_TOKEN env var (a Calendly Personal Access Token). The token
 * never appears in args or logs.
 *
 * Posture: READ-heavy. The only write tool is `calendly_create_scheduling_link`,
 * which mints a single-use booking link — a non-destructive, safe-to-run-
 * overnight action. NO cancel/delete tool is exposed by design; cancelling a
 * booking is destructive and stays a human action.
 *
 * Setup:
 *   1. cp .env.example .env   (or set CALENDLY_TOKEN as a user env var)
 *   2. npm install
 *   3. wired in repo-root .mcp.json as the `calendly` server
 *
 * Tools:
 *   calendly_whoami                  - current user URI, scheduling URL, org   (read)
 *   calendly_list_event_types        - your bookable meeting types             (read)
 *   calendly_list_scheduled_events   - upcoming/past bookings on your calendar (read)
 *   calendly_event_invitees          - who booked a given event + their answers(read)
 *   calendly_availability_schedules  - your weekly availability rules          (read)
 *   calendly_create_scheduling_link  - mint a single-use booking link          (safe write)
 */

import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";

// ── Config ──────────────────────────────────────────────────────────────────

const TOKEN = process.env.CALENDLY_TOKEN ?? "";
const BASE = "https://api.calendly.com";

if (!TOKEN) {
  console.error(
    "[calendly-mcp] CALENDLY_TOKEN is not set. The server will start but every " +
      "tool call will return an auth error. Set CALENDLY_TOKEN (a Calendly " +
      "Personal Access Token) in the environment.",
  );
}

// ── REST helper ───────────────────────────────────────────────────────────────

/**
 * Call the Calendly API. Returns { ok, data } on 2xx, or { ok:false, error }
 * on any failure. Never throws — the model gets a clean error string, never a
 * stack trace, and the token never reaches the response.
 */
async function calendly(method, pathOrUrl, { query, body } = {}) {
  if (!TOKEN) return { ok: false, error: "CALENDLY_TOKEN is not configured on the server." };

  let url = pathOrUrl.startsWith("http") ? pathOrUrl : BASE + pathOrUrl;
  if (query) {
    const qs = new URLSearchParams();
    for (const [k, v] of Object.entries(query)) {
      if (v !== undefined && v !== null && v !== "") qs.set(k, String(v));
    }
    const s = qs.toString();
    if (s) url += (url.includes("?") ? "&" : "?") + s;
  }

  const controller = new AbortController();
  const timeout = setTimeout(() => controller.abort(), 15000);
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
    let json;
    try { json = text ? JSON.parse(text) : {}; } catch { json = { raw: text }; }

    if (!res.ok) {
      // Surface Calendly's error title/message but nothing about the token.
      const title = json?.title ?? json?.message ?? res.statusText;
      const detail = json?.message ?? json?.details ?? "";
      return { ok: false, error: `Calendly ${res.status}: ${title}${detail ? ` — ${detail}` : ""}` };
    }
    return { ok: true, data: json };
  } catch (e) {
    if (e?.name === "AbortError") return { ok: false, error: "Calendly request timed out after 15s." };
    return { ok: false, error: `Calendly request failed: ${e?.message ?? "unknown error"}` };
  } finally {
    clearTimeout(timeout);
  }
}

/** Wrap any value as an MCP text result (pretty JSON). */
function asText(value) {
  const text = typeof value === "string" ? value : JSON.stringify(value, null, 2);
  return { content: [{ type: "text", text }] };
}

/** Resolve the current user's URI once, caching it for the process lifetime. */
let _meCache = null;
async function getMe() {
  if (_meCache) return _meCache;
  const r = await calendly("GET", "/users/me");
  if (!r.ok) return r;
  _meCache = { ok: true, data: r.data?.resource ?? r.data };
  return _meCache;
}

// ── MCP server ────────────────────────────────────────────────────────────────

const server = new McpServer({ name: "calendly", version: "0.1.0" });

server.tool(
  "calendly_whoami",
  "Get the authenticated Calendly user — their user URI (needed by other tools), name, scheduling URL, timezone, and organization URI.",
  {},
  async () => {
    const me = await getMe();
    if (!me.ok) return asText({ error: me.error });
    const u = me.data;
    return asText({
      user_uri: u?.uri,
      name: u?.name,
      scheduling_url: u?.scheduling_url,
      timezone: u?.timezone,
      organization: u?.current_organization,
    });
  },
);

server.tool(
  "calendly_list_event_types",
  "List the bookable meeting types (event types) for the current user — names, durations, and the scheduling URL for each. Use the event type URI with calendly_create_scheduling_link.",
  { active_only: z.boolean().default(true).describe("Only return active event types (default true).") },
  async ({ active_only }) => {
    const me = await getMe();
    if (!me.ok) return asText({ error: me.error });
    const r = await calendly("GET", "/event_types", {
      query: { user: me.data?.uri, active: active_only ? "true" : undefined, count: 100 },
    });
    if (!r.ok) return asText({ error: r.error });
    const items = (r.data?.collection ?? []).map((e) => ({
      name: e.name,
      uri: e.uri,
      duration_min: e.duration,
      active: e.active,
      scheduling_url: e.scheduling_url,
      kind: e.kind,
    }));
    return asText({ count: items.length, event_types: items });
  },
);

server.tool(
  "calendly_list_scheduled_events",
  "List scheduled (booked) events on the current user's calendar. Filter by status and a time window. Returns who/when/status and the event URI (pass its UUID to calendly_event_invitees).",
  {
    status: z.enum(["active", "canceled"]).optional().describe("Filter by event status."),
    min_start_time: z.string().optional().describe("ISO 8601 lower bound, e.g. 2026-06-27T00:00:00Z."),
    max_start_time: z.string().optional().describe("ISO 8601 upper bound."),
    count: z.number().int().min(1).max(100).default(20).describe("Max events to return (default 20)."),
  },
  async ({ status, min_start_time, max_start_time, count }) => {
    const me = await getMe();
    if (!me.ok) return asText({ error: me.error });
    const r = await calendly("GET", "/scheduled_events", {
      query: { user: me.data?.uri, status, min_start_time, max_start_time, count, sort: "start_time:asc" },
    });
    if (!r.ok) return asText({ error: r.error });
    const items = (r.data?.collection ?? []).map((e) => ({
      uri: e.uri,
      name: e.name,
      status: e.status,
      start_time: e.start_time,
      end_time: e.end_time,
      location: e.location?.type ?? e.location?.location ?? null,
      invitees_counter: e.invitees_counter,
    }));
    return asText({ count: items.length, events: items });
  },
);

server.tool(
  "calendly_event_invitees",
  "List the invitees of a single scheduled event — names, emails, status, and their answers to your booking questions. Takes the event UUID (the last path segment of a scheduled-event URI).",
  { event_uuid: z.string().min(8).describe("The scheduled event UUID, e.g. from a scheduled-event URI's last segment.") },
  async ({ event_uuid }) => {
    const safe = event_uuid.replace(/[^a-zA-Z0-9-]/g, "");
    if (!safe) return asText({ error: "Invalid event_uuid." });
    const r = await calendly("GET", `/scheduled_events/${safe}/invitees`, { query: { count: 100 } });
    if (!r.ok) return asText({ error: r.error });
    const items = (r.data?.collection ?? []).map((i) => ({
      name: i.name,
      email: i.email,
      status: i.status,
      timezone: i.timezone,
      questions_and_answers: (i.questions_and_answers ?? []).map((qa) => ({ q: qa.question, a: qa.answer })),
      created_at: i.created_at,
    }));
    return asText({ count: items.length, invitees: items });
  },
);

server.tool(
  "calendly_availability_schedules",
  "Get the current user's weekly availability rules (the recurring hours behind their event types).",
  {},
  async () => {
    const me = await getMe();
    if (!me.ok) return asText({ error: me.error });
    const r = await calendly("GET", "/user_availability_schedules", { query: { user: me.data?.uri } });
    if (!r.ok) return asText({ error: r.error });
    const items = (r.data?.collection ?? []).map((s) => ({
      name: s.name,
      timezone: s.timezone,
      default: s.default,
      rules: s.rules,
    }));
    return asText({ count: items.length, schedules: items });
  },
);

server.tool(
  "calendly_create_scheduling_link",
  "Mint a single-use scheduling link for one of your event types so a prospect can book exactly once. Non-destructive. Pass an event type URI from calendly_list_event_types.",
  {
    event_type_uri: z.string().url().describe("The event type URI (owner), e.g. https://api.calendly.com/event_types/AAA."),
  },
  async ({ event_type_uri }) => {
    const r = await calendly("POST", "/scheduling_links", {
      body: { max_event_count: 1, owner: event_type_uri, owner_type: "EventType" },
    });
    if (!r.ok) return asText({ error: r.error });
    const res = r.data?.resource ?? r.data;
    return asText({ booking_url: res?.booking_url, owner: res?.owner, max_event_count: res?.max_event_count });
  },
);

// ── Boot ──────────────────────────────────────────────────────────────────────

const transport = new StdioServerTransport();
await server.connect(transport);
console.error("[calendly-mcp] ready (stdio). Tools: whoami, list_event_types, list_scheduled_events, event_invitees, availability_schedules, create_scheduling_link");
