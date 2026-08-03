/**
 * JARVIS — multi-account, multi-provider Calendar MCP server (self-hosted).
 *
 * ONE server, N calendars, three provider types:
 *   google     — Google Calendar API v3      (personal Gmail, Workspace)   read+write
 *   microsoft  — Microsoft Graph             (Outlook.com, M365/school)    read+write
 *   ics        — published .ics subscription (iCloud, course schedule, …)  read only
 *
 * Every account is a row in config/calendar-accounts.json. Adding a second
 * Google account, or a school Outlook account, is a config entry plus one
 * `node get-token.mjs` — no code change. The tools read ACROSS accounts by
 * default and tag every event with the account it came from, so "am I free
 * Thursday at 3?" is answered against the union of every calendar at once —
 * the whole reason this exists instead of one connector per account.
 *
 * Transport: stdio. No inbound listener; only outbound HTTPS to Google/Microsoft
 * and the .ics feeds. Secrets never reach the model or the tool arguments.
 *
 * WRITE POSTURE (matches the LinkedIn seam):
 *   - Reads: always on.
 *   - Writes (create/update): DRY-RUN unless BOTH `CALENDAR_ALLOW_WRITE=1` AND
 *     the account is `writable: true` in config. Dry-run returns the exact
 *     payload it would have sent, and sends nothing.
 *   - Delete/cancel: NO VERB EXISTS. Cancelling on someone else's calendar is
 *     destructive and irreversible — it stays a human action. Same call the
 *     Calendly server made.
 */

import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";

import { loadConfig, resolveAccounts, allAccounts, authStatus, writeGate } from "./lib/accounts.mjs";
import * as google from "./lib/google.mjs";
import * as microsoft from "./lib/microsoft.mjs";
import * as icsfeed from "./lib/icsfeed.mjs";
import { parseWhen, mergeIntervals, invertIntervals, partsInTz, labelInTz, wallClockToUTC } from "./lib/time.mjs";

const PROVIDERS = { google, microsoft, ics: icsfeed };
const DAY_MS = 86400000;

function providerFor(account) {
  const p = PROVIDERS[account.provider];
  if (!p) throw new Error(`Account "${account.id}" has unknown provider "${account.provider}". Use google | microsoft | ics.`);
  return p;
}

function asText(value) {
  const text = typeof value === "string" ? value : JSON.stringify(value, null, 2);
  return { content: [{ type: "text", text }] };
}

/** Default read window: now → +14 days. */
function window(time_min, time_max, defaultDays = 14) {
  const from = parseWhen(time_min) ?? new Date();
  const to = parseWhen(time_max) ?? new Date(from.getTime() + defaultDays * DAY_MS);
  return { from, to };
}

/** Fan out a read across accounts; collect events + per-account errors. */
async function gather(accountIds, opts) {
  const accounts = resolveAccounts(accountIds);
  const events = [];
  const errors = [];
  const results = await Promise.all(
    accounts.map(async (a) => {
      try {
        const r = await providerFor(a).listEvents(a, opts);
        return { a, r };
      } catch (e) {
        return { a, r: { ok: false, error: `${a.id}: ${e.message}` } };
      }
    }),
  );
  for (const { a, r } of results) {
    if (!r.ok) { errors.push(r.error); continue; }
    events.push(...r.data);
    for (const err of r.errors ?? []) errors.push(err);
    if (!r.data.length && !(r.errors ?? []).length) {
      const st = authStatus(a);
      if (!st.authorized) errors.push(`${a.id}: ${st.why}`);
    }
  }
  events.sort((x, y) => String(x.start).localeCompare(String(y.start)));
  return { accounts, events, errors };
}

const server = new McpServer({ name: "calendar", version: "0.1.0" });

const accountsArg = z
  .array(z.string())
  .optional()
  .describe("Account ids from config/calendar-accounts.json. Omit to use EVERY enabled account (the normal case).");

// ── Discovery ────────────────────────────────────────────────────────────────

server.tool(
  "calendar_accounts",
  "List every configured calendar account (id, provider, address, timezone, writable) and whether each one is authorized yet. Start here — it tells you what's connected and what's still missing a token.",
  {},
  async () => {
    const cfg = loadConfig({ force: true });
    if (cfg.error) return asText({ error: cfg.error, config_file: cfg.file });
    const accounts = allAccounts().map((a) => ({
      id: a.id,
      provider: a.provider,
      address: a.address,
      label: a.label,
      enabled: a.enabled,
      writable: a.writable,
      timezone: a.timezone,
      calendars: a.calendars,
      purposes: a.purposes,
      auth: authStatus(a),
      ...(a.note ? { note: a.note } : {}),
    }));
    return asText({
      config_file: cfg.file,
      write_mode: process.env.CALENDAR_ALLOW_WRITE === "1" ? "LIVE (CALENDAR_ALLOW_WRITE=1)" : "dry-run (writes are simulated)",
      default_timezone: cfg.defaults?.timezone ?? "UTC",
      count: accounts.length,
      accounts,
    });
  },
);

server.tool(
  "calendar_list_calendars",
  "List the individual calendars inside each account (work, personal, subscribed, etc.) with their ids — use an id in config `calendars` or in create/update calls.",
  { accounts: accountsArg },
  async ({ accounts }) => {
    const list = resolveAccounts(accounts);
    const out = [];
    const errors = [];
    for (const a of list) {
      try {
        const r = await providerFor(a).listCalendars(a);
        if (r.ok) out.push(...r.data);
        else errors.push(r.error);
      } catch (e) {
        errors.push(`${a.id}: ${e.message}`);
      }
    }
    return asText({ count: out.length, calendars: out, ...(errors.length ? { errors } : {}) });
  },
);

// ── Reads ────────────────────────────────────────────────────────────────────

server.tool(
  "calendar_list_events",
  "Read events across ALL calendar accounts at once, merged and sorted by start time. Each event is tagged with the account it came from. Default window is now → +14 days.",
  {
    accounts: accountsArg,
    time_min: z.string().optional().describe("ISO 8601 or YYYY-MM-DD lower bound. Default: now."),
    time_max: z.string().optional().describe("ISO 8601 or YYYY-MM-DD upper bound. Default: 14 days out."),
    max: z.number().int().min(1).max(250).default(100).describe("Max events per account."),
    include_all_day: z.boolean().default(true).describe("Include all-day events."),
  },
  async ({ accounts, time_min, time_max, max, include_all_day }) => {
    const { from, to } = window(time_min, time_max);
    const { events, errors } = await gather(accounts, { timeMin: from, timeMax: to, max });
    const filtered = include_all_day ? events : events.filter((e) => !e.all_day);
    return asText({
      window: { from: from.toISOString(), to: to.toISOString() },
      count: filtered.length,
      events: filtered,
      ...(errors.length ? { errors } : {}),
    });
  },
);

server.tool(
  "calendar_search_events",
  "Search events by text across every account (title and location). Same merged output as calendar_list_events. Widen the window with time_min/time_max — the default sweep is 30 days back to 90 days ahead.",
  {
    query: z.string().min(1).describe("Text to match in the event title or location."),
    accounts: accountsArg,
    time_min: z.string().optional().describe("ISO 8601 or YYYY-MM-DD. Default: 30 days ago."),
    time_max: z.string().optional().describe("ISO 8601 or YYYY-MM-DD. Default: 90 days out."),
    max: z.number().int().min(1).max(250).default(50),
  },
  async ({ query, accounts, time_min, time_max, max }) => {
    const from = parseWhen(time_min) ?? new Date(Date.now() - 30 * DAY_MS);
    const to = parseWhen(time_max) ?? new Date(Date.now() + 90 * DAY_MS);
    const { events, errors } = await gather(accounts, { timeMin: from, timeMax: to, max, query });
    return asText({
      query,
      window: { from: from.toISOString(), to: to.toISOString() },
      count: events.length,
      events,
      ...(errors.length ? { errors } : {}),
    });
  },
);

server.tool(
  "calendar_free_busy",
  "Merged busy blocks across every account in a window — the union of every calendar, with overlapping meetings collapsed. Use it to answer 'am I actually free then?' when the answer depends on more than one account.",
  {
    time_min: z.string().describe("ISO 8601 or YYYY-MM-DD start of the window."),
    time_max: z.string().describe("ISO 8601 or YYYY-MM-DD end of the window."),
    accounts: accountsArg,
    all_day_blocks: z.boolean().default(false).describe("Treat all-day events as busy (default false — most are informational)."),
  },
  async ({ time_min, time_max, accounts, all_day_blocks }) => {
    const { from, to } = window(time_min, time_max);
    const { events, errors } = await gather(accounts, { timeMin: from, timeMax: to, max: 250 });
    const busy = busyIntervals(events, { all_day_blocks, buffer_minutes: 0 });
    return asText({
      window: { from: from.toISOString(), to: to.toISOString() },
      accounts_read: [...new Set(events.map((e) => e.account))],
      busy: busy.map((b) => ({ start: new Date(b.start).toISOString(), end: new Date(b.end).toISOString() })),
      ...(errors.length ? { errors } : {}),
    });
  },
);

server.tool(
  "calendar_find_slot",
  "Find open slots of a given length that are free on EVERY account at once, inside working hours. This is the multi-account payoff — it will not offer a time that collides with any connected calendar.",
  {
    duration_minutes: z.number().int().min(5).max(600).describe("How long the meeting needs to be."),
    time_min: z.string().optional().describe("Earliest acceptable start (ISO or YYYY-MM-DD). Default: now."),
    time_max: z.string().optional().describe("Latest acceptable end. Default: 14 days out."),
    accounts: accountsArg,
    timezone: z.string().optional().describe("IANA timezone for working hours, e.g. America/New_York. Default: the config default."),
    working_start: z.string().optional().describe("Earliest hour of day, HH:MM. Default from config (09:00)."),
    working_end: z.string().optional().describe("Latest hour of day, HH:MM. Default from config (20:00)."),
    days: z.array(z.string()).optional().describe('Allowed weekdays, e.g. ["Mon","Tue","Wed","Thu","Fri"]. Default from config.'),
    buffer_minutes: z.number().int().min(0).max(120).default(0).describe("Padding kept clear on both sides of existing events."),
    count: z.number().int().min(1).max(50).default(8).describe("How many slots to return."),
    all_day_blocks: z.boolean().default(false).describe("Treat all-day events as busy."),
  },
  async (p) => {
    const cfg = loadConfig();
    const wh = cfg.defaults?.working_hours ?? {};
    const tz = p.timezone || cfg.defaults?.timezone || "UTC";
    const start = p.working_start || wh.start || "09:00";
    const end = p.working_end || wh.end || "20:00";
    const days = p.days || wh.days || ["Mon", "Tue", "Wed", "Thu", "Fri"];

    const { from, to } = window(p.time_min, p.time_max);
    const { events, errors } = await gather(p.accounts, { timeMin: from, timeMax: to, max: 250 });
    const busy = busyIntervals(events, p);

    const slots = [];
    const durMs = p.duration_minutes * 60000;
    for (const win of workingWindows(from, to, { tz, start, end, days })) {
      for (const free of invertIntervals(busy, win.start, win.end)) {
        let cursor = free.start;
        while (free.end - cursor >= durMs && slots.length < p.count) {
          slots.push({
            start: new Date(cursor).toISOString(),
            end: new Date(cursor + durMs).toISOString(),
            local: `${labelInTz(new Date(cursor), tz)} → ${labelInTz(new Date(cursor + durMs), tz)}`,
          });
          cursor += durMs;
        }
      }
      if (slots.length >= p.count) break;
    }

    return asText({
      duration_minutes: p.duration_minutes,
      timezone: tz,
      working_hours: { start, end, days },
      searched: { from: from.toISOString(), to: to.toISOString() },
      accounts_checked: [...new Set(events.map((e) => e.account))],
      busy_blocks: busy.length,
      count: slots.length,
      slots,
      ...(errors.length ? { errors, warning: "One or more accounts failed to read — these slots may collide with a calendar that was not checked." } : {}),
    });
  },
);

// ── Writes (double-gated) ─────────────────────────────────────────────────────

const writeShape = {
  account: z.string().describe("Account id to write to (must be writable:true in config)."),
  calendar_id: z.string().optional().describe("Calendar id within the account. Default: the account's first configured calendar."),
  title: z.string().optional(),
  start: z.string().optional().describe("ISO 8601 start, e.g. 2026-08-05T15:00:00-04:00 (or ...Z)."),
  end: z.string().optional().describe("ISO 8601 end."),
  all_day: z.boolean().default(false),
  location: z.string().optional(),
  description: z.string().optional(),
  attendees: z.array(z.string().email()).optional().describe("Attendee emails. Inviting people sends them mail — only with Kenneth's explicit go-ahead."),
  timezone: z.string().optional().describe("IANA timezone for the start/end wall-clock times. Default: the account's."),
  notify_attendees: z.boolean().default(false).describe("Send invitation/update emails to attendees. Default false."),
};

async function runWrite(kind, p) {
  const [account] = resolveAccounts([p.account]);
  const gate = writeGate(account);
  const prov = providerFor(account);

  if (!gate.allowed) {
    const preview = account.provider === "google" ? google.buildBody(account, p, { partial: kind === "update" }) : p;
    return asText({
      dry_run: true,
      blocked_by: gate.reason,
      would: kind,
      account: account.id,
      calendar_id: p.calendar_id ?? account.calendars[0] ?? "primary",
      payload: preview,
      note: "Nothing was written. To go live: set the account writable:true in config/calendar-accounts.json AND setx CALENDAR_ALLOW_WRITE 1.",
    });
  }

  if (kind === "create" && (!p.title || !p.start || !p.end)) {
    return asText({ error: "create needs title, start and end." });
  }
  if (kind === "update" && !p.event_id) return asText({ error: "update needs event_id." });

  const r = kind === "create" ? await prov.createEvent(account, p) : await prov.updateEvent(account, p);
  if (!r.ok) return asText({ error: r.error });
  return asText({ written: true, action: kind, event: r.data });
}

server.tool(
  "calendar_create_event",
  "Create an event on one account. DRY-RUN by default: unless CALENDAR_ALLOW_WRITE=1 and the account is writable:true, this returns the exact payload it would have sent and writes nothing.",
  writeShape,
  (p) => runWrite("create", p),
);

server.tool(
  "calendar_update_event",
  "Update/reschedule an existing event (pass event_id from a read tool). Same dry-run gate as create. There is deliberately NO delete tool — cancelling is a human action.",
  { ...writeShape, event_id: z.string().describe("Event id from calendar_list_events / calendar_search_events.") },
  (p) => runWrite("update", p),
);

// ── Busy/working-hours math ───────────────────────────────────────────────────

function busyIntervals(events, { all_day_blocks = false, buffer_minutes = 0 } = {}) {
  const buf = (buffer_minutes ?? 0) * 60000;
  const iv = [];
  for (const e of events) {
    if (e.status === "cancelled") continue;
    if (e.transparent) continue; // marked "free" / not blocking
    if (e.all_day && !all_day_blocks) continue;
    const s = new Date(e.start).getTime();
    const en = new Date(e.end ?? e.start).getTime();
    if (!Number.isFinite(s) || !Number.isFinite(en)) continue;
    iv.push({ start: s - buf, end: Math.max(en, s + 60000) + buf });
  }
  return mergeIntervals(iv);
}

/** Working-hour windows (in `tz`) intersected with [from,to]. */
function workingWindows(from, to, { tz, start, end, days }) {
  const [sh, sm] = start.split(":").map(Number);
  const [eh, em] = end.split(":").map(Number);
  const allowed = new Set(days.map((d) => d.slice(0, 3).toLowerCase()));
  const out = [];

  // Walk day-by-day in the target zone, starting one day early for tz skew.
  let cursor = new Date(from.getTime() - DAY_MS);
  const limit = to.getTime() + DAY_MS;
  let guard = 0;
  while (cursor.getTime() < limit && guard++ < 400) {
    const p = partsInTz(cursor, tz);
    if (allowed.has(p.weekday.slice(0, 3).toLowerCase())) {
      const ws = wallClockToUTC(p.year, p.month, p.day, sh, sm, 0, tz).getTime();
      const we = wallClockToUTC(p.year, p.month, p.day, eh, em, 0, tz).getTime();
      const s = Math.max(ws, from.getTime());
      const e = Math.min(we, to.getTime());
      if (e > s) out.push({ start: s, end: e });
    }
    cursor = new Date(cursor.getTime() + DAY_MS);
  }
  return out.sort((a, b) => a.start - b.start);
}

// ── Boot ──────────────────────────────────────────────────────────────────────

const cfg = loadConfig();
if (cfg.error) console.error(`[calendar-mcp] config problem: ${cfg.error}`);
const enabled = allAccounts().filter((a) => a.enabled);
console.error(
  `[calendar-mcp] ready (stdio). ${enabled.length} account(s): ` +
    (enabled.map((a) => `${a.id}[${a.provider}]`).join(", ") || "none configured") +
    ` | writes: ${process.env.CALENDAR_ALLOW_WRITE === "1" ? "LIVE" : "dry-run"}`,
);

const transport = new StdioServerTransport();
await server.connect(transport);
