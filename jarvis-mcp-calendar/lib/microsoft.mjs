/**
 * microsoft.mjs — Microsoft Graph calendar adapter (Outlook.com, Microsoft 365,
 * and university/work accounts — e.g. a Seton Hall M365 mailbox).
 *
 * Auth: public-client (no client secret) refresh-token grant against the
 * identity platform. The refresh token comes from get-token.mjs's device-code
 * flow — no redirect URI, no secret to store, works from a terminal.
 *
 * Tenant: "common" covers both personal Microsoft accounts and work/school
 * accounts. A school tenant that blocks unapproved apps needs an admin to allow
 * it; that failure surfaces as a clear consent error, not a silent empty list.
 */

import { readCreds } from "./accounts.mjs";

const GRAPH = "https://graph.microsoft.com/v1.0";
const _tokenCache = new Map();

function tokenUrl(tenant) {
  return `https://login.microsoftonline.com/${encodeURIComponent(tenant || "common")}/oauth2/v2.0/token`;
}

export const DEFAULT_SCOPES = "offline_access Calendars.ReadWrite";

async function accessToken(account) {
  const cached = _tokenCache.get(account.id);
  if (cached && cached.expiresAt > Date.now() + 60000) return { ok: true, token: cached.token };

  const c = readCreds(account);
  if (!c.ok) return { ok: false, error: c.error };
  const { client_id, tenant, refresh_token, scopes } = c.creds;
  if (!client_id) return { ok: false, error: `Account "${account.id}" credentials are missing client_id. Re-run get-token.mjs.` };

  const res = await fetch(tokenUrl(tenant), {
    method: "POST",
    headers: { "Content-Type": "application/x-www-form-urlencoded" },
    body: new URLSearchParams({
      client_id,
      grant_type: "refresh_token",
      refresh_token,
      scope: scopes || DEFAULT_SCOPES,
    }).toString(),
  });
  const json = await res.json().catch(() => ({}));
  if (!res.ok || !json.access_token) {
    return { ok: false, error: `Microsoft token refresh failed for "${account.id}": ${json.error_description ?? json.error ?? res.status}` };
  }
  // Graph rotates refresh tokens; the new one is only kept in memory for this
  // process. get-token.mjs re-mint is the recovery path if the stored one ages out.
  _tokenCache.set(account.id, { token: json.access_token, expiresAt: Date.now() + (json.expires_in ?? 3600) * 1000 });
  return { ok: true, token: json.access_token };
}

async function call(account, method, path, { query, body, prefer } = {}) {
  const t = await accessToken(account);
  if (!t.ok) return t;

  let url = GRAPH + path;
  if (query) {
    const qs = new URLSearchParams();
    for (const [k, v] of Object.entries(query)) {
      if (v === undefined || v === null || v === "") continue;
      qs.set(k, String(v));
    }
    const s = qs.toString();
    if (s) url += "?" + s;
  }

  const headers = { Authorization: `Bearer ${t.token}`, "Content-Type": "application/json" };
  if (prefer) headers.Prefer = prefer;

  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), 20000);
  try {
    const res = await fetch(url, { method, headers, body: body ? JSON.stringify(body) : undefined, signal: controller.signal });
    const text = await res.text();
    let json;
    try { json = text ? JSON.parse(text) : {}; } catch { json = { raw: text }; }
    if (!res.ok) {
      const msg = json?.error?.message ?? res.statusText;
      return { ok: false, error: `Microsoft Graph ${res.status} (${account.id}): ${msg}` };
    }
    return { ok: true, data: json };
  } catch (e) {
    if (e?.name === "AbortError") return { ok: false, error: `Microsoft Graph request timed out (${account.id}).` };
    return { ok: false, error: `Microsoft Graph request failed (${account.id}): ${e?.message ?? "unknown"}` };
  } finally {
    clearTimeout(timer);
  }
}

/** Graph returns local wall-clock + a separate timeZone field; normalize to UTC ISO. */
function graphTimeToISO(t) {
  if (!t?.dateTime) return null;
  const raw = t.dateTime.endsWith("Z") ? t.dateTime : t.dateTime + "Z";
  return new Date(raw).toISOString(); // we always request UTC via the Prefer header
}

/** Description text is only carried so meeting.mjs can find a join link in it. */
const DESC_MAX = 4000;

function normalize(account, calendarId, e) {
  const desc = e.bodyPreview ?? (e.body?.contentType === "text" ? e.body?.content : null);
  return {
    account: account.id,
    provider: "microsoft",
    calendar: calendarId,
    id: e.id,
    title: e.subject ?? "(no title)",
    start: graphTimeToISO(e.start),
    end: graphTimeToISO(e.end),
    all_day: !!e.isAllDay,
    location: e.location?.displayName ?? null,
    status: e.isCancelled ? "cancelled" : "confirmed",
    organizer: e.organizer?.emailAddress?.address ?? null,
    attendees: (e.attendees ?? []).length,
    transparent: e.showAs === "free",
    url: e.webLink ?? null,
    recurring: !!e.seriesMasterId || e.type === "occurrence",
    // ── join/meeting raw material (stripped from the classic read tools by
    //    index.mjs `slim`; consumed by lib/meeting.mjs) ──
    description: typeof desc === "string" ? desc.slice(0, DESC_MAX) : null,
    attendee_list: (e.attendees ?? []).map((a) => a.emailAddress?.address).filter(Boolean),
    online_meeting_url: e.onlineMeetingUrl ?? null,
    online_meeting_provider: e.onlineMeetingProvider ?? null,
    online_meeting: e.onlineMeeting
      ? {
          join_url: e.onlineMeeting.joinUrl ?? null,
          conference_id: e.onlineMeeting.conferenceId ?? null,
          toll_number: e.onlineMeeting.tollNumber ?? null,
          toll_free_numbers: e.onlineMeeting.tollFreeNumbers ?? [],
        }
      : null,
  };
}

export async function listCalendars(account) {
  const r = await call(account, "GET", "/me/calendars", { query: { $top: 100 } });
  if (!r.ok) return r;
  return {
    ok: true,
    data: (r.data.value ?? []).map((c) => ({
      account: account.id,
      id: c.id,
      name: c.name,
      primary: !!c.isDefaultCalendar,
      timezone: null,
      access: c.canEdit ? "writer" : "reader",
      selected: true,
    })),
  };
}

async function targetCalendars(account) {
  if (account.calendars.includes("*")) {
    const cals = await listCalendars(account);
    if (!cals.ok) return cals;
    return { ok: true, data: cals.data.map((c) => ({ id: c.id, path: `/me/calendars/${c.id}` })) };
  }
  return {
    ok: true,
    data: account.calendars.map((id) =>
      id === "primary" ? { id: "primary", path: "/me/calendar" } : { id, path: `/me/calendars/${id}` },
    ),
  };
}

export async function listEvents(account, { timeMin, timeMax, max = 100, query } = {}) {
  const cals = await targetCalendars(account);
  if (!cals.ok) return cals;

  const events = [];
  const errors = [];
  for (const cal of cals.data) {
    // calendarView expands recurring series server-side — the Graph equivalent
    // of Google's singleEvents=true.
    const r = await call(account, "GET", `${cal.path}/calendarView`, {
      query: {
        startDateTime: (timeMin ?? new Date()).toISOString(),
        endDateTime: (timeMax ?? new Date(Date.now() + 30 * 86400000)).toISOString(),
        $orderby: "start/dateTime",
        $top: Math.min(max, 250),
        $select:
          "id,subject,start,end,isAllDay,location,isCancelled,organizer,attendees,showAs,webLink,seriesMasterId,type," +
          "bodyPreview,isOnlineMeeting,onlineMeeting,onlineMeetingUrl,onlineMeetingProvider",
      },
      prefer: 'outlook.timezone="UTC"',
    });
    if (!r.ok) { errors.push(r.error); continue; }
    for (const e of r.data.value ?? []) {
      if (e.isCancelled) continue;
      const ev = normalize(account, cal.id, e);
      // Graph has no free-text filter on calendarView; match client-side so
      // search behaves identically across all three providers.
      if (query && !`${ev.title} ${ev.location ?? ""}`.toLowerCase().includes(query.toLowerCase())) continue;
      events.push(ev);
    }
  }
  return { ok: true, data: events, errors };
}

function buildBody(account, p) {
  const tz = p.timezone || account.timezone || "UTC";
  const body = {};
  if (p.title !== undefined) body.subject = p.title;
  if (p.description !== undefined) body.body = { contentType: "text", content: p.description };
  if (p.location !== undefined) body.location = { displayName: p.location };
  if (p.start) body.start = { dateTime: p.start.replace(/Z$/, ""), timeZone: p.start.endsWith("Z") ? "UTC" : tz };
  if (p.end) body.end = { dateTime: p.end.replace(/Z$/, ""), timeZone: p.end.endsWith("Z") ? "UTC" : tz };
  if (p.all_day) body.isAllDay = true;
  if (p.attendees?.length) {
    body.attendees = p.attendees.map((email) => ({ emailAddress: { address: email }, type: "required" }));
  }
  return body;
}

/**
 * Microsoft Graph has NO `sendUpdates=none` equivalent. Creating or updating an
 * event that carries an `attendees` array IS creating a meeting, and Graph mails
 * the invitations — there is no supported way to suppress that. Google honors
 * `notify_attendees:false` correctly via `sendUpdates`; Graph cannot.
 *
 * So we refuse rather than pretend. A silently-ignored safety control is worse
 * than an absent one: Kenneth would have read `notify_attendees: false` in the
 * dry-run and believed nobody was emailed.
 *
 * Contract: on a microsoft account, create/update with >=1 attendee and
 * `notify_attendees` falsy returns { ok:false, error } and makes NO network call.
 * Setting `notify_attendees:true` is the explicit acknowledgement that real
 * people receive mail.
 *
 * @returns {string|null} the refusal message, or null when the call is allowed.
 */
export function attendeeNotifyRefusal(p) {
  const n = p?.attendees?.length ?? 0;
  if (!n || p?.notify_attendees) return null;
  return (
    `Microsoft Graph always emails attendees on create/update — it has no sendUpdates=none, ` +
    `so notify_attendees:false CANNOT be honored on a microsoft account. ` +
    `Refusing: this call carries ${n} attendee(s) with notify_attendees:false. ` +
    `Either set notify_attendees:true — an explicit acknowledgement that ${n} real ` +
    `person/people will be emailed from Kenneth's account — or make the call with no attendees.`
  );
}

export async function createEvent(account, p) {
  const refusal = attendeeNotifyRefusal(p);
  if (refusal) return { ok: false, error: refusal };
  const calPath = !p.calendar_id || p.calendar_id === "primary" ? "/me/calendar" : `/me/calendars/${p.calendar_id}`;
  const r = await call(account, "POST", `${calPath}/events`, { body: buildBody(account, p) });
  if (!r.ok) return r;
  return { ok: true, data: normalize(account, p.calendar_id ?? "primary", r.data) };
}

export async function updateEvent(account, p) {
  const refusal = attendeeNotifyRefusal(p);
  if (refusal) return { ok: false, error: refusal };
  const r = await call(account, "PATCH", `/me/events/${encodeURIComponent(p.event_id)}`, { body: buildBody(account, p) });
  if (!r.ok) return r;
  return { ok: true, data: normalize(account, p.calendar_id ?? "primary", r.data) };
}
