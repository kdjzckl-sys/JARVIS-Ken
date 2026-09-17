/**
 * Type surface for `afferent.mjs` — the typed-row builders for what came back.
 *
 * See `afferent.mjs` for why provenance is a field on every row and not an
 * afterthought, and `os/AFFERENT.md` for the distinction the whole layer rests
 * on. The strings below are the vocabulary declared in `os/afferent.py`; they
 * are contract, not labels.
 */

/** `call-disposition` — a human picked up, or did not. EXTERNAL. */
export const SOURCE_CALL_DISPOSITION: "call-disposition";
/** `stage-advance-human` — Kenneth moved the deal after a real event. EXTERNAL. */
export const SOURCE_STAGE_HUMAN: "stage-advance-human";
/** `stage-advance (pending)` — something in this repo moved it. PROXY. */
export const SOURCE_STAGE_PENDING: "stage-advance (pending)";

/** Actors whose stage moves count as external evidence. Fail-closed. */
export const HUMAN_ACTORS: ReadonlySet<string>;
/** Terminal (and north-star) stages mapped to their class value. */
export const RESOLVED_STAGES: Record<string, 0 | 1>;
/** The nine disposition keys, identical to `DISPOSITIONS` in lib/dialer.ts. */
export const CALL_DISPOSITIONS: ReadonlySet<string>;
/** Dispositions scored as the positive class. Pinned against os/afferent.py. */
export const WINNING_DISPOSITIONS: ReadonlySet<string>;

/** Strip emails / phones / URLs and flatten newlines. Narrow by design. */
export function scrubContacts(text: string | null | undefined): string;

/** One row of `areas/sales-trainer/ground-truth/calls.jsonl`. */
export interface CallRow {
  date: string;
  company: string;
  disposition: string;
  gk_outcome: string;
  objections: string[];
  segment: string;
  hour: number | null;
  cohort: string;
  method: "logged";
  confidence: "high";
  evidence: string;
  outcome_source: "call-disposition";
}

export function buildCallRow(input: {
  date: string;
  company: string;
  disposition: string;
  gkOutcome?: string | null;
  hour?: number | null;
  cohort?: string;
  evidence?: string;
}): CallRow;

/** One row of `areas/auctus/lambo/transitions.jsonl`. */
export interface TransitionRow {
  ts: string;
  date: string;
  pipeline: string;
  deal_id: string;
  company: string;
  from_stage: string;
  to_stage: string;
  actor: string;
  surface: string;
  trigger: string;
  outcome: string;
  outcome_source: "stage-advance-human" | "stage-advance (pending)";
  outcome_value?: 0 | 1;
}

/** EXTERNAL only for a human actor; everything else degrades to PROXY. */
export function transitionSource(actor: string | null | undefined): string;

/** `1` / `0` for a resolving stage, `undefined` when the move resolved nothing. */
export function transitionValue(toStage: string | null | undefined): 0 | 1 | undefined;

export function buildTransitionRow(input: {
  ts: string;
  date: string;
  pipeline: string;
  dealId: string;
  company: string;
  fromStage: string;
  toStage: string;
  actor: string;
  surface: string;
  trigger: string;
}): TransitionRow;

/** Serialize one row to a newline-terminated JSONL line. Never emits a BOM. */
export function jsonlLine(row: CallRow | TransitionRow | Record<string, unknown>): string;

/**
 * Append one encoded line to a JSONL store at an absolute path. Never throws —
 * a missing observation row must never cost the call that produced it.
 */
export function appendJsonlLine(
  abs: string,
  line: string,
): Promise<{ ok: boolean; error?: string }>;
