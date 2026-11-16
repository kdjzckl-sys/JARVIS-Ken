// @ts-check
/**
 * Market: which state a lead is in, which clock it lives on, and whether it is
 * in the FOCUS market that sorts to the top of the board and the dial queue.
 *
 * Kenneth, 2026-11-16: "make the CA leads are at the top of the speed dial and
 * in the pipeline and find more leads in CA to call".
 *
 * Pure and client-safe (Intl only, no node:fs): lib/leadOrder.mjs, the dialer,
 * the pipeline board and both dial screens all import it, so "is this a CA
 * lead" has ONE answer everywhere, the same rule leadOrder.mjs exists for.
 *
 * WHY THE CLOCK LIVES HERE TOO
 * ----------------------------
 * The dialer used to read every lead's clock as America/New_York, which was
 * true only while the book was NJ/NY. A California lead at 9:00 AM ET is a
 * 6:00 AM phone call. The TCPA window (8 AM-9 PM) is the CALLED PARTY's local
 * time, so the moment CA leads lead the queue the window has to be per lead.
 * When the HQ state and the phone's area code disagree (a NY firm whose DM
 * carries a 415 mobile), the lead is callable only when BOTH clocks allow it.
 */

/** The focus market. Edit this one line to move the top of every list. */
export const FOCUS_STATES = new Set(["CA"]);

export const US_STATES = new Set([
  "AL", "AK", "AZ", "AR", "CA", "CO", "CT", "DE", "FL", "GA", "HI", "ID", "IL",
  "IN", "IA", "KS", "KY", "LA", "ME", "MD", "MA", "MI", "MN", "MS", "MO", "MT",
  "NE", "NV", "NH", "NJ", "NM", "NY", "NC", "ND", "OH", "OK", "OR", "PA", "RI",
  "SC", "SD", "TN", "TX", "UT", "VT", "VA", "WA", "WV", "WI", "WY", "DC",
]);

/** Full names a CSV might carry instead of the code. */
const STATE_BY_NAME = {
  california: "CA", "new york": "NY", "new jersey": "NJ", connecticut: "CT",
  texas: "TX", florida: "FL", washington: "WA", oregon: "OR", nevada: "NV",
  arizona: "AZ", colorado: "CO", illinois: "IL", massachusetts: "MA",
  pennsylvania: "PA",
};

export const ET = "America/New_York";
export const PT = "America/Los_Angeles";

/**
 * State -> IANA zone. Split states take the zone most of their business
 * population sits in; only states west of Eastern are listed, everything else
 * is ET.
 */
const STATE_ZONE = {
  CA: PT, WA: PT, OR: PT, NV: PT,
  AZ: "America/Phoenix",
  CO: "America/Denver", UT: "America/Denver", NM: "America/Denver",
  WY: "America/Denver", MT: "America/Denver", ID: "America/Boise",
  TX: "America/Chicago", IL: "America/Chicago", MN: "America/Chicago",
  WI: "America/Chicago", IA: "America/Chicago", MO: "America/Chicago",
  AR: "America/Chicago", LA: "America/Chicago", MS: "America/Chicago",
  AL: "America/Chicago", OK: "America/Chicago", KS: "America/Chicago",
  NE: "America/Chicago", SD: "America/Chicago", ND: "America/Chicago",
  TN: "America/Chicago",
  AK: "America/Anchorage", HI: "Pacific/Honolulu",
};

const ZONE_ABBR = {
  [ET]: "ET", [PT]: "PT", "America/Chicago": "CT", "America/Denver": "MT",
  "America/Boise": "MT", "America/Phoenix": "MT", "America/Anchorage": "AKT",
  "Pacific/Honolulu": "HT",
};

/**
 * California area codes. A Pacific number puts the Pacific clock on the lead
 * whatever its HQ state says, because that is where the phone rings.
 */
export const CA_AREA_CODES = new Set([
  "209", "213", "279", "310", "323", "341", "350", "369", "408", "415", "424",
  "442", "510", "530", "559", "562", "619", "626", "628", "650", "657", "661",
  "669", "707", "714", "747", "760", "805", "818", "820", "831", "840", "858",
  "909", "916", "925", "949", "951",
]);

/** @param {unknown} v */
function normState(v) {
  const s = String(v ?? "").trim();
  if (!s) return "";
  const up = s.toUpperCase();
  if (US_STATES.has(up)) return up;
  return /** @type {Record<string,string>} */ (STATE_BY_NAME)[s.toLowerCase()] || "";
}

/**
 * The lead's HQ state, or "" when it can't be read.
 *
 * 1. `hq_state` on the deal (set by the BMW ingest since 2026-11-16).
 * 2. The "City, ST" segment the ingest has always appended to the note
 *    (bmwIngest.ts leadToDeal). Matched as a WHOLE " · " segment, never as
 *    free text: a note saying "plants in Hauppauge NY and Carson CA" must not
 *    make an NY firm Californian.
 *
 * @param {{ hq_state?: unknown, notes?: unknown } | null | undefined} lead
 */
export function stateOf(lead) {
  const hq = normState(lead?.hq_state);
  if (hq) return hq;
  const notes = String(lead?.notes ?? "");
  if (!notes) return "";
  const segs = notes.split(/\s*(?:·|Â·|�)\s*|\n/);
  for (let i = segs.length - 1; i >= 0; i--) {
    // Uppercase code only: "Called, ok" must not read as Oklahoma.
    const m = segs[i].trim().match(/^[A-Za-z][A-Za-z .'-]{1,40},\s*([A-Z]{2}|[A-Za-z ]{4,20})$/);
    if (!m) continue;
    const st = normState(m[1]);
    if (st) return st;
  }
  return "";
}

/** @param {string} st */
export function zoneOfState(st) {
  return /** @type {Record<string,string>} */ (STATE_ZONE)[st] || ET;
}

/** Pacific zone when the number carries a California area code, else "". @param {unknown} phone */
export function phoneZone(phone) {
  let d = String(phone ?? "").replace(/\D/g, "");
  if (d.length === 11 && d.startsWith("1")) d = d.slice(1);
  return d.length >= 10 && CA_AREA_CODES.has(d.slice(0, 3)) ? PT : "";
}

/**
 * Every clock that governs a call to this lead: the HQ zone, plus the phone's
 * zone when it differs. Never empty (defaults to ET, the old behaviour).
 * @param {{ hq_state?: unknown, notes?: unknown } | null | undefined} lead
 * @param {unknown} [phone]
 */
export function leadZones(lead, phone) {
  const zones = [zoneOfState(stateOf(lead))];
  const pz = phoneZone(phone);
  if (pz && !zones.includes(pz)) zones.push(pz);
  return zones;
}

/** 0 = focus market (sorts first), 1 = everything else. @param {any} lead */
export function focusRank(lead) {
  return FOCUS_STATES.has(stateOf(lead)) ? 0 : 1;
}

/** @param {string} tz */
export function zoneAbbr(tz) {
  return /** @type {Record<string,string>} */ (ZONE_ABBR)[tz] || tz;
}

/**
 * Wall clock in `tz`.
 * @param {string} tz
 * @param {Date} [now]
 */
export function localClock(tz, now = new Date()) {
  const parts = new Intl.DateTimeFormat("en-US", {
    timeZone: tz,
    hour: "2-digit",
    minute: "2-digit",
    hourCycle: "h23",
    weekday: "short",
  }).formatToParts(now);
  const get = (/** @type {string} */ t) => parts.find((p) => p.type === t)?.value ?? "";
  const hour = Number(get("hour")) % 24;
  const minute = Number(get("minute"));
  return { hour, minute, min: hour * 60 + minute, weekday: get("weekday") };
}

/** 13, 5 -> "1:05 PM". @param {number} h @param {number} m */
function fmt12(h, m) {
  const h12 = h % 12 === 0 ? 12 : h % 12;
  return `${h12}:${String(m).padStart(2, "0")} ${h < 12 ? "AM" : "PM"}`;
}

export const HARD = { open: 8, close: 21 };
export const SOFT = { open: 9, close: 18 };

/**
 * The calling window for one lead: hard block outside 8 AM-9 PM and a soft
 * warning outside 9 AM-6 PM / weekends, in EVERY zone the lead lives in.
 * Same shape as dialer.ts WindowState, so the screens can swap one for the other.
 *
 * @param {string[]} zones
 * @param {Date} [now]
 */
export function windowFor(zones, now = new Date()) {
  const zs = zones && zones.length ? zones : [ET];
  const clocks = zs.map((tz) => ({ tz, ...localClock(tz, now) }));
  const lead = clocks[0];
  let callable = true;
  let polite = true;
  /** @type {string[]} */
  const why = [];
  for (const c of clocks) {
    const weekend = c.weekday === "Sat" || c.weekday === "Sun";
    const label = `${fmt12(c.hour, c.minute)} ${zoneAbbr(c.tz)}`;
    if (c.hour < HARD.open || c.hour >= HARD.close) {
      callable = false;
      polite = false;
      why.push(
        c.hour < HARD.open
          ? `Too early: it is ${label} there. Callable from ${HARD.open}:00 AM ${zoneAbbr(c.tz)}.`
          : `Too late: it is ${label} there. The window closed at 9:00 PM ${zoneAbbr(c.tz)}.`,
      );
    } else if (weekend) {
      polite = false;
      why.push(`Weekend there (${label}). Business lines; expect voicemail.`);
    } else if (c.hour < SOFT.open || c.hour >= SOFT.close) {
      polite = false;
      why.push(`${label} there is outside business hours. Legal, but it lands badly on a cold B2B call.`);
    }
  }
  return {
    hour: lead.hour,
    minute: lead.minute,
    callable,
    polite,
    reason: why.join(" "),
    local: `${fmt12(lead.hour, lead.minute)} ${zoneAbbr(lead.tz)}`,
    tz: lead.tz,
  };
}
