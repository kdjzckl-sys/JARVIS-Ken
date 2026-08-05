/**
 * google.mjs — Google Calendar API v3 adapter (one instance per Google account).
 *
 * Auth: the stored refresh token is exchanged for a short-lived access token at
 * call time and cached in memory only. Nothing is written back to disk at
 * runtime; nothing about the token reaches the model.
 *
 * Scope note: read paths need calendar.readonly; the write tools need
 * calendar.events. get-token.mjs requests both so one consent covers both, but
 * the real guard on writes is the CALENDAR_ALLOW_WRITE + writable gate, not the
 * scope (see accounts.mjs).
 */

import { readCreds } from "./accounts.mjs";

const TOKEN_URL = "https://oauth2.googleapis.com/token";
const API = "https://www.googleapis.com/calendar/v3";

const _tokenCache = new Map(); // accountId -> { token, expiresAt }

async function accessToken(account) {
  const cached = _tokenCache.get(account.id);
  if (cached && cached.expiresAt > Date.now() + 60000) return { ok: true, token: cached.token };

  const c = readCreds(account);
  if (!c.ok) return { ok: false, error: c.error };
  const { client_id, client_secret, refresh_token } = c.creds;
  if (!client_id || !client_secret) {
    return { ok: false, error: `Account "${account.id}" credentials are missing client_id/client_secret. Re-run get-token.mjs.` };
  }

  const res = await fetch(TOKEN_URL, {
    method: "POST",
    headers: { "Content-Type": "application/x-www-form-urlencoded" },
    body: new URLSearchParams({ client_id, client_secret, refresh_token, grant_type: "refresh_token" }).toString(),
  });
  const json = await res.json().catch(() => ({}));
  if (!res.ok || !json.access_token) {
    const hint =
      json.error === "invalid_grant"
        ? " — the refresh token was revoked or expired. If the OAuth consent screen is still in TESTING, tokens die after 7 days: publish the app to Production, then re-run get-token.mjs."
        : "";
    return { ok: false, error: `Google token refresh failed for "${account.id}": ${json.error ?? res.status}${hint}` };
  }
  _tokenCache.set(account.id, { token: json.access_token, expiresAt: Date.now() + (json.expires_in ?? 3600) * 1000 });
  return { ok: true, token: json.access_token };
}

async function call(account, method, path, { query, body } = {}) {
  const t = await accessToken(account);
  if (!t.ok) return t;

  let url = API + path;
  if (query) {
    const qs = new URLSearchParams();
    for (const [k, v] of Object.entries(query)) {
      if (v === undefined || v === null || v === "") continue;
      qs.set(k, String(v));
    }
    const s = qs.toString();
    if (s) url += "?" + s;
  }

  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), 20000);
  try {
    const res = await fetch(url, {
      method,
      headers: { Authorization: `Bearer ${t.token}`, "Content-Type": "application/json" },
      body: body ? JSON.stringify(body) : undefined,
      signal: controller.signal,
    });
    const text = await res.text();
    let json;
    try { json = text ? JSON.parse(text) : {}; } catch { json = { raw: text }; }
    if (!res.ok) {
      const msg = json?.error?.message ?? res.statusText;
      return { ok: false, error: `Google Calendar ${res.status} (${account.id}): ${msg}` };
    }
    return { ok: true, data: json };
  } catch (e) {
    if (e?.name === "AbortError") return { ok: false, error: `Google Calendar request timed out (${account.id}).` };
    return { ok: false, error: `Google Calendar request failed (${account.id}): ${e?.message ?? "unknown"}` };
  } finally {
    clearTimeout(timer);
  }
}

/** Description text is only carried so meeting.mjs can find a join link in it. */
const DESC_MAX = 4000;

function normalize(account, calendarId, e) {
  const allDay = !!e.start?.date;
  return {
    account: account.id,
    provider: "google",
    calendar: calendarId,
    id: e.id,
    title: e.summary ?? "(no title)",
    start: allDay ? e.start.date : e.start?.dateTime,
    end: allDay ? e.end?.date : e.end?.dateTime,
    all_day: allDay,
    location: e.location ?? null,
    status: e.status ?? null,
    organizer: e.organizer?.email ?? null,
    attendees: (e.attendees ?? []).length,
    transparent: e.transparency === "transparent",
    url: e.htmlLink ?? null,
    recurring: !!e.recurringEventId,
    // ── join/meeting raw material (stripped from the classic read tools by
    //    index.mjs `slim`; consumed by lib/meeting.mjs) ──
    description: typeof e.description === "string" ? e.description.slice(0, DESC_MAX) : null,
    attendee_list: (e.attendees ?? []).map((a) => a.email).filter(Boolean),
    hangout_link: e.hangoutLink ?? null,
    conference: e.conferenceData
      ? {
          solution: e.conferenceData.conferenceSolution?.name ?? null,
          entry_points: (e.conferenceData.entryPoints ?? []).map((p) => ({
            type: p.entryPointType ?? null,
            uri: p.uri ?? null,
            label: p.label ?? null,
            pin: p.pin ?? null,
            passcode: p.passcode ?? null,
          })),
        }
      : null,
  };
}

export async function listCalendars(account) {
  const r = await call(account, "GET", "/users/me/calendarList", { query: { maxResults: 250, minAccessRole: "reader" } });
  if (!r.ok) return r;
  return {
    ok: true,
    data: (r.data.items ?? []).map((c) => ({
      account: account.id,
      id: c.id,
      name: c.summary,
      primary: !!c.primary,
      timezone: c.timeZone,
      access: c.accessRole,
      selected: c.selected !== false,
    })),
  };
}

/** Which calendar ids to read for this account: "primary", explicit ids, or "*" = all. */
async function targetCalendars(account) {
  if (account.calendars.includes("*")) {
    const cals = await listCalendars(account);
    if (!cals.ok) return cals;
    return { ok: true, data: cals.data.map((c) => c.id) };
  }
  return { ok: true, data: account.calendars };
}

export async function listEvents(account, { timeMin, timeMax, max = 100, query } = {}) {
  const cals = await targetCalendars(account);
  if (!cals.ok) return cals;

  const events = [];
  const errors = [];
  for (const calId of cals.data) {
    const r = await call(account, "GET", `/calendars/${encodeURIComponent(calId)}/events`, {
      query: {
        timeMin: timeMin?.toISOString(),
        timeMax: timeMax?.toISOString(),
        singleEvents: "true", // expand recurrence server-side
        orderBy: "startTime",
        maxResults: Math.min(max, 250),
        q: query,
        showDeleted: "false",
      },
    });
    if (!r.ok) { errors.push(r.error); continue; }
    for (const e of r.data.items ?? []) {
      if (e.status === "cancelled") continue;
      events.push(normalize(account, calId, e));
    }
  }
  return { ok: true, data: events, errors };
}

export async function createEvent(account, p) {
  const calId = p.calendar_id || account.calendars[0] || "primary";
  const body = buildBody(account, p);
  const r = await call(account, "POST", `/calendars/${encodeURIComponent(calId)}/events`, {
    query: { sendUpdates: p.notify_attendees ? "all" : "none" },
    body,
  });
  if (!r.ok) return r;
  return { ok: true, data: normalize(account, calId, r.data) };
}

export async function updateEvent(account, p) {
  const calId = p.calendar_id || account.calendars[0] || "primary";
  const body = buildBody(account, p, { partial: true });
  const r = await call(account, "PATCH", `/calendars/${encodeURIComponent(calId)}/events/${encodeURIComponent(p.event_id)}`, {
    query: { sendUpdates: p.notify_attendees ? "all" : "none" },
    body,
  });
  if (!r.ok) return r;
  return { ok: true, data: normalize(account, calId, r.data) };
}

export function buildBody(account, p, { partial = false } = {}) {
  const tz = p.timezone || account.timezone || "UTC";
  const body = {};
  if (p.title !== undefined) body.summary = p.title;
  if (p.description !== undefined) body.description = p.description;
  if (p.location !== undefined) body.location = p.location;
  if (p.start) body.start = p.all_day ? { date: p.start.slice(0, 10) } : { dateTime: p.start, timeZone: tz };
  if (p.end) body.end = p.all_day ? { date: p.end.slice(0, 10) } : { dateTime: p.end, timeZone: tz };
  if (p.attendees?.length) body.attendees = p.attendees.map((email) => ({ email }));
  if (!partial && !body.summary) body.summary = "(no title)";
  return body;
}
