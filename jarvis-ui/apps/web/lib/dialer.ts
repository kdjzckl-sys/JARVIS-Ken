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
  type Priority,
} from "@/config/pipelines";
import { sortLeads } from "./leadOrder.mjs";
import { openRank } from "./openToday.mjs";
import { focusRank, leadZones, stateOf } from "./market.mjs";
import type { DmReach } from "./dmReach.mjs";
import { diagnosticRank, type DiagnosticFit } from "@/lib/diagnosticFit";

/* ────────────────────────────── calling window ────────────────────────────── */

/**
 * Hard block outside 08:00–21:00, soft warning outside 09:00–18:00, both in the
 * called party's time.
 *
 * 2026-11-16: the footprint now includes California, so THIS function is only
 * the ET (NJ/NY) clock, kept for the page-level banner. The window that gates
 * an actual dial is per lead: CallTarget.zones + lib/market.mjs windowFor,
 * computed on the screen at render time.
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
/**
 * An extension is not noise, and stripping every non-digit treated it as noise.
 *
 * "845-564-2800 ext. 116" collapsed to 13 digits, matched neither the 10- nor
 * the 11-digit case, and returned "" — so buildQueue's `if (!phone) continue`
 * dropped the lead entirely. Six leads sat in that state, and they were the
 * BEST numbers in the book: a number carrying an extension is a direct line to
 * a named person, not a switchboard. They read as covered in deals.json and
 * were invisible in the queue, which is the worst of both — no one goes looking
 * for a lead that looks done.
 *
 * Split first, normalize the base, and keep the extension as its own field.
 */
const EXT_RE = /(?:\s*(?:,|;|#|ext\.?|extension|x)\s*)(\d{1,6})\s*$/i;

export function splitExtension(raw: string): { base: string; ext: string } {
  const s = (raw || "").trim();
  const m = s.match(EXT_RE);
  if (!m) return { base: s, ext: "" };
  return { base: s.slice(0, m.index).trim(), ext: m[1] };
}

export function normalizePhone(raw: string): string {
  const { base } = splitExtension(raw);
  const d = base.replace(/\D/g, "");
  if (d.length === 11 && d.startsWith("1")) return d.slice(1);
  if (d.length === 10) return d;
  return "";
}

/** The extension on a number, or "" — surfaced so the caller actually dials it. */
export function phoneExtension(raw: string): string {
  const { base, ext } = splitExtension(raw);
  // Only an extension hanging off a number we can actually dial counts.
  return normalizePhone(base) ? ext : "";
}

export function formatPhone(raw: string): string {
  const n = normalizePhone(raw);
  if (!n) return (raw || "").trim();
  return `(${n.slice(0, 3)}) ${n.slice(3, 6)}-${n.slice(6)}`;
}

/**
 * Toll-free prefixes. A toll-free line is a real number that connects, so it is
 * not "invalid" — but it lands in an IVR or a national call centre, never on the
 * named decision-maker this pipeline exists to reach. Surfaced on the row so the
 * caller knows what he is walking into BEFORE he spends the dial, rather than
 * discovering it in a phone tree.
 */
export const TOLL_FREE_NPA = new Set(["800", "833", "844", "855", "866", "877", "888"]);

export function isTollFree(phone: string): boolean {
  const n = normalizePhone(phone);
  return n.length === 10 && TOLL_FREE_NPA.has(n.slice(0, 3));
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
  /**
   * The extension, digits only, or "". Its own field rather than part of
   * `phone` because `phone` is the dial string and the switchboard-dedupe key,
   * and an extension is neither — two people behind one main line are two
   * calls, not one.
   */
  phoneExt: string;
  phoneDisplay: string;
  phoneConfidence: PhoneConfidence;
  /** Where the number came from — surfaced so a harvested number is never
   *  mistaken for one bmw verified by hand. */
  phoneSource: "pipeline" | "enrichment";
  rank: number;
  band: string;
  score: number;
  /**
   * Kenneth's manual R/Y/G override. Carried onto the row because it now DRIVES
   * the call order (see the sort below) — a flag that decides the order and is
   * invisible on the screen showing that order is the kind of thing you stop
   * trusting. Both dial surfaces render it via lib/dialFacts.
   */
  priority: Priority;
  /** Due date, on the row because it is the last ordering tiebreak. */
  nextTouch: string;
  notes: string;
  nextAction: string;
  lastContacted: string;
  attemptsLogged: number;
  /** Toll-free: it connects, but to an IVR rather than the named DM. */
  tollFree: boolean;
  /**
   * Other firms in the book sitting on this SAME number — a shared switchboard.
   * 42 numbers were carrying 100 leads, so the work order counted one
   * receptionist as up to seven separate calls. They collapse to one row and the
   * rest ride along here, because when that receptionist picks up, any of these
   * names is a valid thing to ask for.
   */
  sharesNumberWith: string[];
  /**
   * Cycle Diagnostic volume fit, joined from the gate's sidecar. `undefined`
   * means the gate has not scored this firm (it is not in the RE segment, or
   * the gate has not run) -- which is different from UNKNOWN, where it ran and
   * found no size signal. Absent on screen rather than guessed at.
   */
  diagnostic?: DiagnosticFit;
  /**
   * Open-today status + badge from lib/openTodayServer.ts, already re-derived
   * against the ET clock. `s` is open-now | opens-later | likely-open |
   * closed-today | closed-for-today; `b` is the card text ("Open now · closes
   * 5pm", "Likely open (unverified)"). Absent = unknown hours, no badge.
   */
  openToday?: { s: string; b: string | null };
  /**
   * A callback Kenneth's note asked for, due today or overdue (lib/noteActionsServer.ts), with its
   * status against the ET clock: "call at 4pm" is due-now at 4, not at 9. Absent = none on file.
   */
  callback?: {
    date: string;
    time: string | null;
    window: { from: string; to: string; label: string } | null;
    status: string | null;
    label: string;
    from?: string;
  };
  /**
   * How likely this dial reaches the decision-maker rather than a gatekeeper (lib/dmReach.mjs):
   * line type, segment and this lead's own tape, with sample sizes. Attached by /api/dial/queue.
   */
  dmReach?: DmReach;
  /** HQ state ("" unknown), lib/market.mjs stateOf. */
  state: string;
  /**
   * Every clock that governs this call: the HQ zone, plus a Pacific zone when
   * the number carries a CA area code. The screens compute the live window
   * from these at render time (lib/market.mjs windowFor), so a console left
   * open all afternoon never shows a window computed hours ago.
   */
  zones: string[];
  /** In the focus market (FOCUS_STATES), so it sorts to the top. */
  focus: boolean;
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
  /**
   * Collapse leads that share a phone number into one row (default true).
   * A shared switchboard is one call, not seven.
   */
  dedupeByPhone?: boolean;
  /**
   * Order the list stage-block by stage-block, matching the board's columns
   * (default true). `false` returns the single interleaved ranking — only
   * useful for a caller that genuinely wants one cross-stage sequence.
   */
  groupByStage?: boolean;
  /**
   * Restrict to one Cycle Diagnostic tier, or `"actionable"` for PASS+LIKELY.
   *
   * UNKNOWN is deliberately reachable as its own view: it is 433 of 488 firms
   * and it is a CALL QUEUE, not a reject pile -- one discovery question settles
   * each record, and that answer is the only thing that drains the tier. A
   * filter that offered only "actionable" would quietly write off 89% of the
   * book as if the gate had judged it, when the gate explicitly did not.
   */
  diagnosticTier?: "actionable" | "PASS" | "LIKELY" | "UNKNOWN" | "FAIL";
  /**
   * Order by diagnostic tier first. Applied as a STABLE re-sort on top of the
   * normal order, so within a tier the existing ranking -- Kenneth's manual
   * R/Y/G included -- is untouched. Off by default: the standing work order is
   * not the diagnostic's to reorder.
   */
  diagnosticOrder?: boolean;
  limit?: number;
}

/**
 * Build the call order. Deterministic — same deals in, same order out, no model.
 *
 * Exclusions are hard, in this order, and each one is a real failure mode:
 *   - no dialable number      -> nothing to call
 *   - number marked BAD       -> `channels.phone_verified === false`. logCall
 *                                sets this on the "Bad number" disposition and
 *                                its comment promised "the queue stops burning
 *                                slots on it" — but nothing here ever read the
 *                                flag, so a disconnected number came back in the
 *                                queue the next day, every day. That is the
 *                                "these phones don't work" complaint: marking a
 *                                number bad was a no-op against the call order.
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
  /**
   * Cycle Diagnostic sidecar: deal id -> volume tier. Same join reason as
   * `enrichedPhones` -- the gate never writes deals.json, so without this the
   * tier is computed into a file nothing reads. Empty map = no badges, and the
   * console works exactly as it did before.
   */
  diagnostic: Map<string, DiagnosticFit> = new Map(),
  /**
   * Open-today sidecar (lib/openTodayServer.ts): lead id -> live status + badge.
   * Empty map (no file, stale day) = every lead "unknown" = the old order.
   */
  openToday: Map<string, { s: string; b: string | null }> = new Map(),
): CallTarget[] {
  const stages = PIPELINES.auctus.stages;
  const stageIndex = new Map(stages.map((s, i) => [s.key, i]));
  const repliedIdx = stageIndex.get("replied") ?? 2;

  const out: CallTarget[] = [];
  /**
   * The source deals that survived the exclusions, in the same order as `out`.
   * The shared comparator sorts THESE — see the sort below for why the deals
   * and not the rows.
   */
  const kept: Deal[] = [];
  for (const deal of deals) {
    const enriched = enrichedPhones.get(deal.id);
    // deals.json wins when it has one — it is the human-curated store. The
    // sidecar only fills a genuine hole.
    const ownRaw = (deal.channels || {}).phone || "";
    const ownPhone = normalizePhone(ownRaw);
    const phone = ownPhone || normalizePhone(enriched?.value || "");
    if (!phone) continue;
    const usedEnriched = !ownPhone;
    const ext = phoneExtension(usedEnriched ? enriched?.value || "" : ownRaw);
    // A number confirmed dead on a live call. Not a deletion — the value stays
    // so bosch can re-enrich it — but it must never cost another dial slot.
    if ((deal.channels || {}).phone_verified === false) continue;
    if (deal.qual?.disqualified) continue;
    if (DO_NOT_CONTACT.test(`${deal.notes || ""} ${deal.next_action || ""}`)) continue;
    if (String(deal.source || "").startsWith("enterprise:")) continue;
    if (!opts.includeCorporate && deal.segment === "corporate") continue;

    const idx = stageIndex.get(deal.stage);
    if (idx === undefined) continue;
    // replied+ is lambo's, not a cold dial. Relaxed ONLY for an explicit
    // browse (`stageScope: "all"`), never for the default work order.
    if (opts.stageScope !== "all" && idx >= repliedIdx) continue;
    // NOTE: `opts.stage` is deliberately NOT applied here. It is a VIEW filter
    // and runs after the switchboard collapse — see the note on the filter
    // below. Filtering here made the dedupe a property of the view instead of
    // a property of the book.

    const attempts = attemptsById.get(deal.id) ?? 0;
    if (opts.freshOnly && attempts > 0) continue;
    if (opts.callbacksOnly && attempts === 0) continue;

    kept.push(deal);
    out.push({
      id: deal.id,
      title: deal.title,
      subtitle: deal.subtitle || "",
      stage: deal.stage,
      phone,
      phoneExt: ext,
      phoneDisplay: ext ? `${formatPhone(phone)} x${ext}` : formatPhone(phone),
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
      priority: deal.priority ?? null,
      nextTouch: deal.next_touch || "",
      notes: deal.notes || "",
      nextAction: deal.next_action || "",
      lastContacted: deal.last_contacted || "",
      attemptsLogged: attempts,
      tollFree: isTollFree(phone),
      sharesNumberWith: [],
      diagnostic: diagnostic.get(deal.id),
      openToday: openToday.get(deal.id),
      state: stateOf(deal),
      zones: leadZones(deal, phone),
      focus: focusRank(deal) === 0,
    });
  }

  /**
   * ORDER. Shared with the pipeline board — see lib/leadOrder.mjs.
   *
   * This used to be a local three-tier sort (attempts, work-rank, name) that
   * never read `deal.priority`, so Kenneth's manual R/Y/G — the one ranking
   * input the machine did not produce, and the thing the auto-priority engine
   * explicitly promises "wins the sort outright" — did nothing on the surface
   * that decides which number gets called next. The board honoured it; the
   * dialer silently did not, so the list he curated was not the list he worked.
   *
   * The DEALS are sorted, not the built rows, so both surfaces hand the
   * comparator the identical shape (`qual`, `priority`, `stage`, `next_touch`).
   * Sorting the rows instead would mean a second field-name mapping, which is
   * exactly the seam the drift grew in last time.
   *
   * `hasPhone` is constant-true here: a lead without a dialable number never
   * reaches this point. It stays in the context because the board needs it, and
   * one comparator with a no-op tier beats two comparators that drift. `rankOf`
   * reads the score already computed on the row rather than recomputing
   * `autoPriorityScore` inside the comparator, which would run it O(n log n)
   * times for an identical answer.
   */
  /**
   * Cycle Diagnostic tier filter, applied BEFORE the sort so every count the
   * console shows against a tier is exactly the rows that tier renders.
   *
   * A firm the gate never scored has no tier. It is dropped from a tier view
   * rather than swept into UNKNOWN, because "the gate found no size signal" and
   * "the gate never looked at this firm" are different facts and only one of
   * them is a call worth making off this list.
   */
  if (opts.diagnosticTier) {
    const want = opts.diagnosticTier;
    const keep = (t: CallTarget) =>
      want === "actionable"
        ? t.diagnostic?.tier === "PASS" || t.diagnostic?.tier === "LIKELY"
        : t.diagnostic?.tier === want;
    const survivors = new Set(out.filter(keep).map((t) => t.id));
    for (let i = out.length - 1; i >= 0; i -= 1) {
      if (!survivors.has(out[i].id)) out.splice(i, 1);
    }
    for (let i = kept.length - 1; i >= 0; i -= 1) {
      if (!survivors.has(kept[i].id)) kept.splice(i, 1);
    }
  }

  const rowById = new Map(out.map((t) => [t.id, t]));
  const ordered = sortLeads(kept, {
    hasPhone: () => true,
    attemptsOf: (d) => attemptsById.get(d.id) ?? 0,
    rankOf: (d) => rowById.get(d.id)?.rank ?? 0,
    // Open today goes to the top (Kenneth 11-14). Same tier, same comparator,
    // as the board: see lib/leadOrder.mjs tier 1b.
    openRankOf: (d) => openRank(openToday.get(d.id)),
  })
    .map((d) => rowById.get(d.id))
    .filter((t): t is CallTarget => Boolean(t));
  out.length = 0;
  out.push(...ordered);

  /**
   * Diagnostic ordering, as a STABLE re-sort on top of the order above rather
   * than a change to the comparator. Within a tier the existing ranking is
   * byte-for-byte what it was, Kenneth's manual R/Y/G included -- the standing
   * work order is not this feature's to rewrite, and a sort that quietly
   * outranked a hand-set Red flag is exactly the drift the comparator comment
   * above was written about.
   */
  if (opts.diagnosticOrder) {
    const decorated = out.map((t, i) => ({ t, i }));
    decorated.sort(
      (a, b) =>
        diagnosticRank(b.t.diagnostic) - diagnosticRank(a.t.diagnostic) || a.i - b.i,
    );
    const resorted = decorated.map((d) => d.t);
    out.length = 0;
    out.push(...resorted);
  }

  /**
   * COLLAPSE SHARED SWITCHBOARDS.
   *
   * Done after the sort so the row that survives is the highest-priority lead on
   * that line, and before the limit so a page of 60 is 60 distinct CALLS rather
   * than 60 rows that might be 45 numbers. The others are not dropped — they
   * ride on `sharesNumberWith`, because the receptionist who answers can be
   * asked for any of them, and hiding that turns one dial into a dead end.
   *
   * `dedupeByPhone: false` opts out for callers that need the raw per-lead rows.
   */
  const collapsed: CallTarget[] = [];
  if (opts.dedupeByPhone === false) {
    collapsed.push(...out);
  } else {
    // Keyed on number + EXTENSION. Two named people behind one main line are
    // two conversations, and collapsing them would hide the direct dial behind
    // whichever lead happened to sort first — throwing away the most valuable
    // thing on the record. A bare main line still collapses, as it should.
    const byPhone = new Map<string, CallTarget>();
    for (const t of out) {
      const key = t.phoneExt ? `${t.phone}x${t.phoneExt}` : t.phone;
      const head = byPhone.get(key);
      if (head) head.sharesNumberWith.push(t.title);
      else {
        byPhone.set(key, t);
        collapsed.push(t);
      }
    }
  }

  /**
   * STAGE, AS A VIEW FILTER — applied only now, after the collapse.
   *
   * It used to run inside the build loop, which quietly made the dedupe mean
   * something different depending on what you were looking at. A number shared
   * between a Sourced lead and a Contacted lead collapsed to ONE row in the
   * combined work order, but the Sourced-only view had no Contacted lead to
   * lose to, so it kept its own copy. Result: the chip read 452 and opened 457
   * rows, and 6 leads existed in a stage view that were nowhere in the work
   * order the chip claimed to be a subset of.
   *
   * Whether a line is one call is a fact about the book, not about the screen.
   * So the collapse happens once, over the whole scoped set, and the stage
   * filter selects from the survivors. The absorbed names are never hidden —
   * they ride on the surviving row's `sharesNumberWith`.
   */
  const viewed = opts.stage ? collapsed.filter((t) => t.stage === opts.stage) : collapsed;

  /**
   * GROUP BY STAGE — the flat list becomes the BOARD, read column by column.
   *
   * /pipeline is a kanban: Sourced is one column, Contacted is another, and the
   * board never claims that Sourced #1 outranks Contacted #1 — they are not in
   * one sequence. The dial list IS one sequence, so interleaving the two stages
   * produced an order that matched neither column, even with an identical
   * comparator underneath. Reading the phone did not look like reading the
   * board, because it wasn't.
   *
   * Grouping by stage index (ascending = the board's own left-to-right column
   * order) makes the list a concatenation of the columns. Within a group the
   * shared comparator still decides, so each block is byte-identical to its
   * column. Both surfaces render a stage heading at each boundary, so it never
   * reads as one continuous ranking.
   *
   * The sort is stable, so this preserves the comparator's order within each
   * stage rather than re-deciding it.
   */
  /*
   * OPEN TODAY OUTRANKS THE STAGE GROUPING (Kenneth 11-14: "where the business
   * is open today put them at the top of the list"). The board has one column per
   * stage, so "top" there means the top of each column, and the comparator already
   * does that. The dial list is ONE sequence, and grouping by stage alone left an
   * open-now Contacted lead below a thousand Sourced rows. So VERIFIED open-today
   * leads (open now / opens later, from posted hours) come first across stages,
   * still grouped by stage inside that block, and the rest of the book follows in
   * the old stage grouping. "Likely open" is a weekend guess and does NOT jump the
   * stage grouping; it leads within its stage, as on the board. With no open-today
   * file every lead is in the second block, which is byte-for-byte the old order.
   */
  const openFirst = (t: CallTarget) => (openRank(t.openToday) <= 1 ? 0 : 1);
  const grouped =
    opts.groupByStage === false
      ? viewed
      : [...viewed].sort(
          (a, b) =>
            openFirst(a) - openFirst(b) ||
            (stageIndex.get(a.stage) ?? 99) - (stageIndex.get(b.stage) ?? 99),
        );

  return opts.limit ? grouped.slice(0, opts.limit) : grouped;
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

/* ───────────────────────── the gatekeeper second axis ──────────────────────── */

/**
 * What the gatekeeper actually DID, asked only after a `gatekeeper` disposition.
 *
 * One disposition key collapses the two opposite outcomes of the same event:
 * being handed to the decision-maker is the best result on the board, and being
 * told to send an email is a polite dead end. Same keystroke, opposite lessons.
 *
 * This matters more than any other field the dialer captures. On the recovered
 * tape, 55% of every live conversation ended at a gatekeeper — it is the single
 * largest wall in the pipeline — and 41% of those notes recorded only that a
 * gatekeeper was reached, never what happened next. That is the difference
 * between knowing where calls die and being able to train against it.
 *
 * It rides in the note as `gk=<key>` rather than widening the 8-column CSV
 * schema every reader depends on — the same choice already made for `t=HH:MM`.
 * Skipping it is always allowed and records `unknown`: a prompt that blocks the
 * next dial would cost more calls than the data is worth.
 */
export interface GkOutcome {
  key: string;
  hotkey: string;
  label: string;
  /** Did this reach the decision-maker? Display only. */
  won?: boolean;
}

export const GK_OUTCOMES: GkOutcome[] = [
  { key: "passed",            hotkey: "1", label: "Put me through",   won: true },
  { key: "callback-promised", hotkey: "2", label: "Call back / he's in later" },
  { key: "message-taken",     hotkey: "3", label: "Took a message" },
  { key: "deflect-email",     hotkey: "4", label: "Send an email" },
  { key: "blocked",           hotkey: "5", label: "Shut it down" },
];

export const GK_OUTCOME_KEYS = new Set(GK_OUTCOMES.map((g) => g.key).concat("unknown"));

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
