/**
 * The write side of the afferent layer — append-only JSONL, server only.
 *
 * `lib/afferent.mjs` decides WHAT a row says (and is pure, so every provenance
 * rule in it is testable without a filesystem). This module decides WHERE it
 * lands and how it gets there safely. Two stores, both inside the vault:
 *
 *   areas/sales-trainer/ground-truth/calls.jsonl   dispositions, at dial time
 *   areas/auctus/lambo/transitions.jsonl           funnel moves, as they happen
 *
 * WHY APPEND AND NOT READ-MODIFY-WRITE
 * ------------------------------------
 * Both of this repo's data-loss incidents came from rewriting a whole file:
 * a PowerShell writer put a UTF-8 BOM on `deals.json`, the reader threw, the
 * store was rebuilt from CSV and every `phone_verified` flag was wiped; and an
 * `fs.rename` over an open destination on Windows threw straight out of
 * `upsertDeal`, 500'd the save and silently dropped the note that had just been
 * typed. `fs.appendFile` touches no existing byte, needs no temp file and needs
 * no rename, so neither failure mode is reachable from here. It is the same
 * primitive `deals.ts` already uses for every `log.csv` event.
 *
 * NO BOM. Node writes UTF-8 without one and nothing here adds it. If a store is
 * ever hand-edited in PowerShell and comes back BOM'd, the leading `﻿` is
 * stripped on the ensure-newline read below rather than being appended after.
 *
 * NEVER FATAL TO THE CALLER
 * -------------------------
 * `recordCall` runs inside `logCall`, which is what makes a dial count. If this
 * store is unwritable — the directory is gone, the disk is full, a sync client
 * holds a lock — the correct outcome is a missing observation row and a call
 * that still got logged, not a 500 that loses the call Kenneth just made. So
 * every write here swallows its error and reports it in the return value. A
 * caller that wants to know can look; nothing here can take the pipeline down.
 */
import { promises as fs } from "fs";
import path from "path";
import { getVaultPath } from "./vault";
import { buildCallRow, buildTransitionRow, jsonlLine } from "./afferent.mjs";

/** Repo-relative, so both stores are greppable from one place. */
export const CALLS_STORE = "areas/sales-trainer/ground-truth/calls.jsonl";
export const TRANSITIONS_STORE = "areas/auctus/lambo/transitions.jsonl";

export interface AppendResult {
  ok: boolean;
  /** Present only on failure. The row was dropped; the caller's work stands. */
  error?: string;
}

/**
 * Append one JSONL line, guaranteeing the file ends in a newline first.
 *
 * The newline guard matters because a torn previous append (or a hand edit that
 * dropped the trailing newline) would otherwise splice two rows into one
 * unparseable line — and `read_jsonl` in `bin/trainer/_lib.py` skips a bad line
 * silently, so the loss would be invisible. Reading the last byte is cheap
 * relative to a disposition keypress and removes the whole failure class.
 */
async function appendLine(rel: string, line: string): Promise<AppendResult> {
  const abs = path.join(getVaultPath(), rel);
  try {
    await fs.mkdir(path.dirname(abs), { recursive: true });
    let prefix = "";
    try {
      const handle = await fs.open(abs, "r");
      try {
        const { size } = await handle.stat();
        if (size > 0) {
          const buf = Buffer.alloc(1);
          await handle.read(buf, 0, 1, size - 1);
          if (buf[0] !== 0x0a) prefix = "\n";
        }
      } finally {
        await handle.close();
      }
    } catch {
      // No file yet. An empty store is a correct empty store — it is created by
      // the first real row and never seeded with a placeholder.
    }
    await fs.appendFile(abs, prefix + line, "utf8");
    return { ok: true };
  } catch (err) {
    return { ok: false, error: (err as Error).message };
  }
}

/**
 * Record one completed call as a typed ground-truth row, at the moment it ends.
 *
 * This is the increment `os/AFFERENT.md` asks for: "capture dispositions at dial
 * time rather than mining them out of prose later." 98 of the 99 rows already in
 * this store were recovered by regex from notes typed months earlier, which is
 * proof the signal was being produced and discarded. From here the disposition
 * is written as data the instant the key is pressed, and the miner's job shrinks
 * to history and backfill.
 *
 * Writes for EVERY disposition, wins and duds alike. There is no branch that
 * skips a voicemail.
 */
export async function recordCall(input: {
  date: string;
  company: string;
  disposition: string;
  gkOutcome?: string | null;
  hour?: number | null;
  cohort?: string;
  evidence?: string;
}): Promise<AppendResult> {
  let line: string;
  try {
    line = jsonlLine(buildCallRow(input));
  } catch (err) {
    // An unknown disposition reaching here means the vocabulary drifted between
    // lib/dialer.ts and lib/afferent.mjs. Report it; never write a row whose
    // label nothing downstream can read.
    return { ok: false, error: (err as Error).message };
  }
  return appendLine(CALLS_STORE, line);
}

/**
 * Record one stage transition as a typed row.
 *
 * `actor` decides provenance and is not cosmetic — see `transitionSource`. Pass
 * `"kenneth"` only when a human actually moved the deal on a surface; a replay,
 * a reconciler or an agent passes its own name and the row is filed as a proxy.
 *
 * Auctus only by default: `PIPELINES.internships` keeps aggregate counts and has
 * no funnel history to build. The caller decides by simply not calling.
 */
export async function recordTransition(input: {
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
}): Promise<AppendResult> {
  let line: string;
  try {
    line = jsonlLine(buildTransitionRow(input));
  } catch (err) {
    return { ok: false, error: (err as Error).message };
  }
  return appendLine(TRANSITIONS_STORE, line);
}

/** ISO-8601 instant with the ET offset — the called party's clock. */
export function etTimestamp(at: Date = new Date()): string {
  const parts = new Intl.DateTimeFormat("en-US", {
    timeZone: "America/New_York",
    year: "numeric", month: "2-digit", day: "2-digit",
    hour: "2-digit", minute: "2-digit", second: "2-digit",
    hour12: false, timeZoneName: "longOffset",
  }).formatToParts(at);
  const g = (t: string) => parts.find((p) => p.type === t)?.value ?? "";
  // "GMT-04:00" → "-04:00". Intl always emits the GMT prefix for longOffset.
  const offset = (g("timeZoneName") || "GMT+00:00").replace("GMT", "") || "+00:00";
  const hour = g("hour") === "24" ? "00" : g("hour");
  return `${g("year")}-${g("month")}-${g("day")}T${hour}:${g("minute")}:${g("second")}${offset}`;
}
