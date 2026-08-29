/**
 * Speed-dial console — deterministic core.
 *
 * WHAT THIS IS, AND WHAT IT DELIBERATELY IS NOT
 * ---------------------------------------------
 * This is a POWER dialer: it builds the call order, pre-loads the context, and
 * logs the outcome in one keystroke. Kenneth still initiates every single call
 * himself, one at a time.
 *
 * It is NOT a predictive/parallel/auto dialer. Nothing here places a call, dials
 * ahead, or opens more lines than the human on them. That line is not a style
 * preference — a system that dials on its own is an autodialer, and pointing one
 * at the mobile numbers that make up much of this list is exactly the exposure a
 * one-person shop cannot carry. The whole speed win below comes from removing
 * DEAD TIME between calls, not from placing calls without a human.
 *
 * WHERE THE TIME ACTUALLY GOES (the thing being optimized)
 * -------------------------------------------------------
 * Measured shape of a manual dial today: find the next lead (~40s) + read the
 * context (~30s) + find/dial the number (~15s) + the call itself + write the
 * outcome down (~60s). Everything except the call is overhead, and it is roughly
 * 2 minutes per dial. At ~10 dials/hour that is most of the hour.
 *
 * The console attacks the overhead, in order of payoff:
 *   1. The queue is pre-ranked        -> 40s becomes 0
 *   2. The script is PREFETCHED       -> generation is 2-8s and happens during
 *                                        the previous call, not after it
 *   3. Disposition is one keypress    -> 60s becomes ~3s
 * Realistic result is 25-35 dials/hour, not 100. Anyone promising 100 is
 * describing a parallel dialer and quietly handing you its liabilities.
 */
import {
  PIPELINES,
  autoPriorityScore,
  type Deal,
  type PipelineKey,
} from "@/config/pipelines";

/* ────────────────────────────── calling window ────────────────────────────── */

/**
 * Hard block outside 08:00–21:00, soft warning outside 09:00–18:00, both in the
 * called party's time. Every lead in this pipeline is NJ/NY by standing rule
 * (CLAUDE.md footprint gate), so America/New_York IS the called party's zone —
 * this is not an approximation for this list, and it stops being correct the
 * moment the footprint changes.
 */
export const HARD_WINDOW = { open: 8, close: 21 };
export const SOFT_WINDOW = { open: 9, close: 18 };

export interface WindowState {
  hour: number;
  minute: number;
  callable: boolean;
  polite: boolean;
  reason: string;
}

export function callingWindow(now: Date = new Date()): WindowState {
  // Read the wall clock in ET regardless of the box's own timezone.
  const parts = new Intl.DateTimeFormat("en-US", {
    timeZone: "America/New_York",
    hour: "numeric",
    minute: "numeric",
    hour12: false,
    weekday: "short",
  }).formatToParts(now);
  const get = (t: string) => parts.find((p) => p.type === t)?.value ?? "";
  const hour = Number(get("hour")) % 24;
  const minute = Number(get("minute"));
  const weekday = get("weekday");
  const isWeekend = weekday === "Sat" || weekday === "Sun";

  const callable = hour >= HARD_WINDOW.open && hour < HARD_WINDOW.close;
  const polite = !isWeekend && hour >= SOFT_WINDOW.open && hour < SOFT_WINDOW.close;

  let reason = "";
  if (!callable) {
    reason = `Outside the calling window — it is ${String(hour).padStart(2, "0")}:${String(
      minute,
    ).padStart(2, "0")} ET. Dialing is blocked until ${HARD_WINDOW.open}:00 ET.`;
  } else if (isWeekend) {
    reason = "Weekend — these are business lines. Expect voicemail; consider a weekday.";
  } else if (!polite) {
    reason = `${String(hour).padStart(2, "0")}:${String(minute).padStart(2, "0")} ET is outside business hours. Legal, but it lands badly on a cold B2B call.`;
  }
  return { hour, minute, callable, polite, reason };
}

/* ─────────────────────────────── phone hygiene ─────────────────────────────── */

/**
 * Do-not-contact signal in free text. Mirrors the regex the lambo script route
 * already enforces, so a lead the script generator refuses to write for can
 * never be silently dialable from the console either.
 */
export const DO_NOT_CONTACT =
  /\b(do not (contact|call)|dnc|opt(ed)?[- ]out|unsubscribe|remove me|no soliciting|litigat)/i;

/** Digits only, US 10-digit normalized. Returns "" when it isn't dialable. */
export function normalizePhone(raw: string): string {
  const d = (raw || "").replace(/\D/g, "");
  if (d.length === 11 && d.startsWith("1")) return d.slice(1);
  if (d.length === 10) return d;
  return "";
}

export function formatPhone(raw: string): string {
  const n = normalizePhone(raw);
  if (!n) return (raw || "").trim();
  return `(${n.slice(0, 3)}) ${n.slice(3, 6)}-${n.slice(6)}`;
}

/**
 * How much to trust the number, read out of bmw's own prose marks. bmw records
 * `main-line` / `guessed` in notes; a direct dial is the unmarked default. This
 * is surfaced on screen because dialing a main line is a different call —
 * you are going to meet a gatekeeper and should open differently.
 */
export type PhoneConfidence = "direct" | "main-line" | "guessed" | "unverified";

export function phoneConfidence(deal: Deal): PhoneConfidence {
  const ch = deal.channels || {};
  const hay = `${deal.notes || ""} ${deal.subtitle || ""}`;
  if (/\bguessed\b/i.test(hay)) return "guessed";
  if (/main[- ]line/i.test(hay)) return "main-line";
  if (ch.phone_verified === true) return "direct";
  return "unverified";
}

/* ──────────────────────────────── the queue ───────────────────────────────── */

export interface CallTarget {
  id: string;
  title: string;
  subtitle: string;
  stage: string;
  phone: string;
  phoneDisplay: string;
  phoneConfidence: PhoneConfidence;
  /** Where the number came from — surfaced so a harvested number is never
   *  mistaken for one bmw verified by hand. */
  phoneSource: "pipeline" | "enrichment";
  rank: number;
  band: string;
  score: number;
  notes: string;
  nextAction: string;
  lastContacted: string;
  attemptsLogged: number;
}

export interface QueueOptions {
  /** Only leads that have never been dialed (fresh cold list). */
  freshOnly?: boolean;
  /** Only leads already dialed at least once (the callback pass). */
  callbacksOnly?: boolean;
  /** Include company-owned offices. Off by default — see the exclusion note. */
  includeCorporate?: boolean;
  /**
   * Which stages are in view.
   *
   * `"cold"` (default) is the WORK ORDER and the historical behaviour: sourced
   * and contacted only. A lead at `replied` or past it is in a human
   * conversation Lambo owns, and opening a cold call on them would be wrong —
   * that guard is load-bearing and stays the default for every existing caller.
   *
   * `"all"` is BROWSING, not a bigger cold list. It reaches every stage so the
   * phone can show "who is at Meeting" and return a call. Everything else that
   * excludes a lead — DNC, disqualified, `enterprise:` source, corporate
   * segment, no phone — still applies identically, so a count shown against a
   * stage is always exactly the rows that stage will render.
   */
  stageScope?: "cold" | "all";
  /** Restrict to one stage key. Implies the stage is in view. */
  stage?: string;
  limit?: number;
}

/**
 * Build the call order. Deterministic — same deals in, same order out, no model.
 *
 * Exclusions are hard, in this order, and each one is a real failure mode:
 *   - no dialable number      -> nothing to call
 *   - disqualified            -> already dead, calling it is a wasted slot
 *   - do-not-contact signal   -> the one exclusion that is not about efficiency
 *   - terminal stage          -> won/lost are out of the work order
 *   - stage >= replied        -> human-owned; a cold-call opener would be wrong
 *   - source `enterprise:`    -> deals.json holds TWO pipelines and only the
 *                                source prefix separates them. The enterprise
 *                                Fortune targets are a different motion with a
 *                                different buyer; cold-dialing them off this
 *                                queue would be a category error, not a bad call.
 *   - segment `corporate`     -> a company-owned office does not choose its own
 *                                ops software; procurement is central. The board
 *                                already hides these from the dial view and the
 *                                offline boutique-filter guards the CSV queue —
 *                                this is the third gate on the same rule.
 */
export function buildQueue(
  deals: Deal[],
  today: string,
  attemptsById: Map<string, number>,
  opts: QueueOptions = {},
  /**
   * Enrichment sidecar: lead id -> a dialable number bosch harvested. deals.json
   * is never written by enrichment, so without this join a recovered number is
   * invisible to the console and the work was wasted. Accepts `verified` and
   * `main-line`; the acceptance rule lives in lib/enrichment.ts.
   */
  enrichedPhones: Map<string, { value: string; confidence: string }> = new Map(),
): CallTarget[] {
  const stages = PIPELINES.auctus.stages;
  const stageIndex = new Map(stages.map((s, i) => [s.key, i]));
  const repliedIdx = stageIndex.get("replied") ?? 2;

  const out: CallTarget[] = [];
  for (const deal of deals) {
    const enriched = enrichedPhones.get(deal.id);
    // deals.json wins when it has one — it is the human-curated store. The
    // sidecar only fills a genuine hole.
    const ownPhone = normalizePhone((deal.channels || {}).phone || "");
    const phone = ownPhone || normalizePhone(enriched?.value || "");
    if (!phone) continue;
    const usedEnriched = !ownPhone;
    if (deal.qual?.disqualified) continue;
    if (DO_NOT_CONTACT.test(`${deal.notes || ""} ${deal.next_action || ""}`)) continue;
    if (String(deal.source || "").startsWith("enterprise:")) continue;
    if (!opts.includeCorporate && deal.segment === "corporate") continue;

    const idx = stageIndex.get(deal.stage);
    if (idx === undefined) continue;
    // replied+ is lambo's, not a cold dial. Relaxed ONLY for an explicit
    // browse (`stageScope: "all"`), never for the default work order.
    if (opts.stageScope !== "all" && idx >= repliedIdx) continue;
    if (opts.stage && deal.stage !== opts.stage) continue;

    const attempts = attemptsById.get(deal.id) ?? 0;
    if (opts.freshOnly && attempts > 0) continue;
    if (opts.callbacksOnly && attempts === 0) continue;

    out.push({
      id: deal.id,
      title: deal.title,
      subtitle: deal.subtitle || "",
      stage: deal.stage,
      phone,
      phoneDisplay: formatPhone(phone),
      // A number that came from the sidecar carries the sidecar's own honest
      // label (a contact-page number is `main-line`, not a DM direct dial) —
      // not the deal-notes heuristic, which knows nothing about it.
      phoneConfidence: usedEnriched
        ? ((enriched?.confidence as PhoneConfidence) ?? "main-line")
        : phoneConfidence(deal),
      phoneSource: usedEnriched ? "enrichment" : "pipeline",
      rank: autoPriorityScore(deal, today),
      band: deal.qual?.band || "cold",
      score: deal.qual?.score ?? 0,
      notes: deal.notes || "",
      nextAction: deal.next_action || "",
      lastContacted: deal.last_contacted || "",
      attemptsLogged: attempts,
    });
  }

  out.sort((a, b) => {
    // Fewer prior attempts first: a lead dialed 3 times without contact is worth
    // less than an equally-ranked one never tried. Then work-rank, then name for
    // a stable order across reloads.
    if (a.attemptsLogged !== b.attemptsLogged) return a.attemptsLogged - b.attemptsLogged;
    if (b.rank !== a.rank) return b.rank - a.rank;
    return (a.title || "").localeCompare(b.title || "");
  });

  return opts.limit ? out.slice(0, opts.limit) : out;
}

/* ───────────────────────────── dispositions ──────────────────────────────── */

/**
 * The outcome vocabulary. Kept SHORT on purpose — a disposition list long enough
 * to need reading defeats the point. Each maps to a stage effect and a callback
 * interval so the pipeline updates itself without a second decision.
 *
 * `stage: null` means leave the stage alone. `disqualify` is the only
 * irreversible-feeling one and is deliberately the least convenient key.
 */
export interface Disposition {
  key: string;
  hotkey: string;
  label: string;
  stage: string | null;
  /** Days until the next touch. null = clear it (handed off / dead). */
  followUpDays: number | null;
  disqualify?: boolean;
  /** Flags the number itself as bad — feeds bosch's re-enrichment queue. */
  badNumber?: boolean;
  connected: boolean;
}

export const DISPOSITIONS: Disposition[] = [
  { key: "no-answer",     hotkey: "1", label: "No answer",        stage: null,        followUpDays: 2,    connected: false },
  { key: "voicemail",     hotkey: "2", label: "Left voicemail",   stage: "contacted", followUpDays: 4,    connected: false },
  { key: "gatekeeper",    hotkey: "3", label: "Gatekeeper",       stage: "contacted", followUpDays: 3,    connected: false },
  { key: "conversation",  hotkey: "4", label: "Conversation",     stage: "contacted", followUpDays: 7,    connected: true  },
  { key: "meeting",       hotkey: "5", label: "Meeting booked",   stage: "meeting",   followUpDays: null, connected: true  },
  { key: "callback",      hotkey: "6", label: "Call back later",  stage: "contacted", followUpDays: 5,    connected: true  },
  { key: "not-interested",hotkey: "7", label: "Not interested",   stage: "lost",      followUpDays: null, connected: true  },
  { key: "bad-number",    hotkey: "8", label: "Bad number",       stage: null,        followUpDays: null, badNumber: true,  connected: false },
  { key: "dnc",           hotkey: "9", label: "Do not call",      stage: "lost",      followUpDays: null, disqualify: true, connected: true  },
];

export const DISPOSITION_BY_KEY = new Map(DISPOSITIONS.map((d) => [d.key, d]));

/* ──────────────────────────── stage views (phone) ─────────────────────────── */

export interface StageView {
  key: string;
  label: string;
  /**
   * True for sourced/contacted: a cold opener is appropriate.
   *
   * False from `replied` on. Those leads are reachable and worth calling BACK —
   * that is the whole reason the phone can see them — but they are not cold
   * list, and the UI says so rather than letting the distinction quietly rot.
   */
  cold: boolean;
}

/**
 * Every Auctus stage, in funnel order, tagged with whether it is cold-dialable.
 *
 * Derived from `PIPELINES.auctus.stages` rather than retyped, so a stage added
 * to the pipeline config appears on the phone without a second edit — and, more
 * to the point, cannot silently go MISSING from it.
 */
export const STAGE_VIEWS: StageView[] = (() => {
  const stages = PIPELINES.auctus.stages;
  const repliedIdx = stages.findIndex((s) => s.key === "replied");
  return stages.map((s, i) => ({
    key: s.key,
    label: s.label,
    cold: repliedIdx === -1 ? i < 2 : i < repliedIdx,
  }));
})();

/** YYYY-MM-DD, n days from `from`. */
export function addDays(from: string, days: number): string {
  const d = new Date(`${from}T12:00:00Z`);
  d.setUTCDate(d.getUTCDate() + days);
  return d.toISOString().slice(0, 10);
}

/* ─────────────────────────── session statistics ──────────────────────────── */

export interface SessionStat {
  dials: number;
  connects: number;
  meetings: number;
  minutes: number;
}

/**
 * The only metric that matters is dials-per-hour sustained, with connect rate as
 * the quality check — high dials and a collapsing connect rate means the list is
 * bad, not that the hour was good.
 */
export function sessionRates(s: SessionStat) {
  const hours = s.minutes / 60;
  return {
    dialsPerHour: hours > 0 ? s.dials / hours : 0,
    connectRate: s.dials > 0 ? s.connects / s.dials : 0,
    meetingsPerHundred: s.dials > 0 ? (s.meetings / s.dials) * 100 : 0,
  };
}

export function pipelineKeyOrDefault(v: string | null): PipelineKey {
  return v === "internships" ? "internships" : "auctus";
}
