/**
 * Data layer for the Self OS non-negotiables instrument (`os/self`).
 *
 * One loader and one writer, both shelling out to `os/self/nonneg.py` rather
 * than reimplementing the cadence rules in TypeScript. Same reason lib/fed.ts
 * shells out to the FOMC CLI: one implementation of the scoring, so the cockpit
 * and the terminal can never disagree about whether a week held.
 *
 * Class A data (sleep, training, diet, family time are Kenneth-identifying) but
 * Class C compute — no model call, no key, no network, no spend. The rows never
 * leave the box.
 *
 * INJECTION. Unlike /api/fed, this surface takes input. Every field is validated
 * against the spec before it reaches execFile, and execFile is given an argv
 * ARRAY, never a shell string, so nothing here is interpolated into a command
 * line. nonneg.py validates a second time and exits on an unknown id or a
 * malformed day.
 */
import path from "node:path";
import { promisify } from "node:util";
import { getVaultPath } from "@/lib/vault";

export const SELF_DIR = "os/self";

export type Cell = "held" | "missed" | null;

export interface NonNegResult {
  id: string;
  need: string;
  state: "HELD" | "ON TRACK" | "MISSED" | "UNKNOWN";
  held: number;
  missed: number;
  unknown: number;
  assumed: boolean;
  prompt: string;
  grid: Cell[];
  cadence: { kind: "daily" | "weekly_count"; n?: number };
  cadence_source: string;
  compass_line: string;
}

export interface NonNegWeek {
  week: string;
  monday: string;
  sunday: string;
  days: string[];
  today: string;
  elapsed: number;
  results: NonNegResult[];
  days_clean: number;
  nonneg_held: number;
  n_nonneg: number;
  coverage: number;
  known_slots: number;
  total_slots: number;
  /** Non-empty when a compass line no longer matches compass.md verbatim. */
  compass_drift: string[];
}

async function run(args: string[]): Promise<string> {
  const { execFile } = await import("child_process");
  const execFileAsync = promisify(execFile);
  const repo = getVaultPath();
  const { stdout } = await execFileAsync(
    "python",
    [path.join(repo, SELF_DIR, "nonneg.py"), ...args],
    { cwd: repo, timeout: 15_000, windowsHide: true },
  );
  return stdout;
}

export async function getWeek(week?: string): Promise<NonNegWeek> {
  const args = ["week", "--json"];
  // ISO week ids only. Anything else is dropped rather than passed through.
  if (week && /^\d{4}-W\d{2}$/.test(week)) args.push("--week", week);
  return JSON.parse(await run(args)) as NonNegWeek;
}

export class ValidationError extends Error {}

/**
 * Record one non-negotiable for one day.
 *
 * `id` is checked against the ids the spec actually returned this week, so the
 * allowlist comes from spec.json rather than from a copy of it that could drift.
 */
export async function recordOne(
  id: string,
  held: boolean,
  day?: string,
): Promise<void> {
  if (day !== undefined && !/^\d{4}-\d{2}-\d{2}$/.test(day)) {
    throw new ValidationError("day must be YYYY-MM-DD");
  }
  if (typeof held !== "boolean") {
    throw new ValidationError("held must be a boolean");
  }
  const week = await getWeek();
  if (!week.results.some((r) => r.id === id)) {
    throw new ValidationError(`unknown non-negotiable '${String(id).slice(0, 40)}'`);
  }
  const args = ["record", "--id", id, "--held", held ? "yes" : "no"];
  if (day) args.push("--day", day);
  await run(args);
}
