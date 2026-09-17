// @ts-check
/**
 * Afferent row builders — capture what came back, at the moment it comes back.
 *
 * WHY THIS FILE EXISTS
 * --------------------
 * `os/AFFERENT.md` splits the fleet's data in two. EFFERENT is what the system
 * produced (dispatches, drafts, scored leads) and this repo is drowning in it.
 * AFFERENT is what came back — did the human pick up, did the deal move, did the
 * gate hold — and it is the only data that can teach anything, because it is the
 * only data whose causal origin is outside the system being trained.
 *
 * Auctus clears that bar on the strength of exactly one store:
 * `areas/sales-trainer/ground-truth/calls.jsonl`, 99 real call dispositions with
 * a genuine negative class. 98 of those 99 rows were recovered ARCHAEOLOGICALLY,
 * by regex, out of prose Kenneth typed into a deal note months earlier. The
 * signal was being generated at dial time and thrown away at the point of
 * production; a script went back later and dug some of it out.
 *
 * This module is the other end of that. The disposition is written as a typed
 * row the instant the key is pressed, and the stage transition is written as a
 * typed row the instant the deal moves. Mining stays available for history; it
 * stops being the only way the data exists.
 *
 * PROVENANCE IS THE WHOLE POINT, NOT A FIELD ON THE SIDE
 * -----------------------------------------------------
 * The cautionary tale is `areas/learning/bmw/performance.jsonl`: 99.9% of its
 * rows carry a label, and every one of those labels is `dyno-heuristic-gate` —
 * a sibling agent in this repo deciding whether it liked the lead. bmw is graded
 * on whether dyno approved of it, never on whether the lead booked a call. One
 * model checking another, filed as ground truth.
 *
 * So every row built here names where its causality came from, using the exact
 * vocabulary declared in the provenance table at the top of `os/afferent.py`:
 *
 *   call-disposition      a human picked up, or did not          EXTERNAL
 *   stage-advance-human   Kenneth moved the deal after a real event  EXTERNAL
 *   stage-advance (pending)  something in this repo moved it      PROXY
 *
 * A transition written by a script, a reconciler or an agent is a PROXY and is
 * labelled as one. Adding a source to the EXTERNAL set is a claim about
 * causality — this module never invents one.
 *
 * THE NEGATIVE CLASS IS LOAD-BEARING
 * ----------------------------------
 * "A winner leaves an artifact to point at. A dud leaves silence. Silence has to
 * be collected on purpose or the dataset teaches that everything works."
 * Voicemail, gatekeeper, bad-number and not-interested are already one keypress
 * each in `DISPOSITIONS` (lib/dialer.ts) and each one writes a full row here —
 * there is no "successful call" fast path and no quiet drop for a dud. On the
 * recovered tape 98 of 99 rows are the negative class; that ratio is the dataset
 * working, not a bug.
 *
 * Row builders are pure — no `process`, no clock of its own beyond what a caller
 * hands it — so every provenance rule below is testable without a filesystem.
 * `appendJsonlLine` is the one exception and lives here anyway, because the
 * newline guard and the BOM-free bytes are the part most worth a real test and
 * `lib/afferentStore.ts` (which resolves the vault and is TypeScript) is not
 * reachable from this repo's `node --test lib/*.test.mjs` runner.
 */
import { promises as fs } from "node:fs";
import path from "node:path";

/* ────────────────────────── provenance vocabulary ────────────────────────── */

/**
 * Mirrors the EXTERNAL / PROXY sets in `os/afferent.py`. Deliberately retyped
 * rather than imported: TS cannot read the Python table, and a silent drift
 * between the two is exactly the dead-seam failure this repo keeps paying for
 * (`lead_signals` at 0 rows, the cross-layer join that never fired). The test
 * file pins these strings so a rename on either side fails loudly.
 */
export const SOURCE_CALL_DISPOSITION = "call-disposition";
export const SOURCE_STAGE_HUMAN = "stage-advance-human";
export const SOURCE_STAGE_PENDING = "stage-advance (pending)";

/**
 * Actors whose stage moves are EXTERNAL evidence: a human looked at reality and
 * moved the card. `kenneth` is the only one, and that is the point — every other
 * writer of `deals.json` is a script or an agent in this repo, and a script
 * moving a card tells you nothing about the world.
 *
 * Anything not on this list degrades to `stage-advance (pending)`. Fail-closed:
 * an unknown actor is a proxy, never promoted to truth by omission.
 */
export const HUMAN_ACTORS = new Set(["kenneth"]);

/** Terminal stages, and which way they resolved. Mirrors PIPELINES[*].stages. */
export const RESOLVED_STAGES = { won: 1, lost: 0, meeting: 1 };

/* ──────────────────────────────── scrubbing ──────────────────────────────── */

const RE_EMAIL = /[\w.+-]+@[\w-]+\.[\w.-]+/g;
const RE_PHONE = /(?:\+?1[\s.-]?)?\(?\d{3}\)?[\s.-]?\d{3}[\s.-]?\d{4}\b/g;
const RE_URL = /\bhttps?:\/\/\S+|\bwww\.\S+/gi;

/**
 * Strip direct contact identifiers out of free text before it is stored.
 *
 * Deliberately NARROW — three regexes, no name heuristics. The full identity
 * scrub (`scrub` / `scrub_strict` in `bin/trainer/_lib.py`) is verb-anchored and
 * whitelist-driven, and reimplementing that here would guarantee two subtly
 * different scrubbers. `bin/trainer/mine.py` re-applies the strict one on
 * refresh, and it is the only gate that matters, because it is the one standing
 * in front of egress — nothing in this store is ever sent anywhere.
 *
 * What this DOES buy is that a phone number or an email typed into the note
 * field mid-call never lands in the store even if the Python side never runs.
 */
export function scrubContacts(text) {
  if (!text) return "";
  return String(text)
    .replace(RE_EMAIL, "[email]")
    .replace(RE_PHONE, "[phone]")
    .replace(RE_URL, "[url]")
    .replace(/\r?\n/g, " · ")
    .replace(/\s{2,}/g, " ")
    .trim();
}

/* ─────────────────────────────── call rows ───────────────────────────────── */

/**
 * The disposition vocabulary, retyped from `DISPOSITIONS` in lib/dialer.ts and
 * `DISPOSITIONS` in bin/trainer/_lib.py. All three must agree or the join
 * between a drilled rep and a real call silently produces zero matches.
 */
export const CALL_DISPOSITIONS = new Set([
  "no-answer", "voicemail", "gatekeeper", "conversation",
  "meeting", "callback", "not-interested", "bad-number", "dnc",
]);

/**
 * Dispositions that count as a WIN for class balance. Everything else is a dud.
 *
 * NOT written onto the row. `os/afferent.py` derives the class from the
 * `disposition` field for all 99 existing rows, and a row that carried its own
 * `outcome_value` would be scored by a different rule than its neighbours — two
 * class definitions in one file, which is how a dataset starts disagreeing with
 * itself. This set exists so the test can pin it against the Python one and fail
 * if either side moves.
 */
export const WINNING_DISPOSITIONS = new Set(["conversation", "meeting"]);

/**
 * Build one `calls.jsonl` row from a completed dial.
 *
 * SCHEMA IS COPIED, NOT DESIGNED. The eleven keys and their order are taken
 * verbatim from the 99 rows already in `areas/sales-trainer/ground-truth/calls.jsonl`
 * so this writes into the SAME store the miner does. Inventing a second,
 * better-shaped disposition store would leave the trainer, `bin/dial/learn.py`
 * and `os/afferent.py` reading the old one and finding nothing new in it — the
 * same failure as a store nobody writes, wearing a nicer schema.
 *
 * Two fields are deliberately left blank for the Python side to fill:
 *
 *   objections  derived by regex from `evidence`. The pattern library lives in
 *               bin/trainer/mine.py and must stay in one place; a TS copy would
 *               drift and the objection counts would depend on which writer
 *               produced the row.
 *   segment     resolved from the deal's full research blob, which the dial
 *               route does not carry. Classifying a segment from ~80 characters
 *               of disposition shorthand lands everything in "other".
 *
 * Both are backfilled by `refresh_ground_truth()` on the next mine, which
 * normalizes carried rows rather than rebuilding them. The DISPOSITION — the
 * label, the thing being learned — is captured here and never re-derived.
 *
 * @param {{
 *   date: string, company: string, disposition: string,
 *   gkOutcome?: string|null, hour?: number|null,
 *   cohort?: string, evidence?: string,
 * }} input
 * @returns {Record<string, unknown>}
 */
export function buildCallRow(input) {
  const disposition = String(input.disposition || "");
  if (!CALL_DISPOSITIONS.has(disposition)) {
    throw new Error(`buildCallRow: unknown disposition "${disposition}"`);
  }
  // The gatekeeper second axis is meaningful on a `gatekeeper` disposition and
  // on nothing else. Writing it elsewhere produces a field that reads as data
  // and means nothing, which is worse than not capturing it. "unknown" (he
  // skipped the prompt) is a real answer and is preserved as one.
  const gk =
    disposition === "gatekeeper"
      ? (input.gkOutcome ? String(input.gkOutcome) : "unknown")
      : "n/a";

  const hour =
    typeof input.hour === "number" && Number.isFinite(input.hour)
      ? Math.trunc(input.hour)
      : null;

  return {
    date: String(input.date || ""),
    company: String(input.company || ""),
    disposition,
    gk_outcome: gk,
    objections: [],
    segment: "",
    hour,
    cohort: String(input.cohort || ""),
    // `logged` is the miner's own word for a console-dispositioned call, as
    // opposed to `mined-prose` (a regex reading a human's shorthand). They are
    // not the same evidence and are never averaged without their labels.
    method: "logged",
    confidence: "high",
    evidence: scrubContacts(input.evidence || ""),
    // Stated, not inferred. `os/afferent.py` will fall back to inferring
    // `call-disposition` from the presence of a `disposition` key, but an
    // inferred provenance is one rename away from becoming an unlabelled row,
    // and unlabelled rows are how bmw's store ended up 99.9% "measured".
    outcome_source: SOURCE_CALL_DISPOSITION,
  };
}

/* ──────────────────────────── transition rows ────────────────────────────── */

/**
 * Provenance for a stage transition, decided by WHO moved it.
 *
 * This is the single most abusable call in the module. A transition applied by
 * `reconcileStagesFromLog` replaying an old log, or by an agent promoting its
 * own lead, is not evidence that anything happened in the world — it is this
 * repo agreeing with itself. Only a human acting on a real event is external.
 */
export function transitionSource(actor) {
  return HUMAN_ACTORS.has(String(actor || "")) ? SOURCE_STAGE_HUMAN : SOURCE_STAGE_PENDING;
}

/**
 * Class value for a transition, or `undefined` when the move resolved nothing.
 *
 * `sourced → contacted` is forward motion and is NOT a win; scoring it as one is
 * how a funnel dataset ends up 100% positive and carrying zero bits. Only a
 * terminal stage (and `meeting`, which is Auctus's north-star event — a
 * qualified call) resolves. Everything else records the move and abstains from
 * the label, which `os/afferent.py` counts as an observation without adding it
 * to either class.
 */
export function transitionValue(toStage) {
  const v = RESOLVED_STAGES[String(toStage)];
  return v === undefined ? undefined : v;
}

/**
 * Build one `transitions.jsonl` row.
 *
 * WHY A TYPED ROW AND NOT THE CSV WE ALREADY WRITE. `log.csv` already carries a
 * `stage-change` event, and it is a good audit trail, but its eighth column is
 * free prose ("via /pipeline board · disqualified") — so who moved the deal, on
 * what surface, and whether that was a human or a replay all have to be read out
 * of a sentence. That is the same shape as the 99 dispositions: the fact exists,
 * typed nowhere, waiting to be mined. This row states it.
 *
 * The CSV append stays exactly as it is. Lambo still recomputes every funnel
 * count from the log and never trusts a number the UI wrote; this store is
 * additive history, not a replacement.
 *
 * @param {{
 *   ts: string, date: string, pipeline: string,
 *   dealId: string, company: string,
 *   fromStage: string, toStage: string,
 *   actor: string, surface: string, trigger: string,
 * }} input
 */
export function buildTransitionRow(input) {
  const fromStage = String(input.fromStage || "");
  const toStage = String(input.toStage || "");
  if (!toStage) throw new Error("buildTransitionRow: toStage is required");
  if (fromStage === toStage) {
    throw new Error(`buildTransitionRow: not a transition (${fromStage} → ${toStage})`);
  }
  const row = {
    ts: String(input.ts || ""),
    date: String(input.date || ""),
    pipeline: String(input.pipeline || ""),
    deal_id: String(input.dealId || ""),
    company: String(input.company || ""),
    from_stage: fromStage,
    to_stage: toStage,
    actor: String(input.actor || ""),
    surface: String(input.surface || ""),
    trigger: String(input.trigger || ""),
    // `outcome` exists so the row reads as an observation to os/afferent.py,
    // which counts a row as carrying a label when it holds a disposition or an
    // outcome. The value is the stage reached — the event itself, not a verdict
    // about it.
    outcome: toStage,
    outcome_source: transitionSource(input.actor),
  };
  const val = transitionValue(toStage);
  if (val !== undefined) row.outcome_value = val;
  return row;
}

/* ──────────────────────────────── encoding ───────────────────────────────── */

/**
 * Serialize one row to a JSONL line.
 *
 * JSON.stringify escapes every control character, so an embedded newline in a
 * note cannot split a row — the hazard `appendNoteEvent` has to flatten around
 * because the CSV log is parsed line-by-line. Asserted in the tests rather than
 * assumed, because "the encoder handles it" is how a note ends up truncated.
 *
 * NO BOM, EVER. A PowerShell writer put a UTF-8 BOM on `deals.json` once; the
 * reader threw, the store rebuilt, and every `phone_verified` flag in the
 * pipeline was wiped. Nothing in this path writes a BOM and the test asserts the
 * first byte of a produced line is never U+FEFF.
 */
export function jsonlLine(row) {
  const line = JSON.stringify(row);
  if (line.includes("\n") || line.includes("\r")) {
    throw new Error("jsonlLine: encoded row contains a raw newline");
  }
  return line + "\n";
}

/**
 * Append one already-encoded line to a JSONL store. Never throws.
 *
 * APPEND, NOT READ-MODIFY-WRITE. Both of this repo's data-loss incidents came
 * from rewriting a whole file: a PowerShell writer put a UTF-8 BOM on
 * `deals.json`, the reader threw, the store rebuilt from CSV and every
 * `phone_verified` flag was wiped; and an `fs.rename` over an open destination
 * on Windows threw out of `upsertDeal`, 500'd the save and dropped the note that
 * had just been typed. `fs.appendFile` touches no existing byte, needs no temp
 * file and needs no rename, so neither failure mode is reachable from here.
 *
 * The trailing-newline guard is not cosmetic. A torn previous append (or a hand
 * edit that dropped the final newline) would splice two rows into one
 * unparseable line, and `read_jsonl` in `bin/trainer/_lib.py` skips a bad line
 * SILENTLY — so the loss would be invisible. Reading one byte is cheap next to a
 * disposition keypress and removes the whole class.
 *
 * Returns `{ok}` rather than throwing because the caller is `logCall`, which is
 * what makes a dial count. A missing observation row is survivable; a 500 that
 * loses the call Kenneth just made is not.
 */
export async function appendJsonlLine(abs, line) {
  try {
    await fs.mkdir(path.dirname(abs), { recursive: true });
    let prefix = "";
    let handle = null;
    try {
      handle = await fs.open(abs, "r");
      const { size } = await handle.stat();
      if (size > 0) {
        const buf = Buffer.alloc(1);
        await handle.read(buf, 0, 1, size - 1);
        if (buf[0] !== 0x0a) prefix = "\n";
      }
    } catch {
      // No file yet. An empty store is a correct empty store — it is created by
      // the first real row and never seeded with a placeholder.
    } finally {
      if (handle) await handle.close();
    }
    await fs.appendFile(abs, prefix + line, "utf8");
    return { ok: true };
  } catch (err) {
    return { ok: false, error: err.message };
  }
}
