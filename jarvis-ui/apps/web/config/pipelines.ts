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
  notes: string;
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
