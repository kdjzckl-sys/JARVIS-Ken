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
import { parseWhen, invertIntervals, labelInTz } from "./lib/time.mjs";
import { busyIntervals, workingWindows } from "./lib/slots.mjs";
import { extractJoin, classify, splitCurrentNext } from "./lib/meeting.mjs";
import { sanitizeResult, newNonce, untrustedNote } from "./lib/untrusted.mjs";
import { readLedger, watchDir } from "./lib/watch.mjs";
import { runPass } from "./watch.mjs";
import {
  renderSchedule,
  MAX_LISTED_DAYS,
  parseLocalDate,
  startOfLocalDay,
  addLocalDays,
} from "./lib/schedule.mjs";

const PROVIDERS = { google, microsoft, ics: icsfeed };
const DAY_MS = 86400000;
const MIN_MS = 60000;

/**
 * The adapters carry extra raw material (description, attendee addresses,
 * conference blobs) purely so lib/meeting.mjs can find a join link. The classic
 * read tools drop it, so their output shape is exactly what it always was and
 * agendas/descriptions never land in the model's context by accident.
 */
const JOIN_RAW_KEYS = [
  "description",
  "attendee_list",
  "hangout_link",
  "conference",
  "online_meeting",
  "online_meeting_url",
  "online_meeting_provider",
];
function slim(event) {
  const out = { ...event };
  for (const k of JOIN_RAW_KEYS) delete out[k];
  return out;
}

/** The partial-failure line every merged read shares. */
const READ_WARNING =
  "One or more accounts failed to read — an unreadable calendar is NOT an empty calendar. A meeting on it will not appear here.";

function providerFor(account) {
  const p = PROVIDERS[account.provider];
  if (!p) throw new Error(`Account "${account.id}" has unknown provider "${account.provider}". Use google | microsoft | ics.`);
  return p;
}

/**
 * THE OUTPUT BOUNDARY for third-party text.
 *
 * Every tool result goes through `sanitizeResult` (lib/untrusted.mjs) before it
 * becomes model context: attacker-controlled event fields (title, location,
 * organizer, description, url, attendee addresses, and the join url / passcode /
 * dial-in that extractJoin scrapes out of a description) are stripped of
 * control / zero-width / bidi characters and wrapped in a per-result nonce'd
 * fence, with a `_untrusted_note` legend telling the model it is data, not
 * instructions. Doing it here — not per-tool — means every tool that emits event
 * text is covered, including the two meeting tools and anything added later.
 *
 * `sanitize: false` is ONLY for payloads composed entirely of the caller's own
 * tool arguments (the write dry-run preview). There is no provider data in those,
 * and fencing them would misrepresent Kenneth's own text as third-party.
 */
function asText(value, { sanitize = true } = {}) {
  const payload = sanitize ? sanitizeResult(value) : value;
  const text = typeof payload === "string" ? payload : JSON.stringify(payload, null, 2);
  return { content: [{ type: "text", text }] };
}

/** Default read window: now → +14 days. */
function window(time_min, time_max, defaultDays = 14) {
  const from = parseWhen(time_min) ?? new Date();
  const to = parseWhen(time_max) ?? new Date(from.getTime() + defaultDays * DAY_MS);
  return { from, to };
}

/**
 * Fan out a read across accounts; collect events + per-account errors.
 *
 * NOT CONFIGURED is kept separate from ERRORS on purpose. A feed slot that has
 * never had its URL set is a calendar Kenneth hasn't connected — saying so once,
 * quietly, is right. An account that IS connected and failed to read is the
 * dangerous case, because an unreadable calendar looks exactly like an empty
 * one; that keeps the loud warning. Collapsing the two would either bury a real
 * outage among four "set this env var" lines, or cry wolf on every read until
 * every slot is filled.
 */
async function gather(accountIds, opts) {
  const all = resolveAccounts(accountIds);

  // An ICS slot with no URL set is skipped before the provider is called —
  // otherwise it reports through two different paths (the adapter's own error
  // and the empty-result auth check) for the same missing env var.
  const notConfigured = [];
  const accounts = [];
  for (const a of all) {
    if (a.provider === "ics" && !(a.url_env && process.env[a.url_env])) {
      notConfigured.push(`${a.id} (${a.label}): not connected yet — setx ${a.url_env ?? "CAL_ICS_<NAME>"} "<https://…ics>"`);
      continue;
    }
    accounts.push(a);
  }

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
    // An account that was NEVER connected reports as not-configured no matter
    // which of the three routes surfaces it — the adapter returning ok:false,
    // the adapter returning a soft `errors` array, or a silent empty read.
    // Classifying at only one of them is why the google accounts kept raising
    // the "unreadable calendar" alarm for a token that was simply never issued.
    // Connected-and-now-failing stays loud: that IS an incident.
    const st = authStatus(a);
    const neverConnected = !st.authorized && st.never_authorized === true;
    const soft = r.ok ? (r.errors ?? []) : [];

    if (!r.ok) {
      if (neverConnected) notConfigured.push(`${a.id} (${a.label}): ${st.why}`);
      else errors.push(r.error);
      continue;
    }

    events.push(...r.data);

    if (soft.length) {
      if (neverConnected) notConfigured.push(`${a.id} (${a.label}): ${st.why}`);
      else for (const err of soft) errors.push(err);
      continue;
    }

    if (!r.data.length && !st.authorized) {
      if (neverConnected) notConfigured.push(`${a.id} (${a.label}): ${st.why}`);
      else errors.push(`${a.id}: ${st.why}`);
    }
  }
  events.sort((x, y) => String(x.start).localeCompare(String(y.start)));
  return { accounts, events, errors, notConfigured };
}

/** The trailing block every merged read shares: real failures loud, unset slots quiet. */
function readNotes({ errors = [], notConfigured = [] } = {}) {
  return {
    ...(errors.length ? { errors, warning: READ_WARNING } : {}),
    ...(notConfigured.length ? { not_configured: notConfigured } : {}),
  };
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

// ── Change tracking ──────────────────────────────────────────────────────────

server.tool(
  "calendar_changes",
  "What CHANGED across the calendars — events added, cancelled, moved or edited since the last check. Use this for 'what's new/different on my calendar?', 'did anything move?', or before a planning pass. A merged read shows what IS scheduled; only this shows what changed. Runs a fresh poll by default.",
  {
    accounts: accountsArg,
    poll: z
      .boolean()
      .default(true)
      .describe("Poll every account now and diff against the last snapshot. Set false to just read the recorded history without any network calls."),
    since: z
      .string()
      .optional()
      .describe("ISO 8601 timestamp — only report changes DETECTED at or after this. Omit for everything recent."),
    limit: z.number().int().min(1).max(500).default(100).describe("Max history rows to return."),
    days: z.number().int().min(1).max(365).default(45).describe("How far AHEAD to watch."),
    back: z.number().int().min(0).max(90).default(7).describe("How far BACK to watch."),
  },
  async ({ accounts, poll, since, limit, days, back }) => {
    let pass = null;
    if (poll) {
      try {
        pass = await runPass({ accounts, days, back });
      } catch (e) {
        return asText({ error: `Change poll failed: ${e?.message ?? "unknown"}`, watch_dir: watchDir() });
      }
    }

    const history = readLedger({ since, limit });

    return asText({
      // `detected` is when WE noticed, never when the change was made. An .ics
      // feed carries no change timestamp and no push, so the only honest claim
      // is observation time. See lib/watch.mjs for the freshness ceiling.
      _timing_note:
        "`detected` is when this watcher OBSERVED the change, not when it was made. ICS feeds have no push and no change stamp, so the lag is the publisher's refresh interval plus the poll gap.",
      watch_dir: watchDir(),
      ...(pass
        ? {
            polled: true,
            window: pass.window,
            new_changes: pass.changes.length,
            baselined: pass.baselined,
            ...(pass.skipped.length ? { not_diffed: pass.skipped } : {}),
            ...(pass.errors.length
              ? {
                  errors: pass.errors,
                  warning:
                    "These accounts FAILED to read and were skipped, not diffed — so this report may be missing changes on them. An unreadable calendar is not an unchanged one.",
                }
              : {}),
            ...(pass.not_configured.length ? { not_configured: pass.not_configured } : {}),
          }
        : { polled: false }),
      history_rows: history.length,
      history,
    });
  },
);

// ── Reads ────────────────────────────────────────────────────────────────────

server.tool(
  "calendar_schedule",
  "THE DEFAULT VIEW: one combined, day-by-day schedule across EVERY calendar — school, personal, business, subscribed feeds — rendered as a single timeline in one timezone, not grouped by account. Use this for 'what does my day/week look like?'. Overlaps between different calendars are flagged with `!`. Use calendar_list_events instead only when you need structured event objects with ids to act on.",
  {
    accounts: accountsArg,
    time_min: z.string().optional().describe("ISO 8601 or YYYY-MM-DD start. Default: today."),
    time_max: z.string().optional().describe("ISO 8601 or YYYY-MM-DD end. Default: 7 days out."),
    days: z
      .number()
      .int()
      .min(1)
      .max(60)
      .optional()
      .describe("Convenience alternative to time_max: render this many days from time_min. Ignored if time_max is given."),
    timezone: z.string().optional().describe("IANA zone to render the whole schedule in. Default: the config default (Kenneth's local zone). One zone for every account on purpose — a merged timeline in mixed zones is unreadable."),
    show_empty_days: z.boolean().default(true).describe("Show days with nothing on them. Turn off for a dense agenda over a long window."),
    show_location: z.boolean().default(true).describe("Append the event location to each line."),
    include_all_day: z.boolean().default(true).describe("Include all-day events (listed at the top of their day)."),
  },
  async ({ accounts, time_min, time_max, days, timezone, show_empty_days, show_location, include_all_day }) => {
    const cfg = loadConfig();
    const tz = timezone || cfg.defaults?.timezone || "UTC";

    // Bare dates mean LOCAL calendar days (see lib/schedule.mjs); a full ISO
    // instant is still honoured verbatim. time_max as a date is INCLUSIVE —
    // "through Friday" means the end of Friday, not its opening second.
    const from =
      (time_min && parseLocalDate(time_min, tz)) ?? parseWhen(time_min) ?? startOfLocalDay(new Date(), tz);
    const maxLocal = time_max ? parseLocalDate(time_max, tz) : null;
    const to = time_max
      ? (maxLocal ? addLocalDays(maxLocal, 1, tz) : parseWhen(time_max))
      : addLocalDays(from, days ?? 7, tz);

    // Read a day wider on each side so a block that started yesterday or runs
    // past the window edge still renders its "→" continuation row instead of
    // vanishing from the day it actually occupies.
    const { events, errors, notConfigured } = await gather(accounts, {
      timeMin: new Date(from.getTime() - DAY_MS),
      timeMax: new Date(to.getTime() + DAY_MS),
      max: 250,
    });

    const usable = include_all_day ? events : events.filter((e) => !e.all_day);

    // Trusted display names: from Kenneth's own repo config, never from the
    // feed's self-declared X-WR-CALNAME. See lib/schedule.mjs.
    const sources = {};
    for (const a of allAccounts()) sources[a.id] = a.label;

    const nonce = newNonce();
    const view = renderSchedule(usable, {
      from,
      to,
      tz,
      nonce,
      sources,
      show_empty_days: show_empty_days && (to - from) / DAY_MS <= MAX_LISTED_DAYS,
      show_location,
    });

    return asText({
      // The legend has to ride along with the pre-rendered text: sanitizeResult
      // fences by KEY, and `schedule` is one opaque string by the time it gets
      // there, so the fences inside it were applied by renderSchedule with this
      // nonce. Without the note the model would see markers it can't interpret.
      ...(view.fenced ? { _untrusted_note: untrustedNote(nonce) } : {}),
      window: { from: from.toISOString(), to: to.toISOString(), timezone: tz },
      days: view.days,
      events: view.shown,
      conflicts: view.conflicts,
      sources: Object.entries(view.per_source).map(([id, count]) => ({
        account: id,
        source: sources[id] ?? id,
        events: count,
      })),
      schedule: view.text || "— nothing scheduled in this window —",
      ...readNotes({ errors, notConfigured }),
    });
  },
);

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
    const { events, errors, notConfigured } = await gather(accounts, { timeMin: from, timeMax: to, max });
    const filtered = (include_all_day ? events : events.filter((e) => !e.all_day)).map(slim);
    return asText({
      window: { from: from.toISOString(), to: to.toISOString() },
      count: filtered.length,
      events: filtered,
      ...readNotes({ errors, notConfigured }),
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
    const { events, errors, notConfigured } = await gather(accounts, { timeMin: from, timeMax: to, max, query });
    return asText({
      query,
      window: { from: from.toISOString(), to: to.toISOString() },
      count: events.length,
      events: events.map(slim),
      ...readNotes({ errors, notConfigured }),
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
    const { events, errors, notConfigured } = await gather(accounts, { timeMin: from, timeMax: to, max: 250 });
    const busy = busyIntervals(events, { all_day_blocks, buffer_minutes: 0 });
    return asText({
      window: { from: from.toISOString(), to: to.toISOString() },
      accounts_read: [...new Set(events.map((e) => e.account))],
      busy: busy.map((b) => ({ start: new Date(b.start).toISOString(), end: new Date(b.end).toISOString() })),
      ...readNotes({ errors, notConfigured }),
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
    const { events, errors, notConfigured } = await gather(p.accounts, { timeMin: from, timeMax: to, max: 250 });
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
      ...(notConfigured.length ? { not_configured: notConfigured } : {}),
    });
  },
);

// ── Meeting awareness ────────────────────────────────────────────────────────

/** One event → the shape a live-meeting assistant needs, relative to `atMs`. */
function enrich(e, atMs) {
  const start = Date.parse(e.start);
  const end = Date.parse(e.end);
  const join = extractJoin(e);
  const meeting = classify(e);
  return {
    account: e.account,
    provider: e.provider,
    calendar: e.calendar,
    id: e.id,
    title: e.title,
    start: e.start,
    end: e.end,
    all_day: !!e.all_day,
    location: e.location ?? null,
    status: e.status ?? null,
    organizer: e.organizer ?? null,
    url: e.url ?? null,
    // Addresses when the provider returned them, null when it did not. An .ics
    // feed carries no attendee data at all — null means unknown, not nobody.
    attendees: Array.isArray(e.attendee_list) ? e.attendee_list : null,
    meeting,
    join,
    minutes_elapsed: Number.isNaN(start) ? null : Math.round((atMs - start) / MIN_MS),
    minutes_remaining: Number.isNaN(end) ? null : Math.round((end - atMs) / MIN_MS),
  };
}

server.tool(
  "calendar_current_meeting",
  "What is happening RIGHT NOW across EVERY account, with the join link. One call answers 'what am I in, and where do I join?' — merged across accounts, with attendees, meeting kind, and minutes elapsed/remaining. Always also returns the next upcoming event, so an empty `current` still tells you what's coming.",
  {
    at: z.string().optional().describe("ISO 8601 instant to evaluate. Default: now."),
    grace_minutes: z
      .number()
      .int()
      .min(0)
      .max(120)
      .default(5)
      .describe("An event counts as current if it started within the last N minutes or starts in the next N. In-progress events are always current regardless."),
    accounts: accountsArg,
    include_all_day: z
      .boolean()
      .default(false)
      .describe("Count all-day events as 'current'. Default false — they're informational; they're still listed separately under all_day."),
  },
  async ({ at, grace_minutes, accounts, include_all_day }) => {
    const atDate = parseWhen(at) ?? new Date();
    const atMs = atDate.getTime();
    const graceMs = grace_minutes * MIN_MS;

    // Read from before `at` so a long meeting already in progress is still
    // returned (all three providers filter by overlap, not by start time).
    const from = new Date(atMs - DAY_MS);
    const to = new Date(atMs + 14 * DAY_MS);
    const { events, errors, notConfigured } = await gather(accounts, { timeMin: from, timeMax: to, max: 250 });

    const timed = events.filter((e) => include_all_day || !e.all_day);
    const { current, upcoming } = splitCurrentNext(timed, atMs, graceMs);
    const allDay = events.filter(
      (e) => e.all_day && Date.parse(e.start) <= atMs && Date.parse(e.end) > atMs,
    );

    return asText({
      at: atDate.toISOString(),
      grace_minutes,
      accounts_read: [...new Set(events.map((e) => e.account))],
      count: current.length,
      current: current.map((e) => enrich(e, atMs)),
      next: upcoming.length
        ? { ...enrich(upcoming[0], atMs), minutes_until: Math.round((Date.parse(upcoming[0].start) - atMs) / MIN_MS) }
        : null,
      ...(allDay.length
        ? { all_day: allDay.map((e) => ({ account: e.account, title: e.title, start: e.start, end: e.end })) }
        : {}),
      ...readNotes({ errors, notConfigured }),
    });
  },
);

server.tool(
  "calendar_next_meeting",
  "The next N upcoming events across EVERY account, merged and sorted, each with its join link, attendees, meeting kind, and minutes_until. Use it for 'what's next and where do I join?' and for pre-meeting prep.",
  {
    count: z.number().int().min(1).max(25).default(3).describe("How many upcoming events to return."),
    within_minutes: z
      .number()
      .int()
      .min(1)
      .max(20160)
      .optional()
      .describe("Only return events starting within this many minutes. Omit for no upper bound (14-day sweep)."),
    at: z.string().optional().describe("ISO 8601 instant to look forward from. Default: now."),
    accounts: accountsArg,
    include_all_day: z.boolean().default(false).describe("Include all-day events. Default false."),
  },
  async ({ count, within_minutes, at, accounts, include_all_day }) => {
    const atDate = parseWhen(at) ?? new Date();
    const atMs = atDate.getTime();
    const horizonMs = within_minutes ? within_minutes * MIN_MS : 14 * DAY_MS;

    const from = new Date(atMs);
    const to = new Date(atMs + horizonMs);
    const { events, errors, notConfigured } = await gather(accounts, { timeMin: from, timeMax: to, max: 250 });

    const upcoming = events
      .filter((e) => include_all_day || !e.all_day)
      .filter((e) => {
        const s = Date.parse(e.start);
        return !Number.isNaN(s) && s > atMs && s <= atMs + horizonMs;
      })
      .sort((a, b) => Date.parse(a.start) - Date.parse(b.start))
      .slice(0, count);

    return asText({
      at: atDate.toISOString(),
      ...(within_minutes ? { within_minutes } : {}),
      horizon: to.toISOString(),
      accounts_read: [...new Set(events.map((e) => e.account))],
      count: upcoming.length,
      next: upcoming.map((e) => ({
        ...enrich(e, atMs),
        minutes_until: Math.round((Date.parse(e.start) - atMs) / MIN_MS),
      })),
      ...readNotes({ errors, notConfigured }),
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
  notify_attendees: z
    .boolean()
    .default(false)
    .describe(
      "Send invitation/update emails to attendees. Default false. PROVIDER-DEPENDENT: google honors false (sendUpdates=none, no mail). Microsoft Graph has NO equivalent — attaching attendees IS creating a meeting and Graph always mails them, so a microsoft call with attendees and notify_attendees:false is REFUSED rather than faked. Set true only as an explicit acknowledgement that real people get emailed.",
    ),
};

async function runWrite(kind, p) {
  const [account] = resolveAccounts([p.account]);
  const gate = writeGate(account);
  const prov = providerFor(account);

  // Microsoft Graph cannot suppress attendee invitation mail (no sendUpdates
  // equivalent). Refuse BEFORE the gate branch so the dry-run preview refuses
  // too — the whole point of P1-2 is that the preview must never claim
  // notify_attendees:false was honored when it structurally cannot be.
  if (account.provider === "microsoft") {
    const refusal = microsoft.attendeeNotifyRefusal(p);
    if (refusal) {
      return asText(
        {
          refused: true,
          would: kind,
          account: account.id,
          provider: "microsoft",
          attendee_count: p.attendees.length,
          notify_attendees: false,
          error: refusal,
        },
        { sanitize: false },
      );
    }
  }

  if (!gate.allowed) {
    const preview = account.provider === "google" ? google.buildBody(account, p, { partial: kind === "update" }) : p;
    return asText({
      dry_run: true,
      blocked_by: gate.reason,
      would: kind,
      account: account.id,
      calendar_id: p.calendar_id ?? account.calendars[0] ?? "primary",
      payload: preview,
      note: "Nothing was written. To go live: set the account writable:true in config/calendar-accounts.json AND set CALENDAR_ALLOW_WRITE=1.",
      ...(p.attendees?.length
        ? {
            attendee_warning:
              account.provider === "google"
                ? `${p.attendees.length} attendee(s): Google honors notify_attendees (${p.notify_attendees ? "mail WILL be sent" : "sendUpdates=none, no mail"}).`
                : `${p.attendees.length} attendee(s): this provider mails invitations and cannot suppress them.`,
          }
        : {}),
      // Composed entirely of Kenneth's own tool arguments — no provider text.
    }, { sanitize: false });
  }

  if (kind === "create" && (!p.title || !p.start || !p.end)) {
    return asText({ error: "create needs title, start and end." });
  }
  if (kind === "update" && !p.event_id) return asText({ error: "update needs event_id." });

  const r = kind === "create" ? await prov.createEvent(account, p) : await prov.updateEvent(account, p);
  if (!r.ok) return asText({ error: r.error });
  return asText({ written: true, action: kind, event: slim(r.data) });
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
