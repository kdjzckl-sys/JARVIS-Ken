/**
 * Pipeline model — single source of truth for Lambo's two interactive funnels,
 * shared by the server reader/writer (`lib/deals.ts`) and the client board
 * (`components/pipeline/*`). Client-safe: no `fs`, no server-only imports, so
 * both halves agree on stages, scoring, and the deal shape.
 *
 * This mirrors the `deals.json` contract documented in `.claude/agents/lambo.md`.
 * Lambo (the agent) and this UI are co-writers of `deals.json`; keeping the
 * schema here means a stage rename or a scoring-band change lands in one place.
 */

export type PipelineKey = "auctus" | "internships";

export type Band = "hot" | "warm" | "cold";

/**
 * Kenneth's manual work-order override, set on the card or by Lambo on his word.
 * Distinct from `band` (the machine's Fit+Intent estimate): `priority` is his
 * call and wins for sort. `null` = unset → fall back to band. Mirrors the
 * `priority` field documented in `.claude/agents/lambo.md`.
 */
export type Priority = "red" | "yellow" | "green" | null;

/** BANT (Auctus) or decision-maker/need/timeline/budget (D2D) — labeled booleans. */
export type QualChecklist = Record<string, boolean>;

export interface Qual {
  fit: number; // 0–50: right buyer?
  intent: number; // 0–50: are they moving?
  score: number; // 0–100 = fit + intent (clamped)
  band: Band; // hot ≥ 70, warm 40–69, cold < 40
  checklist: QualChecklist;
  disqualified: boolean;
  reason: string; // one-line kill reason when disqualified
}

/**
 * The per-channel contact handles BMW enriches and dyno routes outbound on
 * (email→cruise, social→apex, referral→paddock, phone+consent→spark). Optional
 * and additive — a missing handle just drops that channel at routing time. Phone
 * is captured for lambo's warm calls on reply, not as a cold channel.
 */
export interface DealChannels {
  email?: string;
  phone?: string;
  linkedin?: string;
  twitter?: string;
  instagram?: string;
  referral?: string; // intro path and/or named mutuals — paddock's fuel
  sms_consent?: boolean; // logged TCPA consent — gates spark (a follow-up, never cold)
  phone_verified?: boolean; // dyno confirmed a TRUE direct dial (not a main line) — the quality gate counts these
}

export interface Deal {
  id: string; // kebab of title — the dedupe key
  title: string; // company (Auctus) / person (D2D)
  subtitle: string; // contact (Auctus) / where (D2D)
  stage: string; // one of the pipeline's stage keys
  acv: number | null; // null when unset — never invented
  next_action: string;
  next_touch: string; // YYYY-MM-DD or "" — past = overdue
  source: string; // BMW CSV slug (Auctus) / area (D2D)
  priority: Priority; // Kenneth's R/Y/G override — beats band for sort; null = unset
  qual: Qual;
  /** Outbound contact handles (BMW-enriched, dyno-routed). Absent on older deals. */
  channels?: DealChannels;
  notes: string;
  /** HQ state, 2-letter (BMW `hq_state`). Drives the focus-market tier and the per-lead calling clock (lib/market.mjs). Absent on older deals. */
  hq_state?: string;
  created: string; // YYYY-MM-DD
  updated: string; // YYYY-MM-DD
  /**
   * Derived, display-only — NOT persisted to deals.json. Lambo owns these KPIs:
   * the server computes them from the append-only `log.csv` on read and attaches
   * them to the API response. `touchpoints` = count of logged activity rows for
   * the company; `last_contacted` = most recent of those dates ("" if none).
   * The board reads them; it never writes them.
   */
  touchpoints?: number;
  last_contacted?: string; // YYYY-MM-DD or ""
  /**
   * Derived, display-only — ownership segment (Auctus real estate). Computed on
   * read from the brand name (see lib/segment.ts), attached to the API response
   * like touchpoints, NEVER persisted to deals.json. `corporate` = company-owned
   * (hidden from the dial view by default); `franchisee` = independently owned
   * under a brand license (kept, `brand` names it); `independent` = unbranded.
   */
  segment?: "corporate" | "franchisee" | "independent";
  brand?: string; // franchise brand when segment === "franchisee"/"corporate", else ""
  /**
   * Derived, display-only — the intent layer (`bin/intent/`, sidecar at
   * areas/auctus/intent/scores.json), overlaid on the read path by
   * lib/intentScores.ts and NEVER persisted to deals.json. Present only when
   * signals scored the deal AND `qual.intent` was still the machine default;
   * a human-set intent always wins and leaves these undefined.
   */
  intent_source?: "signals";
  intent_surge?: number; // baseline-relative multiplier applied to the score
  intent_signals?: number; // how many signals stand behind it
  intent_top?: Array<{
    type: string;
    points: number;
    age_days: number;
    evidence: string;
    source: string;
  }>;
}

export interface DealsFile {
  pipeline: PipelineKey;
  updated: string;
  deals: Deal[];
}

export interface StageDef {
  key: string;
  label: string;
  terminal?: "won" | "lost"; // terminal columns render dimmed / closed
}

export interface ChecklistItem {
  key: string;
  label: string;
}

export interface PipelineConfig {
  key: PipelineKey;
  label: string;
  titleLabel: string; // "Company" / "Name"
  subtitleLabel: string; // "Contact" / "Where"
  sourceLabel: string; // "BMW list" / "Area"
  valueLabel: string; // "ACV" / "Value"
  stages: StageDef[];
  checklist: ChecklistItem[];
  /** Auctus appends a stage-change row to log.csv on move; D2D counts stay aggregate. */
  logsToCsv: boolean;
}

export const PIPELINES: Record<PipelineKey, PipelineConfig> = {
  auctus: {
    key: "auctus",
    label: "Auctus · B2B",
    titleLabel: "Company",
    subtitleLabel: "Contact",
    sourceLabel: "BMW list",
    valueLabel: "ACV",
    stages: [
      { key: "sourced", label: "Sourced" },
      { key: "contacted", label: "Contacted" },
      { key: "replied", label: "Replied" },
      { key: "meeting", label: "Meeting" },
      { key: "proposal", label: "Proposal" },
      { key: "won", label: "Won", terminal: "won" },
      { key: "lost", label: "Lost", terminal: "lost" },
    ],
    checklist: [
      { key: "budget", label: "Budget" },
      { key: "authority", label: "Authority" },
      { key: "need", label: "Need" },
      { key: "timeline", label: "Timeline" },
    ],
    logsToCsv: true,
  },
  internships: {
    key: "internships",
    label: "Field Sales · D2D",
    titleLabel: "Name",
    subtitleLabel: "Where",
    sourceLabel: "Area",
    valueLabel: "Value",
    stages: [
      { key: "appointment", label: "Appointment" },
      { key: "followup", label: "Follow-up" },
      { key: "won", label: "Closed", terminal: "won" },
      { key: "lost", label: "Dead", terminal: "lost" },
    ],
    checklist: [
      { key: "decision_maker", label: "Decision-maker" },
      { key: "need", label: "Need" },
      { key: "timeline", label: "Timeline" },
      { key: "budget", label: "Budget" },
    ],
    logsToCsv: false,
  },
};

export const PIPELINE_KEYS = Object.keys(PIPELINES) as PipelineKey[];

export function isPipelineKey(v: string): v is PipelineKey {
  return v === "auctus" || v === "internships";
}

/** Score = fit + intent, clamped to 0–100. */
export function scoreOf(fit: number, intent: number): number {
  return Math.max(0, Math.min(100, Math.round((fit || 0) + (intent || 0))));
}

export function bandFor(score: number): Band {
  if (score >= 70) return "hot";
  if (score >= 40) return "warm";
  return "cold";
}

export const BAND_COLOR: Record<Band, string> = {
  hot: "#fb7185", // rose — pops against the teal HUD
  warm: "#fbbf24", // amber
  cold: "rgba(229, 231, 235, 0.42)", // text-faint
};

/** Traffic-light colors for the manual priority override. */
export const PRIORITY_COLOR: Record<"red" | "yellow" | "green", string> = {
  green: "#34d399", // emerald — work now
  yellow: "#fbbf24", // amber — nurture
  red: "#f87171", // red — deprioritize (not a kill; disqualify is separate)
};

export const PRIORITY_LABEL: Record<"red" | "yellow" | "green", string> = {
  green: "Work now",
  yellow: "Nurture",
  red: "Deprioritize",
};

/**
 * Sort rank for the manual override: green first, then yellow, then unset
 * (which then falls back to band/score within its tier), then red last. Matches
 * Lambo's board-mode order in `.claude/agents/lambo.md`.
 */
export function priorityRank(p: Priority): number {
  switch (p) {
    case "green":
      return 0;
    case "yellow":
      return 1;
    case "red":
      return 3;
    default:
      return 2; // null — ordered by band/score within this middle tier
  }
}

/** Coerce any parsed value to a valid Priority (defends the JSON boundary). */
export function coercePriority(v: unknown): Priority {
  return v === "red" || v === "yellow" || v === "green" ? v : null;
}

// ── Auto-prioritization engine ──────────────────────────────────────────────
// Lambo's deterministic, live work-rank. There is no background daemon: this is
// recomputed on every board view, so the list re-ranks itself the moment Kenneth
// opens /pipeline or edits a note. It orders the deals he hasn't manually flagged
// — his R/Y/G priority still wins the sort outright (see `priorityRank`); the
// work-rank only orders WITHIN a priority tier. Pure + `today`-parameterized so
// it's testable and SSR-stable (no `Date.now()` at call sites that matter).

/**
 * Stage urgency — how time-sensitive / close-to-revenue the stage is. Mid-to-late
 * funnel deals that are actually moving carry the most opportunity cost if left
 * cold; raw sourced leads carry little; terminal stages carry none. Covers both
 * pipelines' stage keys in one map.
 */
const STAGE_URGENCY: Record<string, number> = {
  // Auctus (B2B)
  proposal: 40,
  meeting: 34,
  replied: 28,
  contacted: 16,
  sourced: 8,
  // D2D (field sales) named mid-funnel
  followup: 34,
  appointment: 28,
  // terminal — out of the work order
  won: 0,
  lost: 0,
};

/** Buying / momentum phrases in a deal's notes — pull it UP the list. */
const POSITIVE_SIGNALS: Array<[RegExp, number]> = [
  [/ready to (sign|buy|start|move|go)/i, 25],
  [/wants? to sign|sign(ing)? (this|next) week/i, 22],
  [/send (the |a )?(proposal|sow|contract)|wants? (a )?proposal|proposal requested/i, 20],
  [/wants? (a )?(demo|call|meeting)|book(ed|ing)? (a )?(demo|call|meeting)/i, 15],
  [/call ?back|callback|asked (me )?to call|requested a call/i, 14],
  [/urgent|asap|deadline|time[- ]sensitive|by (eod|end of)/i, 14],
  [/asked about (pric|cost|budget|timeline)|pricing/i, 13],
  [/budget (approved|confirmed|in place)|has budget|funded/i, 12],
  [/decision[- ]?maker|spoke (to|with) (the )?(owner|ceo|founder|principal)/i, 12],
  [/very interested|super interested|excited|keen\b|eager/i, 12],
  [/warm intro|referr?al|referred by/i, 8],
  [/interested\b/i, 8],
  [/follow ?up|following up|circle back/i, 6],
];

/** Stall / kill phrases — push a deal DOWN the list (short of a clean disqualify). */
const NEGATIVE_SIGNALS: Array<[RegExp, number]> = [
  [/do not (contact|call)|unsubscribe|remove me/i, 25],
  [/not interested|no interest/i, 20],
  [/no budget|can'?t afford|too expensive|out of budget/i, 18],
  [/wrong (number|person|contact)/i, 16],
  [/ghost(ed|ing)?|no response|unresponsive|never (replied|responded)/i, 14],
  [/already (have|using|with)|happy with (their|our|the)/i, 12],
  [/next (quarter|year)|maybe later|reach out (later|in)|revisit/i, 12],
  [/\b(dead|cold|stale)\b/i, 10],
];

/** Net note-signal contribution, clamped so one keyword-stuffed note can't dominate. */
function signalScore(text: string): number {
  if (!text) return 0;
  let s = 0;
  for (const [re, w] of POSITIVE_SIGNALS) if (re.test(text)) s += w;
  for (const [re, w] of NEGATIVE_SIGNALS) if (re.test(text)) s -= w;
  return Math.max(-30, Math.min(35, s));
}

/** Whole days a − b for two YYYY-MM-DD strings. 0 if either is blank/invalid. */
function dayDelta(a: string, b: string): number {
  if (!a || !b) return 0;
  const ta = Date.parse(`${a}T00:00:00`);
  const tb = Date.parse(`${b}T00:00:00`);
  if (Number.isNaN(ta) || Number.isNaN(tb)) return 0;
  return Math.round((ta - tb) / 86_400_000);
}

/**
 * Work-rank (0–100): stage urgency + note-signal scan + overdue/staleness +
 * intent momentum. Higher sorts to the top. `today` is YYYY-MM-DD. Disqualified
 * and terminal (won/lost) deals return 0 — they're out of the work order.
 */
export function autoPriorityScore(deal: Deal, today: string): number {
  if (deal.qual.disqualified) return 0;
  let score = STAGE_URGENCY[deal.stage] ?? 10;
  if (score === 0) return 0; // terminal stage

  // Notes + next action — what Kenneth actually typed about the lead.
  score += signalScore(`${deal.notes || ""}  ${deal.next_action || ""}`);

  // Overdue / due-now: a past next_touch is the strongest "do this now" signal.
  if (deal.next_touch) {
    const overdue = dayDelta(today, deal.next_touch); // >0 = days past due
    if (overdue > 0) score += Math.min(18, 8 + overdue);
    else if (overdue === 0) score += 10;
    // a future next_touch is scheduled, not pressing — no boost
  }

  // Staleness: an active deal with no contact in 2+ weeks is opportunity cost.
  if (deal.last_contacted) {
    const since = dayDelta(today, deal.last_contacted);
    if (since >= 14) score += Math.min(12, 6 + (since - 14) / 2);
  }

  // Intent momentum (0–50 → 0–10).
  score += Math.round((deal.qual.intent || 0) * 0.2);

  return Math.max(0, Math.min(100, Math.round(score)));
}

/** Display tier for the work-rank chip (separate thresholds from the Fit×Intent band). */
export function workRankTier(rank: number): "high" | "mid" | "low" {
  if (rank >= 55) return "high";
  if (rank >= 30) return "mid";
  return "low";
}

export const WORK_RANK_COLOR: Record<"high" | "mid" | "low", string> = {
  high: "#34d399", // emerald — work now
  mid: "#fbbf24", // amber — soon
  low: "rgba(229, 231, 235, 0.42)", // faint — back burner
};

/** YYYY-MM-DD for "today" in local time. Shared by the board sort and the card. */
export function todayStr(): string {
  const d = new Date();
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(
    d.getDate(),
  ).padStart(2, "0")}`;
}

/** Kebab an id from a title. Stable dedupe key shared with Lambo. */
export function dealIdFromTitle(title: string): string {
  return title
    .toLowerCase()
    .trim()
    .replace(/['".,]/g, "")
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-+|-+$/g, "")
    .slice(0, 60);
}

/** A blank, schema-valid deal for the "new deal" editor. */
export function emptyDeal(pipeline: PipelineKey, today: string): Deal {
  const cfg = PIPELINES[pipeline];
  const checklist: QualChecklist = {};
  for (const c of cfg.checklist) checklist[c.key] = false;
  return {
    id: "",
    title: "",
    subtitle: "",
    stage: cfg.stages[0].key,
    acv: null,
    next_action: "",
    next_touch: "",
    source: "",
    priority: null,
    qual: { fit: 0, intent: 0, score: 0, band: "cold", checklist, disqualified: false, reason: "" },
    notes: "",
    created: today,
    updated: today,
  };
}
