/**
 * DM reach: for each open lead, how likely THIS dial puts Kenneth on the phone with the decision-maker
 * rather than an assistant, a receptionist or a gatekeeper. Class C, deterministic, no model.
 *
 * Kenneth 2026-11-16: "pulls up the leads on the speed dialer that are open right now and have the
 * highest rate of getting to a DM instead of an assistant or a gatekeeper."
 *
 * THE EVIDENCE, AND HOW THIN IT IS. The recovered call tape (bin/trainer/mine.py ->
 * areas/sales-trainer/ground-truth/calls.jsonl) held 105 outcomes on 2026-11-16: 47 voicemail, 30
 * gatekeeper, 21 callback, 3 live decision-maker conversations. Three. A per-lead "DM rate" learned
 * from that alone would be noise dressed as a number. So every rate here is a PRIOR updated by the
 * tape, with its sample size printed next to it, the same posterior learn.py uses for connect rate:
 *
 *     posterior = (hits + prior * K) / (n + K),   K = 10
 *
 * n = 0 says `prior`, n < K says `blended`, n >= K says `observed`. As Kenneth dials, the tape grows
 * and the observed counts take over from the priors without anyone editing this file.
 *
 * WHAT DRIVES IT, in order of weight:
 *   1. The LINE. A direct dial, a cell or an extension rings the decision-maker; a firm's main line or
 *      a switchboard shared by seven firms rings a receptionist. This is the structural fact, and it is
 *      what the priors encode. Tape check, 2026-11-16: main lines picked up 69% of the time and
 *      produced 0 decision-makers; direct lines picked up 43% of the time.
 *   2. The SEGMENT, measured. How often a human answer on this kind of firm was a gatekeeper, shrunk
 *      toward the book-wide rate. Realtors and property managers answer their own phones; PE, title and
 *      mortgage shops have a front desk.
 *   3. THIS LEAD'S own history. Reached the DM here before: up. A gatekeeper picked up here: down. The
 *      call went to the DM's own voicemail ("left it on Ted's voicemail"): that line rings them, up.
 *   4. NOW. A callback Kenneth was told to make at 4:00 is the best DM signal there is, at 4:00. Outside
 *      9-5 the front desk is usually gone (a prior, labeled as one). A closed office answers less.
 *
 * Score to rank by: pReach = P(someone answers) x P(it is the DM | someone answered), i.e. expected
 * decision-maker conversations per dial. The screen shows pDm as "DM x% when answered", the number he
 * asked for, and ranks by pReach so a line that never picks up can't top the list on a ratio alone.
 *
 * Pure: the tape, the lead and the clock are all passed in. dmReach.test.mjs pins it.
 */
import { windowFor } from "./market.mjs";

export const K = 10;

/** Structural priors. Labeled `prior` on screen until the tape outweighs them. */
export const LINE = {
  extension: { answer: 0.35, dm: 0.7, label: "extension, straight to a desk" },
  direct: { answer: 0.35, dm: 0.8, label: "direct line / cell" },
  verified: { answer: 0.4, dm: 0.45, label: "verified number, line type unknown" },
  unverified: { answer: 0.45, dm: 0.3, label: "unverified number" },
  guessed: { answer: 0.3, dm: 0.3, label: "guessed number" },
  "main-line": { answer: 0.6, dm: 0.15, label: "firm main line" },
  shared: { answer: 0.6, dm: 0.1, label: "switchboard shared with other firms" },
  "toll-free": { answer: 0.65, dm: 0.05, label: "toll-free, expect an IVR" },
};

const DIRECT_RE =
  /\bdirect[\s-]+(?:dial|line|tel|number|phone|#)\b|\bphone is (?:the |a |his |her |their )?direct\b|\bown card\b|\b(?:cell|mobile)(?:\s+(?:phone|number|#))?\s*[:\-]?\s*\(?\d{3}/i;
const MAIN_RE = /main[- ]line|switchboard|front desk|office line|general line/i;
const GUESS_RE = /\bguessed\b/i;
const TOLL_FREE = new Set(["800", "833", "844", "855", "866", "877", "888"]);
const EXT_RE = /(?:\s*(?:,|;|#|ext\.?|extension|x)\s*)(\d{1,6})\s*$/i;

/**
 * The line a number rings. Same precedence as lib/dialer.ts phoneConfidence (guessed, then main-line,
 * then verified) with two refinements it doesn't need: an extension or a "direct" mark in bmw's notes
 * means a person's desk, and a number shared with other firms is a switchboard whatever it is marked.
 */
export function lineTypeOf(x) {
  if (x.tollFree) return "toll-free";
  if (x.shared) return "shared";
  if (x.ext) return "extension";
  const hay = `${x.notes || ""} ${x.subtitle || ""}`;
  if (x.confidence === "guessed" || GUESS_RE.test(hay)) return "guessed";
  if (x.confidence === "main-line" || MAIN_RE.test(hay)) return "main-line";
  if (DIRECT_RE.test(hay)) return "direct";
  if (x.confidence === "direct") return "verified";
  return "unverified";
}

/** Line input for a raw deals.json record (the tape join has deals, not dial rows). */
export function dealLineInput(deal) {
  const ch = deal.channels || {};
  const phone = String(ch.phone || "");
  const digits = phone.replace(EXT_RE, "").replace(/\D/g, "").replace(/^1(?=\d{10}$)/, "");
  const hay = `${deal.notes || ""} ${deal.subtitle || ""}`;
  return {
    tollFree: TOLL_FREE.has(digits.slice(0, 3)),
    shared: false,
    ext: EXT_RE.test(phone),
    confidence: GUESS_RE.test(hay) ? "guessed" : /main[- ]line/i.test(hay) ? "main-line" : ch.phone_verified === true ? "direct" : "unverified",
    notes: deal.notes,
    subtitle: deal.subtitle,
  };
}

/** Same rules, same order as bin/trainer/mine.py SEGMENTS, so the tape and the queue agree. */
const SEGMENTS = [
  ["mortgage", /\bmortgage\b|\blending\b|\bloan\b|\bfunding\b|\bLO\b/i],
  ["title", /\btitle\b|\bsettlement\b|\bescrow\b/i],
  ["property-mgmt", /\bproperty manage|\bpropert(?:y|ies) mgmt\b|\bmanagement\b/i],
  ["ib-pe-vc", /\bcapital\b|\bpartners\b|\bventure\b|\bequity\b|\badvisors\b|\bholdings\b/i],
  ["re-brokerage", /\brealt|\bbroker|\breal estate\b|\bhomes\b|\bproperties\b/i],
];

export function segmentOf(title, subtitle = "", notes = "") {
  const hay = `${title} ${title} ${subtitle} ${String(notes || "").slice(0, 600)}`;
  for (const [name, re] of SEGMENTS) if (re.test(hay)) return name;
  return "other";
}

const OWN_VM = /\b(?:his|her|[A-Z][a-z]+'s)\s+(?:voicemail|voice mail|vm)\b/;
const NOT_OWN_VM = /didn'?t go to (?:his|her|[A-Z][a-z]+'s)\s+(?:voicemail|voice mail|vm)/i;

/** One tape row -> dm | gk | human (someone, unknown who) | none (voicemail / no answer) | null (skip). */
export function outcomeOf(row) {
  const d = row.disposition;
  if (d === "bad-number") return null;
  if (row.gk_outcome === "passed" || d === "conversation" || d === "meeting" || d === "not-interested") return "dm";
  if (d === "gatekeeper") return "gk";
  if (d === "callback" || d === "dnc") return "human";
  return "none";
}

const blank = () => ({ dials: 0, human: 0, dm: 0, gk: 0 });
function bump(b, o) {
  b.dials += 1;
  if (o !== "none") b.human += 1;
  if (o === "dm") b.dm += 1;
  if (o === "gk") b.gk += 1;
}

/**
 * Aggregate the tape. `leadOf(company)` -> {line, segment} for the lead that row is about, or null when
 * the company is no longer in the book (its row still counts toward its own tape segment).
 */
export function buildModel(rows, leadOf) {
  const line = {};
  const seg = {};
  const all = blank();
  const byLead = new Map();
  for (const r of rows || []) {
    const o = outcomeOf(r);
    if (!o) continue;
    const info = leadOf ? leadOf(r.company) : null;
    const L = info?.line ?? "unverified";
    const S = info?.segment ?? r.segment ?? "other";
    bump((line[L] ??= blank()), o);
    bump((seg[S] ??= blank()), o);
    bump(all, o);
    const k = String(r.company || "").trim().toLowerCase();
    const h = byLead.get(k) ?? { ...blank(), ownVm: 0, last: "" };
    bump(h, o);
    const ev = String(r.evidence || "");
    if (o === "none" && OWN_VM.test(ev) && !NOT_OWN_VM.test(ev)) h.ownVm += 1;
    if (String(r.date || "") > h.last) h.last = String(r.date || "");
    byLead.set(k, h);
  }
  return { line, seg, all, byLead, rows: (rows || []).length };
}

const clamp = (p, lo = 0.02, hi = 0.95) => Math.min(hi, Math.max(lo, p));
const post = (prior, hits, n) => (hits + prior * K) / (n + K);
/** Scale the ODDS of p by m: keeps p in (0,1) however many factors stack. */
const withOdds = (p, m) => {
  const q = clamp(p, 0.001, 0.999);
  const o = (q / (1 - q)) * m;
  return o / (1 + o);
};
const pct = (p) => `${Math.round(p * 100)}%`;
const basisOf = (n) => (n === 0 ? "prior" : n < K ? "blended" : "observed");
const DESK_LINES = new Set(["main-line", "shared", "unverified", "verified", "guessed"]);

/**
 * Score one dial row.
 *
 * @param {object} lead  a CallTarget: {title, subtitle, notes, phoneConfidence, phoneExt, tollFree,
 *                       sharesNumberWith, openToday?: {s}, callback?: {status, label}}
 * @param {object} model buildModel() output
 * @param {object} now   {min: minutes past ET midnight, weekday: 0-6 (ET)}
 */
export function scoreLead(lead, model, now) {
  const L = lineTypeOf({
    tollFree: lead.tollFree,
    shared: (lead.sharesNumberWith || []).length > 0,
    ext: Boolean(lead.phoneExt),
    confidence: lead.phoneConfidence,
    notes: lead.notes,
    subtitle: lead.subtitle,
  });
  const prior = LINE[L];
  const lb = model.line[L] ?? blank();
  let pAns = post(prior.answer, lb.human, lb.dials);
  let pDm = post(prior.dm, lb.dm, lb.dm + lb.gk);
  const nDm = lb.dm + lb.gk;
  const why = [`${prior.label}: DM ${pct(pDm)} when answered (${basisOf(nDm)}, n=${nDm}), picks up ${pct(pAns)} (n=${lb.dials})`];

  // Segment, measured: share of human answers that were a gatekeeper, shrunk toward the book's.
  const S = segmentOf(lead.title, lead.subtitle, lead.notes);
  const sb = model.seg[S];
  const a = model.all;
  if (sb && sb.human > 0 && a.human > 0) {
    const rAll = (a.gk + 1) / (a.human + 2);
    const rS = (sb.gk + rAll * K) / (sb.human + K);
    const m = Math.min(2, Math.max(0.5, ((1 - rS) / rS) / ((1 - rAll) / rAll)));
    if (Math.abs(m - 1) >= 0.05) {
      pDm = withOdds(pDm, m);
      why.push(`${S}: gatekeeper on ${sb.gk} of ${sb.human} answered calls vs ${a.gk} of ${a.human} overall (x${m.toFixed(2)})`);
    }
  }

  // This lead's own tape.
  const h = model.byLead.get(String(lead.title || "").trim().toLowerCase());
  if (h) {
    if (h.dm > 0) {
      pDm = withOdds(pDm, 3);
      why.push("you reached the DM on this line before");
    } else if (h.gk > 0) {
      pDm = withOdds(pDm, 0.5);
      why.push(`a gatekeeper answered here ${h.gk}x`);
    }
    if (h.ownVm > 0 && h.dm === 0) {
      pDm = withOdds(pDm, 2);
      why.push("went to the DM's own voicemail before: this line rings them");
    }
    const silent = h.dials - h.human;
    if (h.human === 0 && silent > 0) {
      pAns *= Math.max(0.5, 0.85 ** silent);
      why.push(`${silent} dial${silent > 1 ? "s" : ""} on file, nobody picked up`);
    }
  }

  // Now. Priors, labeled as priors.
  const st = lead.openToday?.s;
  const weekend = now.weekday === 0 || now.weekday === 6;
  const offHours = weekend || now.min < 9 * 60 || now.min >= 17 * 60;
  if (DESK_LINES.has(L)) {
    if (st === "closed-today" || st === "closed-for-today" || st === "opens-later") {
      pAns *= 0.4;
      why.push("office closed right now, fewer pickups");
    } else if (offHours && st !== "open-now") {
      pAns *= 0.5;
    }
    if (offHours) {
      pDm = withOdds(pDm, 1.6);
      why.push("outside 9-5 the front desk is usually gone (prior)");
    } else if (now.min >= 12 * 60 && now.min < 13 * 60) {
      pDm = withOdds(pDm, 1.2);
      why.push("lunch hour, desk coverage thins (prior)");
    }
  } else if (st === "open-now") {
    pAns *= 1.1;
  }

  const cb = lead.callback;
  if (cb && cb.status === "due-now") {
    pDm = withOdds(pDm, 3);
    pAns *= 1.3;
    why.unshift(`you were told to call ${cb.label}: that time is now`);
  } else if (cb && (cb.status === "today" || cb.status === "overdue")) {
    pDm = withOdds(pDm, 1.5);
    why.push(`callback due ${cb.label}`);
  }

  pAns = clamp(pAns);
  pDm = clamp(pDm);
  return {
    line: L,
    segment: S,
    pAnswer: round(pAns),
    pDm: round(pDm),
    pReach: round(pAns * pDm),
    basis: basisOf(nDm),
    n: nDm,
    why,
  };
}

const round = (p) => Math.round(p * 1000) / 1000;

/**
 * "Open right now" tiers for the DM-first view, lower first. A callback whose time is now leads the
 * whole list; then businesses open now (posted hours), likely open, unknown hours, opening later,
 * closed. Within a tier: pReach, highest first.
 */
export function dmTier(lead) {
  if (lead.callback?.status === "due-now") return 0;
  const s = lead.openToday?.s;
  if (s === "open-now") return 1;
  if (s === "likely-open") return 2;
  if (!s || s === "unknown") return 3;
  if (s === "opens-later") return 4;
  return 5;
}

export const DM_TIER_LABEL = ["Callback due now", "Open now", "Likely open", "Hours unknown", "Opens later today", "Closed now"];

/**
 * Stable DM-first order. Kenneth's red flag ("pushed down") still sinks within a tier.
 *
 * 2026-11-16, California focus: a callback due now still leads (he promised that call), then every
 * focus-market lead that is inside ITS OWN calling window, then the tiers as before. A row that
 * carries `zones` and is outside its local 8 AM-9 PM window drops to "Closed now", whatever its
 * posted hours say: at 9 AM ET a California office is a 6 AM call. Rows without `zones` (older
 * callers, the tests) are untouched.
 *
 * @param {any[]} rows
 * @param {Date} [now]
 */
export function orderDmFirst(rows, now = new Date()) {
  const tierOf = (r) => {
    const t = dmTier(r);
    if (t !== 0 && Array.isArray(r.zones) && r.zones.length && !windowFor(r.zones, now).callable) return 5;
    return t;
  };
  return rows
    .map((r, i) => {
      const t = tierOf(r);
      return { r, i, t, lead: t === 0 ? 0 : r.focus && t !== 5 ? 1 : 2 };
    })
    .sort((x, y) =>
      x.lead - y.lead ||
      x.t - y.t ||
      (x.r.priority === "red" ? 1 : 0) - (y.r.priority === "red" ? 1 : 0) ||
      (y.r.dmReach?.pReach ?? 0) - (x.r.dmReach?.pReach ?? 0) ||
      x.i - y.i,
    )
    .map((x) => x.r);
}
