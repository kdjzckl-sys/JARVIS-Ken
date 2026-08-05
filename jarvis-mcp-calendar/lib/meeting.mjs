/**
 * meeting.mjs — meeting awareness. Pure, credential-free, no network, no I/O.
 *
 * Two questions a live-meeting assistant has to answer from a calendar row:
 *   1. "Where do I join?"  → extractJoin(event)
 *   2. "What kind of thing is this?" → classify(event)
 *
 * Everything here reads ONLY the fields the provider actually returned on the
 * normalized event (see google.mjs / microsoft.mjs / ics.mjs `normalize`). It
 * never infers a link that isn't in the data and never invents an attendee the
 * provider didn't send — a wrong join link wastes the first five minutes of a
 * meeting, which is worse than saying "no link on this event".
 *
 * Source trust order (first hit wins):
 *   1. explicit conference fields — Google hangoutLink / conferenceData,
 *      Graph onlineMeeting / onlineMeetingUrl. The provider says so.
 *   2. `location` — where people paste a link when there's no conference object.
 *   3. `description` — noisiest (agendas link to docs), so a bare URL here only
 *      counts for the generic fallback if its line reads like a join line.
 */

/** Platform patterns, checked in this order within each source. */
const PLATFORMS = [
  { platform: "google_meet", re: /https:\/\/meet\.google\.com\/[a-z0-9-]+(?:\?[^\s<>"']*)?/i },
  { platform: "zoom", re: /https:\/\/[\w.-]*zoom\.(?:us|com\.cn)\/(?:j|my|w|s|wc)\/[^\s<>"']+/i },
  { platform: "teams", re: /https:\/\/teams\.(?:microsoft\.com\/l\/meetup-join|live\.com\/meet)\/[^\s<>"']+/i },
  { platform: "webex", re: /https:\/\/[\w.-]*webex\.com\/[^\s<>"']+/i },
  { platform: "whereby", re: /https:\/\/(?:www\.)?whereby\.com\/[^\s<>"']+/i },
  { platform: "around", re: /https:\/\/(?:meet\.)?around\.co\/[^\s<>"']+/i },
  { platform: "discord", re: /https:\/\/(?:discord\.gg\/|(?:www\.)?discord\.com\/(?:events|channels)\/)[^\s<>"']+/i },
];

const ANY_HTTPS = /https:\/\/[^\s<>"']+/i;
const JOIN_LINE = /(join|meeting link|video call|conference|dial\s?in|connect)/i;
const PASSCODE_RE = /(?:pass\s?code|password|passwd|pin|meeting\s+id)\s*[:\-–—]?\s*([A-Za-z0-9][A-Za-z0-9 ]{3,19})/i;
const TEL_RE = /tel:\+?[\d\s().\-,;]{7,}/i;
const PHONE_RE = /\+?\d[\d\s().\-]{8,}\d/;

/** Trim the punctuation a sentence leaves stuck to the end of a pasted URL. */
function cleanUrl(raw) {
  let u = String(raw).trim().replace(/[.,;:!]+$/, "").replace(/>+$/, "");
  while (u.endsWith(")") && !u.includes("(")) u = u.slice(0, -1);
  while (u.endsWith("]") && !u.includes("[")) u = u.slice(0, -1);
  return u;
}

/**
 * Ordered candidate texts. `explicit` marks a provider conference field, which
 * we trust for a bare-URL fallback; free text does not get that trust.
 */
function sources(event) {
  const out = [];
  const push = (text, explicit) => {
    if (typeof text === "string" && text.trim()) out.push({ text, explicit });
  };

  push(event.hangout_link, true);
  for (const ep of event.conference?.entry_points ?? []) {
    if (ep?.uri && ep.type !== "phone") push(ep.uri, true);
  }
  push(event.online_meeting?.join_url, true);
  push(event.online_meeting_url, true);
  push(event.location, false);
  push(event.description, false);
  return out;
}

/** Every text on the event, for passcode/dial-in scanning. */
function allText(event) {
  return [
    event.location,
    event.description,
    ...(event.conference?.entry_points ?? []).flatMap((ep) => [ep?.label, ep?.uri, ep?.passcode, ep?.pin]),
    event.online_meeting?.join_url,
    event.online_meeting?.toll_number,
    ...(event.online_meeting?.toll_free_numbers ?? []),
  ]
    .filter((x) => typeof x === "string" && x.trim())
    .join("\n");
}

function zoomPwd(url) {
  const m = /[?&]pwd=([^&\s]+)/i.exec(url);
  return m ? decodeURIComponent(m[1]) : null;
}

function findPasscode(event, url, platform) {
  if (platform === "zoom") {
    const pwd = zoomPwd(url);
    if (pwd) return pwd;
  }
  for (const ep of event.conference?.entry_points ?? []) {
    if (ep?.passcode) return String(ep.passcode);
    if (ep?.pin) return String(ep.pin);
  }
  const m = PASSCODE_RE.exec(allText(event));
  if (m) return m[1].trim();
  if (event.online_meeting?.conference_id) return String(event.online_meeting.conference_id);
  return null;
}

function findDialIn(event) {
  for (const ep of event.conference?.entry_points ?? []) {
    if (ep?.type === "phone" && ep.uri) return normalizePhone(ep.label || ep.uri.replace(/^tel:/i, ""));
  }
  if (event.online_meeting?.toll_number) return normalizePhone(event.online_meeting.toll_number);
  const tollFree = (event.online_meeting?.toll_free_numbers ?? []).find(Boolean);
  if (tollFree) return normalizePhone(tollFree);

  const text = allText(event);
  const tel = TEL_RE.exec(text);
  if (tel) return normalizePhone(tel[0].replace(/^tel:/i, ""));
  for (const line of text.split(/\r?\n/)) {
    if (!/dial|phone|call in|by phone/i.test(line)) continue;
    const p = PHONE_RE.exec(line);
    if (p) return normalizePhone(p[0]);
  }
  return null;
}

function normalizePhone(v) {
  return String(v).replace(/\s+/g, " ").trim();
}

/**
 * Detect the video-meeting join point on a normalized event.
 * @returns {{platform: string, url: string, dial_in?: string, passcode?: string}|null}
 *          null when the event carries no join URL — never a guess.
 */
export function extractJoin(event) {
  if (!event || typeof event !== "object") return null;

  let hit = null;
  outer: for (const src of sources(event)) {
    for (const { platform, re } of PLATFORMS) {
      const m = re.exec(src.text);
      if (m) { hit = { platform, url: cleanUrl(m[0]) }; break outer; }
    }
  }

  // Generic https fallback: a provider conference field or a `location` URL is
  // trusted as-is; a description URL only when its own line reads like a join.
  if (!hit) {
    for (const src of sources(event)) {
      if (src.explicit) {
        const m = ANY_HTTPS.exec(src.text);
        if (m) { hit = { platform: "other", url: cleanUrl(m[0]) }; break; }
        continue;
      }
      for (const line of src.text.split(/\r?\n/)) {
        const m = ANY_HTTPS.exec(line);
        if (!m) continue;
        const isLocation = src.text === event.location;
        if (isLocation || JOIN_LINE.test(line)) { hit = { platform: "other", url: cleanUrl(m[0]) }; break; }
      }
      if (hit) break;
    }
  }

  if (!hit) return null;

  const passcode = findPasscode(event, hit.url, hit.platform);
  const dial_in = findDialIn(event);
  return {
    platform: hit.platform,
    url: hit.url,
    ...(dial_in ? { dial_in } : {}),
    ...(passcode ? { passcode } : {}),
  };
}

function domainOf(address) {
  const m = /@([^\s>,;]+)$/.exec(String(address ?? "").trim().toLowerCase());
  return m ? m[1] : null;
}

/**
 * What kind of thing is this event?
 *
 * `attendee_count` is what the provider reported and nothing more. ICS feeds
 * carry no attendee data at all, so an .ics event reads as solo — that is the
 * data, not an inference.
 *
 * `attendee_domains_known` is false when we only got a count (no addresses). In
 * that case a multi-person event is called "external", the conservative read for
 * anything that might be said out loud in it.
 *
 * @returns {{is_meeting: boolean, kind: "external"|"internal"|"solo"|"all_day",
 *            attendee_count: number, attendee_domains_known: boolean}}
 */
export function classify(event) {
  const e = event ?? {};
  const list = Array.isArray(e.attendee_list) ? e.attendee_list.filter((a) => typeof a === "string" && a.trim()) : null;
  const domains_known = !!(list && list.length);
  const attendee_count = list ? list.length : Number.isFinite(e.attendees) ? e.attendees : 0;

  const orgDomain = domainOf(e.organizer);
  const organizer = String(e.organizer ?? "").trim().toLowerCase();
  const others = list ? list.filter((a) => a.trim().toLowerCase() !== organizer) : null;
  const solo = others ? others.length === 0 : attendee_count <= 1;

  let kind;
  if (e.all_day) kind = "all_day";
  else if (solo) kind = "solo";
  else if (domains_known) {
    const domains = new Set(others.map(domainOf).filter(Boolean));
    if (orgDomain) domains.add(orgDomain);
    kind = domains.size > 1 ? "external" : "internal";
  } else {
    kind = "external";
  }

  const is_meeting = kind === "all_day" ? false : kind !== "solo" || !!extractJoin(e);
  return { is_meeting, kind, attendee_count, attendee_domains_known: domains_known };
}

// ── current-vs-next boundary (pure, so the edges are testable offline) ────────

/**
 * Is this event happening RIGHT NOW at `atMs`, given a grace window?
 *
 * Current means either of:
 *   - genuinely in progress: start <= at < end (a 60-minute block you're 40
 *     minutes into is current no matter how big the grace window is), or
 *   - within grace of its start: |start - at| <= grace (the one that starts in
 *     three minutes, and the two-minute standup that ended a minute ago).
 */
export function isCurrent(event, atMs, graceMs) {
  const start = Date.parse(event?.start);
  const end = Date.parse(event?.end);
  if (Number.isNaN(start)) return false;
  const inProgress = !Number.isNaN(end) && start <= atMs && end > atMs;
  return inProgress || Math.abs(start - atMs) <= graceMs;
}

/**
 * Split a merged, sorted event list into what's current and what's upcoming.
 * `next` excludes anything already counted as current, so a caller never sees
 * the same meeting in both buckets.
 */
export function splitCurrentNext(events, atMs, graceMs) {
  const current = [];
  const upcoming = [];
  for (const e of events ?? []) {
    if (isCurrent(e, atMs, graceMs)) { current.push(e); continue; }
    const start = Date.parse(e?.start);
    if (!Number.isNaN(start) && start > atMs) upcoming.push(e);
  }
  const byStart = (a, b) => Date.parse(a.start) - Date.parse(b.start);
  return { current: current.sort(byStart), upcoming: upcoming.sort(byStart) };
}
