/**
 * icsfeed.mjs — the `ics` provider: read a published .ics subscription feed.
 *
 * The zero-setup lane. Any calendar that can publish an .ics URL works here
 * with no OAuth app, no developer account, no approval: iCloud (Share Calendar →
 * Public Calendar), most university course schedules, Outlook's "publish
 * calendar" link, a Calendly feed, a team's shared Google calendar.
 *
 * The feed URL is a capability URL — anyone with it can read the calendar — so
 * it lives in an env var (named in config/calendar-accounts.json), never in the
 * repo. `webcal://` is rewritten to `https://`.
 *
 * Cached in memory for ICS_TTL_MS so a find-a-slot sweep across accounts doesn't
 * re-download the same feed several times.
 */

import { parseIcs } from "./ics.mjs";

const TTL_MS = Number(process.env.CALENDAR_ICS_TTL_MS ?? 300000); // 5 min
const MAX_BYTES = 8 * 1024 * 1024;
const _cache = new Map(); // accountId -> { fetchedAt, text }

function feedUrl(account) {
  if (!account.url_env) return { ok: false, error: `Account "${account.id}" has no url_env configured.` };
  const raw = process.env[account.url_env];
  if (!raw) {
    return { ok: false, error: `Feed URL missing — set it with:  setx ${account.url_env} "<your .ics URL>"  (then reopen the terminal).` };
  }
  const url = raw.trim().replace(/^webcal:\/\//i, "https://");
  // https for anything on the network; plain http only for loopback (a local
  // .ics mirror/proxy on this box), never for a remote host.
  const loopback = /^http:\/\/(127\.0\.0\.1|localhost|\[::1\])(:\d+)?\//i.test(url);
  if (!/^https:\/\//i.test(url) && !loopback) {
    return { ok: false, error: `${account.url_env} must be an https (or webcal) URL. Refusing to fetch a remote feed over plaintext.` };
  }
  return { ok: true, url };
}

async function fetchFeed(account) {
  const hit = _cache.get(account.id);
  if (hit && Date.now() - hit.fetchedAt < TTL_MS) return { ok: true, text: hit.text, cached: true };

  const u = feedUrl(account);
  if (!u.ok) return u;

  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), 20000);
  try {
    const res = await fetch(u.url, { signal: controller.signal, redirect: "follow" });
    if (!res.ok) return { ok: false, error: `ICS feed ${res.status} (${account.id}): ${res.statusText}` };
    const text = await res.text();
    if (text.length > MAX_BYTES) return { ok: false, error: `ICS feed for "${account.id}" exceeds ${MAX_BYTES} bytes — refusing to parse.` };
    if (!/BEGIN:VCALENDAR/i.test(text)) return { ok: false, error: `The URL in ${account.url_env} did not return an iCalendar document.` };
    _cache.set(account.id, { fetchedAt: Date.now(), text });
    return { ok: true, text, cached: false };
  } catch (e) {
    if (e?.name === "AbortError") return { ok: false, error: `ICS feed request timed out (${account.id}).` };
    return { ok: false, error: `ICS feed request failed (${account.id}): ${e?.message ?? "unknown"}` };
  } finally {
    clearTimeout(timer);
  }
}

export async function listCalendars(account) {
  const f = await fetchFeed(account);
  if (!f.ok) return f;
  const name = /X-WR-CALNAME:(.+)/i.exec(f.text)?.[1]?.trim() ?? account.label;
  return {
    ok: true,
    data: [{ account: account.id, id: "feed", name, primary: true, timezone: account.timezone, access: "reader", selected: true }],
  };
}

export async function listEvents(account, { timeMin, timeMax, max = 100, query } = {}) {
  const f = await fetchFeed(account);
  if (!f.ok) return { ok: true, data: [], errors: [f.error] };

  let events = parseIcs(f.text, { timeMin, timeMax, calendarName: account.label });
  if (query) {
    const q = query.toLowerCase();
    events = events.filter((e) => `${e.title} ${e.location ?? ""}`.toLowerCase().includes(q));
  }
  const out = events.slice(0, max).map((e) => ({ ...e, account: account.id, provider: "ics", attendees: 0 }));
  return { ok: true, data: out, errors: [] };
}

export async function createEvent(account) {
  return { ok: false, error: `Account "${account.id}" is an ICS feed — read-only by protocol. Add it as a google/microsoft account to write to it.` };
}

export const updateEvent = createEvent;
