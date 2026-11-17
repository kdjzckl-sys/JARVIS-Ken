/**
 * Note actions: what a call note TELLS JARVIS TO DO, read deterministically. Class C, no model.
 *
 * Kenneth 2026-11-16: "whenever I save the notes or whatever I type into the pipeline for the lead,
 * under certain instructions, like if it says to email them, I want you to email them, draft it in
 * my email, and I'll send that out. Other than that, you should be taking care of other things."
 *
 * So a note is read for five instructions, the ones his own notes actually carry (76 dated notes on
 * 2026-11-16, "11/12: Keeps hanging up, try tomorrow", "8/25: call at 4pm", "11/14: Not interested",
 * "11/16: Email him lastname@windrose.com"):
 *
 *   email          -> a draft in SHU Outlook (os/auctus/outbound/email-them). Never sent.
 *   callback       -> next_touch set to the day he named, and the time/window kept so the dialer
 *                     can put the lead on top when that time comes (a time a gatekeeper names is the
 *                     best decision-maker signal there is).
 *   not interested -> stage Lost, exactly what the dial console's "Not interested" key does. A
 *                     revisit he mentions ("possible ... next year") becomes next_touch.
 *   bad number     -> channels.phone_verified = false, exactly what "Bad number" does: the dialer
 *                     stops spending slots on it and bosch re-enriches it.
 *   number given   -> reported, never written: a new number in a note is a fact for him to confirm.
 *
 * WHAT IS NEVER READ. Only text Kenneth typed: a segment that opens with his date stamp ("11/12:"),
 * or text that is new in the save he just made. bmw's research prose is full of "No email found" and
 * dates, and none of it is an instruction.
 *
 * WHAT IS NEVER RE-APPLIED. Each instruction is keyed (lead id + a hash of the segment) and the caller
 * records the key once it acts. Without that, every re-save of "call back tomorrow" would push
 * next_touch forward a day forever, and his manual edits after the fact would be overwritten.
 *
 * Relative dates resolve against the NOTE's date, never the day it is read: "11/12: try tomorrow"
 * means 11/13 whether it is parsed that night or by Monday's sweep. A callback day already past is
 * due today, not lost.
 *
 * Pure: `today` (ET ISO date) is a parameter, nothing reads the clock. noteActions.test.mjs pins it.
 */

// ONE email-instruction pattern. INSTR in os/auctus/outbound/email-them/build.py is the same string;
// noteActions.test.mjs reads build.py and fails if they drift.
export const EMAIL_INSTR_SOURCE = String.raw`\b(?:e-?mail\s+(?:them|her|him|the\s+(?:owner|broker|contact|office|team))|(?:send|draft|write)\s+(?:(?:them|her|him)\s+)?(?:an?\s+)?(?:follow[- ]?up\s+)?e-?mail|e-?mail\s+draft|(?:shoot|drop)\s+(?:them|her|him)\s+an?\s+e-?mail|e-?mail\s+(?:is|was)\s+(?:the\s+)?(?:best|preferred)|(?:follow[- ]?up|reach\s+out)\s+(?:by|via|over|through)\s+e-?mail|prefers?\s+e-?mail)\b`;
export const EMAIL_INSTR = new RegExp(EMAIL_INSTR_SOURCE, "i");
const NEG_BEFORE = /(?:don'?t|do not|no need to|already|never|didn'?t)\s+(?:\w+\s+){0,2}$/i;

/** Same split as build.py's segments(): " / ", " · " and line breaks. */
export function splitSegments(notes) {
  // A stamp can also start mid-line: "contact@truarcpartners.com 11/16: ... call Tuesday" (TruArc,
  // 11-16) sat after an address on the same line and was read as bmw prose, so the callback never
  // fired. Split before any "M/D: " so his stamp always opens its own segment.
  return String(notes || "")
    .split(/\s+\/\s+|\s+·\s+|\n+|\s+(?=\d{1,2}\/\d{1,2}:\s)/)
    .map((s) => s.trim())
    .filter(Boolean);
}

export function instructsEmail(seg) {
  const s = String(seg || "");
  const m = EMAIL_INSTR.exec(s);
  return Boolean(m) && !NEG_BEFORE.test(s.slice(0, m.index).slice(-30));
}

/* ─────────────────────────────── dates ─────────────────────────────── */

const DAY_MS = 86_400_000;
const toUTC = (iso) => Date.UTC(+iso.slice(0, 4), +iso.slice(5, 7) - 1, +iso.slice(8, 10));
const fromUTC = (ms) => new Date(ms).toISOString().slice(0, 10);
export const addDays = (iso, n) => fromUTC(toUTC(iso) + n * DAY_MS);
export const daysBetween = (a, b) => Math.round((toUTC(b) - toUTC(a)) / DAY_MS);
export const weekday = (iso) => new Date(toUTC(iso)).getUTCDay(); // 0 = Sunday

function addMonths(iso, n) {
  const y = +iso.slice(0, 4);
  const m = +iso.slice(5, 7) - 1 + n;
  const d = +iso.slice(8, 10);
  const yy = y + Math.floor(m / 12);
  const mm = ((m % 12) + 12) % 12;
  const last = new Date(Date.UTC(yy, mm + 1, 0)).getUTCDate();
  return fromUTC(Date.UTC(yy, mm, Math.min(d, last)));
}

/** Sunday is not a calling day: roll it to Monday. Saturday stays (realtors work it). */
const callable = (iso) => (weekday(iso) === 0 ? addDays(iso, 1) : iso);
/** Next business day after `iso` (Fri -> Mon). */
const nextBusinessDay = (iso) => {
  let d = addDays(iso, 1);
  while (weekday(d) === 0 || weekday(d) === 6) d = addDays(d, 1);
  return d;
};

/** Resolve M/D(/Y) to an ISO date no later than `today` (a note is never from the future). */
function noteDay(mo, d, y, today) {
  const yy = y ? (y < 100 ? 2000 + y : y) : +today.slice(0, 4);
  if (mo < 1 || mo > 12 || d < 1 || d > 31) return null;
  let iso = fromUTC(Date.UTC(yy, mo - 1, d));
  if (+iso.slice(5, 7) !== mo) return null; // 2/30
  if (!y && iso > today) iso = fromUTC(Date.UTC(yy - 1, mo - 1, d));
  return iso;
}

/** "11/12: Keeps hanging up" -> { date: "2026-11-12", body: "Keeps hanging up" } */
export function datedSegment(seg, today) {
  const m = /^\s*(\d{1,2})\/(\d{1,2})(?:\/(\d{2,4}))?\s*[:\-–]\s*(.+)$/s.exec(String(seg || ""));
  if (!m) return null;
  const date = noteDay(+m[1], +m[2], m[3] ? +m[3] : 0, today);
  return date ? { date, body: m[4].trim() } : null;
}

const MONTHS = { jan: 1, feb: 2, mar: 3, apr: 4, may: 5, jun: 6, jul: 7, aug: 8, sep: 9, sept: 9, oct: 10, nov: 11, dec: 12 };
const WEEKDAYS = { sun: 0, mon: 1, tue: 2, tues: 2, wed: 3, thu: 4, thur: 4, thurs: 4, fri: 5, sat: 6 };

/** A future date written in the body ("11am 8/20 call", "call back july 31"), on/after the note day. */
function explicitDate(text, base) {
  const md = /(?<![\d-])(\d{1,2})\/(\d{1,2})(?:\/(\d{2,4}))?(?![\d-])/.exec(text);
  if (md) {
    const yy = md[3] ? (+md[3] < 100 ? 2000 + +md[3] : +md[3]) : +base.slice(0, 4);
    let iso = fromUTC(Date.UTC(yy, +md[1] - 1, +md[2]));
    if (!md[3] && iso < base && daysBetween(iso, base) > 180) iso = fromUTC(Date.UTC(yy + 1, +md[1] - 1, +md[2]));
    if (+iso.slice(5, 7) === +md[1]) return iso;
  }
  const mn = /\b(jan|feb|mar|apr|may|jun|jul|aug|sept?|oct|nov|dec)[a-z]*\.?\s+(\d{1,2})(?:st|nd|rd|th)?\b/i.exec(text);
  if (mn) {
    const mo = MONTHS[mn[1].toLowerCase()];
    let iso = fromUTC(Date.UTC(+base.slice(0, 4), mo - 1, +mn[2]));
    if (iso < base) iso = fromUTC(Date.UTC(+base.slice(0, 4) + 1, mo - 1, +mn[2]));
    return iso;
  }
  return null;
}

const WORD_NUM = { a: 1, an: 1, one: 1, two: 2, three: 3, four: 4, five: 5, six: 6, couple: 2, "couple of": 2, few: 3 };

/** The DAY a phrase points at, relative to the note's date. null = no day named. */
export function whenDay(text, base) {
  const t = String(text || "").toLowerCase();
  const ex = explicitDate(t, base);
  if (ex) return ex;
  const wd = /\b(?:next\s+|this\s+|on\s+)?(sun|mon|tues?|wed|thu(?:rs?)?|fri|sat)(?:day|nesday|rsday|urday)?\b\.?/.exec(t);
  if (wd && WEEKDAYS[wd[1]] !== undefined) {
    const want = WEEKDAYS[wd[1]];
    let d = addDays(base, 1);
    while (weekday(d) !== want) d = addDays(d, 1);
    return d;
  }
  if (/\b(?:tomorrow|tmrw|tmr)\b/.test(t)) return addDays(base, 1);
  if (/\b(?:later today|today|tonight|this (?:morning|afternoon|evening|aft)|shortly|in an? (?:hour|bit|few)|in \d+ (?:min(?:ute)?s?|hours?)|later)\b/.test(t)) return base;
  if (/\bnext week\b/.test(t)) {
    let d = addDays(base, 1);
    while (weekday(d) !== 1) d = addDays(d, 1);
    return d;
  }
  if (/\bend of (?:the )?week\b|\beow\b/.test(t)) {
    let d = base;
    while (weekday(d) !== 5) d = addDays(d, 1);
    return d;
  }
  const rel = /\bin (\d+|an?|one|two|three|four|five|six|couple(?: of)?|few) (day|week|month|year)s?\b/.exec(t);
  if (rel) {
    const n = /^\d+$/.test(rel[1]) ? +rel[1] : WORD_NUM[rel[1]] ?? 1;
    if (rel[2] === "day") return addDays(base, n);
    if (rel[2] === "week") return addDays(base, 7 * n);
    if (rel[2] === "month") return addMonths(base, n);
    return addMonths(base, 12 * n);
  }
  if (/\bnext month\b/.test(t)) return addMonths(base, 1);
  if (/\bnext year\b|\bin a year\b/.test(t)) return addMonths(base, 12);
  const q = /\bq([1-4])\b/.exec(t);
  if (q) {
    const y = +base.slice(0, 4);
    let iso = fromUTC(Date.UTC(y, (+q[1] - 1) * 3, 1));
    if (iso <= base) iso = fromUTC(Date.UTC(y + 1, (+q[1] - 1) * 3, 1));
    return iso;
  }
  const mo = /\b(?:in|after|by|until|till|come)\s+(jan|feb|mar|apr|may|jun|jul|aug|sept?|oct|nov|dec)[a-z]*\b/.exec(t);
  if (mo) {
    const m = MONTHS[mo[1]];
    let iso = fromUTC(Date.UTC(+base.slice(0, 4), m - 1, 1));
    if (iso <= base) iso = fromUTC(Date.UTC(+base.slice(0, 4) + 1, m - 1, 1));
    return iso;
  }
  return null;
}

const hhmm = (h, m = 0) => `${String(h).padStart(2, "0")}:${String(m).padStart(2, "0")}`;

/** "at 4" -> 16:00. A bare 1-7 is afternoon, 8-11 morning, 12 noon: business hours, not 4 a.m. */
function clock(h, m, ampm) {
  let hour = +h;
  const min = m ? +m : 0;
  if (hour > 23 || min > 59) return null;
  if (ampm) {
    const pm = /^p/i.test(ampm);
    if (pm && hour < 12) hour += 12;
    if (!pm && hour === 12) hour = 0;
  } else if (hour >= 1 && hour <= 7) hour += 12;
  return hhmm(hour, min);
}

const WINDOWS = [
  [/\bearly (?:in the )?morning\b|\bfirst thing\b/, "08:00", "09:30", "early morning"],
  [/\blate (?:in the )?afternoon\b/, "15:30", "17:30", "late afternoon"],
  [/\bafter lunch\b|\bafternoon\b|\bthis aft\b/, "13:00", "17:00", "afternoon"],
  [/\b(?:lunch|noon|midday)\b/, "12:00", "13:30", "around lunch"],
  [/\bend of (?:the )?day\b|\beod\b|\bevening\b|\bafter work\b|\btonight\b/, "16:30", "19:00", "end of day"],
  [/\bmorning\b/, "09:00", "12:00", "morning"],
];

/** A clock time ("at 12:15pm", "11am") or a window ("in the afternoon", "after 2"). */
export function whenTime(text) {
  const t = String(text || "");
  const ap = /\b(\d{1,2})(?::(\d{2}))?\s*(a\.?m\.?|p\.?m\.?)(?![a-z])/i.exec(t);
  if (ap) {
    const c = clock(ap[1], ap[2], ap[3]);
    if (c) return { time: c, window: null };
  }
  const at = /\b(at|around|after|before|by|until|til|till)\s+(\d{1,2})(?::(\d{2}))?\b(?!\s*(?:\/|-\d|\.\d|\d))/i.exec(t);
  if (at) {
    const c = clock(at[2], at[3], null);
    if (c) {
      const word = at[1].toLowerCase();
      const h = +c.slice(0, 2);
      if (word === "after") return { time: null, window: { from: c, to: hhmm(Math.min(h + 3, 20), +c.slice(3)), label: `after ${fmt12(c)}` } };
      if (word === "before" || word === "by" || word.startsWith("t") || word === "until") {
        return { time: null, window: { from: "09:00", to: c, label: `before ${fmt12(c)}` } };
      }
      return { time: c, window: null };
    }
  }
  for (const [re, from, to, label] of WINDOWS) {
    if (re.test(t.toLowerCase())) return { time: null, window: { from, to, label } };
  }
  return { time: null, window: null };
}

export function fmt12(hhmmStr) {
  const h = +hhmmStr.slice(0, 2);
  const m = hhmmStr.slice(3, 5);
  const h12 = h % 12 === 0 ? 12 : h % 12;
  return `${h12}${m === "00" ? "" : `:${m}`}${h < 12 ? "am" : "pm"}`;
}

/* ──────────────────────────── instructions ──────────────────────────── */

// "he'll call back", "will call me back": THEY call US. Not a callback for Kenneth to make.
const THEY_CALL = /\b(?:(?:he|she|they|it)(?:'ll|\s+will|\s+would|\s+should|\s+is going to)|will|said (?:he|she|they)(?:'d| would))\s+(?:call|get back|reach out|ring)(?:\s+(?:me|us))?(?:\s+back)?\b/gi;
const CALL_VERB = /\b(?:call(?:\s*back)?|callback|try(?:\s+(?:again|back))?|retry|follow[- ]?up|ring|circle back|reach (?:back )?out)\b/i;
const BARE_AGAIN = /\b(?:call\s*back|callback|try again|try back|follow[- ]?up)\b/i;
const CALLED = /\b(?:dialed|called|voicemail|vm|gk|gatekeeper|spoke|picked up|no answer|hung up|left (?:a )?(?:message|info|vm)|mailbox|busy)\b/i;
const NOT_INTERESTED = /\b(?:not interested|no go|not a (?:good )?fit|no thanks|not looking|we'?re (?:all )?set|no need for|(?:doesn'?t|don'?t) need)\b/i;
const SOFT_NO = /\b(?:possibl[ey]|maybe|in the future|down the road|later on|not (?:right )?now|at (?:the|this) (?:moment|time)|yet)\b/i;
const BAD_NUMBER = /\b(?:bad number|wrong number|disconnected|not in service|no longer in service|number (?:is )?(?:dead|invalid|no good))\b/i;
// The prospect asked to be removed ("he wants to be taken out of the system", CB Title 11-16). Not a
// soft no with a revisit date: Lost + DO NOT CONTACT, which the dialer, the script generator and the
// email lane all already exclude. "don't call until January" is a revisit, not a removal.
const REMOVE = /\b(?:(?:take|taken|took)\s+(?:me|him|her|them|us)?\s*(?:out of|off)\s+(?:the|your|our|their|his|her)?\s*(?:system|list|database|call list|calls)|remove[sd]?\s+(?:me|him|her|them|us)\s+from|stop calling|do not contact|dnc\b|(?:do not|don'?t)\s+call\s+(?:me|him|her|them|us|again|anymore)(?!\s+(?:back\s+)?(?:until|till|before|for|in|after)\b)|no (?:more )?(?:calls|contact)\s+(?:please|ever)|asked (?:us |me )?not to (?:call|contact))/i;
const PHONE_GIVEN = /\b(?:call|reach|try|dial|direct(?: line| dial)?|cell|mobile|number is|his number|her number|their number)\b[^.;]{0,40}?(\(?\b\d{3}\)?[-. ]\d{3}[-. ]\d{4}\b(?:\s*(?:x|ext\.?|extension)\s*\d{1,6})?)/i;

const digits = (s) => String(s || "").replace(/\D/g, "").replace(/^1(?=\d{10}$)/, "");

/**
 * Read ONE segment of Kenneth's text. `noteDate` anchors relative words; `today` caps "already past".
 * Returns every instruction found; the caller decides precedence across segments.
 */
export function parseInstruction(text, noteDate, today, ownPhone = "") {
  const t = String(text || "");
  const out = { email: instructsEmail(t), callback: null, notInterested: null, badNumber: BAD_NUMBER.test(t), phoneGiven: "", called: CALLED.test(t), remove: REMOVE.test(t) };
  if (out.remove) {
    out.email = false; // never draft to someone who asked to be removed
    return out;
  }

  const ours = t.replace(THEY_CALL, " ");
  if (CALL_VERB.test(ours)) {
    const day = whenDay(ours, noteDate);
    const { time, window } = whenTime(ours);
    let date = day;
    if (!date && (time || window)) date = noteDate;
    if (!date && BARE_AGAIN.test(ours)) date = nextBusinessDay(noteDate);
    if (date) {
      date = callable(date);
      out.callback = { date: date < today ? today : date, asked: date, time, window, overdue: date < today };
    }
  }

  if (NOT_INTERESTED.test(t)) {
    const revisit = whenDay(t, noteDate) ?? (SOFT_NO.test(t) ? addDays(noteDate, 90) : null);
    out.notInterested = { revisit: revisit && revisit > today ? callable(revisit) : null };
  }

  const ph = PHONE_GIVEN.exec(t);
  if (ph && digits(ph[1]).slice(0, 10) !== digits(ownPhone).slice(0, 10)) out.phoneGiven = ph[1].trim();
  return out;
}

/** 32-bit FNV-1a over the whitespace-normalized text, hex. Stable across processes and languages. */
export function hashText(s) {
  let h = 0x811c9dc5;
  const str = String(s || "").replace(/\s+/g, " ").trim().toLowerCase();
  for (let i = 0; i < str.length; i += 1) {
    h ^= str.charCodeAt(i);
    h = Math.imul(h, 0x01000193) >>> 0;
  }
  return h.toString(16).padStart(8, "0");
}

export const segmentKey = (id, seg) => `${id}:${hashText(seg)}`;

const OPEN_STAGES = new Set(["sourced", "contacted", "replied"]);

/**
 * Plan what to do for one lead. Nothing is written here: the server applies `patch`, records each
 * item's key, and starts the email draft.
 *
 * @param {object} deal  {id, notes, stage, next_touch, channels}
 * @param {object} ctx   {today, priorNotes?: string|null, seen?: (key) => boolean, windowDays?: number}
 *   priorNotes  the notes BEFORE this save (save path). Text not in them is new, so his even when
 *               undated. null/undefined (sweep path) = only his date-stamped segments count.
 *   windowDays  a dated instruction older than this is history, not an instruction (default 7).
 */
export function planNoteActions(deal, ctx) {
  const today = ctx.today;
  const windowDays = ctx.windowDays ?? 7;
  const prior = ctx.priorNotes == null ? null : new Set(splitSegments(ctx.priorNotes).map((s) => s.replace(/\s+/g, " ").toLowerCase()));
  const items = [];
  splitSegments(deal.notes).forEach((raw, pos) => {
    const dated = datedSegment(raw, today);
    const isNew = prior !== null && !prior.has(raw.replace(/\s+/g, " ").toLowerCase());
    if (!dated && !isNew) return; // bmw's prose, or an old undated line: never an instruction
    const noteDate = dated ? dated.date : today;
    if (daysBetween(noteDate, today) > windowDays) return;
    const key = segmentKey(deal.id, raw);
    if (ctx.seen && ctx.seen(key)) return;
    const text = dated ? dated.body : raw;
    items.push({ key, raw, text, noteDate, pos, actions: parseInstruction(text, noteDate, today, deal.channels?.phone) });
  });
  items.sort((a, b) => (a.noteDate === b.noteDate ? a.pos - b.pos : a.noteDate < b.noteDate ? -1 : 1));

  // Later instructions win: "not interested" then "actually call him Monday" is a callback.
  let callback = null;
  let notInterested = null;
  let email = false;
  let badNumber = false;
  let called = false;
  let remove = null;
  const phonesGiven = [];
  for (const it of items) {
    const a = it.actions;
    if (a.remove) remove = { from: it.raw };
    if (a.email) email = true;
    if (a.badNumber) badNumber = true;
    if (a.called || a.callback || a.notInterested || a.email) called = true;
    if (a.phoneGiven) phonesGiven.push(a.phoneGiven);
    // "Not interested, was in a conference call. try again" (Team Francesco, 11-16): whoever said no,
    // HE wrote "try again", so he is still working it. A no in the same breath as his own call-again
    // instruction is a callback; only a plain no goes to Lost.
    if (a.notInterested && !a.callback) {
      notInterested = { ...a.notInterested, from: it.raw };
      callback = null;
    } else if (a.callback) {
      callback = { ...a.callback, from: it.raw };
      notInterested = null;
    }
  }

  const patch = {};
  const summary = [];
  if (remove) {
    // A removal request is terminal and outranks every other instruction, including a later
    // callback or email: the person asked not to be contacted.
    if (OPEN_STAGES.has(deal.stage)) patch.stage = "lost";
    if (deal.next_touch) patch.next_touch = "";
    if (!/do not contact/i.test(deal.notes || "")) patch.appendNote = `DO NOT CONTACT: asked to be removed ("${remove.from}")`;
    summary.push(`asked to be removed: Lost + DO NOT CONTACT (note: "${remove.from}")`);
    return { items, patch, callback: null, notInterested: null, email: false, remove, phonesGiven, summary };
  }
  if (notInterested && OPEN_STAGES.has(deal.stage)) {
    patch.stage = "lost";
    const nt = notInterested.revisit || "";
    if (nt !== (deal.next_touch || "")) patch.next_touch = nt;
    summary.push(`moved to Lost (note: "${notInterested.from}")${notInterested.revisit ? `, revisit ${notInterested.revisit}` : ""}`);
  } else if (callback) {
    if (callback.date !== (deal.next_touch || "")) patch.next_touch = callback.date;
    const at = callback.time ? ` at ${fmt12(callback.time)}` : callback.window ? `, ${callback.window.label}` : "";
    summary.push(`callback ${callback.date}${at}${callback.overdue ? ` (asked for ${callback.asked}, now due)` : ""}`);
  }
  if (!patch.stage && called && deal.stage === "sourced") {
    patch.stage = "contacted";
    summary.push("sourced -> contacted (the note records a call)");
  }
  if (badNumber && deal.channels?.phone_verified !== false) {
    patch.phone_verified = false;
    summary.push("number marked bad (dialer skips it; bosch re-enriches)");
  }
  if (email) summary.push("email draft requested");
  for (const p of phonesGiven) summary.push(`number given on the call: ${p} (not applied; add it if it's the DM's line)`);

  return { items, patch, callback, notInterested, email, remove: null, phonesGiven, summary };
}

/**
 * Where a stored callback stands right now. `nowMin` = minutes past ET midnight.
 *   due-now     its time is within 15 min before to 90 min after now, or now is inside its window
 *   later-today due today, the time or window hasn't come yet
 *   today       due today with no time named
 *   passed      due today, the window or time is over
 *   overdue     due before today
 *   future      after today
 */
export function callbackStatus(cb, today, nowMin) {
  if (!cb || !cb.date) return null;
  if (cb.date > today) return "future";
  if (cb.date < today) return "overdue";
  const mins = (s) => +s.slice(0, 2) * 60 + +s.slice(3, 5);
  if (cb.time) {
    const t = mins(cb.time);
    if (nowMin < t - 15) return "later-today";
    return nowMin <= t + 90 ? "due-now" : "passed";
  }
  if (cb.window) {
    if (nowMin < mins(cb.window.from)) return "later-today";
    return nowMin <= mins(cb.window.to) ? "due-now" : "passed";
  }
  return "today";
}

export function callbackLabel(cb) {
  if (!cb) return "";
  const at = cb.time ? ` at ${fmt12(cb.time)}` : cb.window ? ` (${cb.window.label})` : "";
  return `${cb.date}${at}`;
}
