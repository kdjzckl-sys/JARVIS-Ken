import fs from "node:fs/promises";
import path from "node:path";
import { getVaultPath } from "@/lib/vault";
import { etMinutes } from "@/lib/openToday.mjs";
import type { Deal } from "@/config/pipelines";
import {
  buildModel,
  dealLineInput,
  lineTypeOf,
  scoreLead,
  segmentOf,
  type DmModel,
  type DmReach,
  type ScorableLead,
  type TapeRow,
} from "@/lib/dmReach.mjs";

/**
 * Read side of lib/dmReach.mjs. The tape is the trainer's recovered call outcomes
 * (areas/sales-trainer/ground-truth/calls.jsonl, rebuilt by `bin/trainer/mine.py --write`, which the
 * Auctus morning task runs daily), joined back to the book so each outcome lands on the line type and
 * segment of the lead it was about.
 *
 * Never throws. No tape = every lead scored on its priors alone, labeled `prior`.
 */
const TAPE = "areas/sales-trainer/ground-truth/calls.jsonl";

let cache: { sig: string; rows: TapeRow[] } | null = null;

async function readTape(): Promise<TapeRow[]> {
  const abs = path.join(getVaultPath(), TAPE);
  try {
    const st = await fs.stat(abs);
    const sig = `${st.mtimeMs}:${st.size}`;
    if (cache && cache.sig === sig) return cache.rows;
    const rows: TapeRow[] = [];
    for (const line of (await fs.readFile(abs, "utf8")).split(/\r?\n/)) {
      if (!line.trim()) continue;
      try {
        rows.push(JSON.parse(line) as TapeRow);
      } catch {
        /* a torn line is skipped, not fatal */
      }
    }
    cache = { sig, rows };
    return rows;
  } catch {
    return [];
  }
}

export async function readDmModel(deals: Deal[]): Promise<DmModel> {
  const rows = await readTape();
  const byTitle = new Map(deals.map((d) => [d.title.trim().toLowerCase(), d]));
  return buildModel(rows, (company) => {
    const d = byTitle.get(String(company || "").trim().toLowerCase());
    if (!d) return null;
    return { line: lineTypeOf(dealLineInput(d)), segment: segmentOf(d.title, d.subtitle || "", d.notes || "") };
  });
}

/** ET weekday 0-6 for `now`. */
export function etWeekday(now: Date = new Date()): number {
  const wd = new Intl.DateTimeFormat("en-US", { timeZone: "America/New_York", weekday: "short" }).format(now);
  return ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"].indexOf(wd);
}

export function scoreRows<T extends ScorableLead>(rows: T[], model: DmModel, now: Date = new Date()): (T & { dmReach: DmReach })[] {
  const clock = { min: etMinutes(now), weekday: etWeekday(now) };
  return rows.map((r) => Object.assign(r, { dmReach: scoreLead(r, model, clock) }));
}
