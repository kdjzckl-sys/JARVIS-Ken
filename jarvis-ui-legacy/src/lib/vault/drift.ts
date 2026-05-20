import "server-only";
import fs from "node:fs/promises";
import { FILES } from "./paths";
import { readMd } from "./md";
import type { DriftSignals } from "./types";

/**
 * Drift watch — three signals over a rolling window (default: last 7 days).
 *
 * Heuristics, on purpose (the markdown surface area is too varied to be exact):
 *   - daysWithoutCompassWork: days whose daily-note "Compass-serve" line is
 *     "no" OR absent.
 *   - intentOutputDivergence: count of `### HH:MM — <block>` entries whose
 *     "Hit:" is "n" or "partial".
 *   - nonNegotiableViolations: hard to detect from markdown alone — we count
 *     daily-note "Compass-serve" entries that are "no" as a proxy. Tighten
 *     this once compass tags non-negotiables in a parseable way.
 */
export async function computeDrift(windowDays = 7): Promise<DriftSignals> {
  const today = new Date();
  let daysWithoutCompassWork = 0;
  let intentOutputDivergence = 0;
  let nonNegotiableViolations = 0;
  let counted = 0;

  for (let i = 0; i < windowDays; i++) {
    const d = new Date(today);
    d.setDate(today.getDate() - i);
    const iso = d.toISOString().slice(0, 10);
    const { raw, exists } = await readMd(FILES.journalDaily(iso));
    if (!exists) continue;
    counted++;

    const compassServe = raw
      .match(/Compass-serve:\s*\S+/i)?.[0]
      ?.toLowerCase();
    if (!compassServe || /no/.test(compassServe)) {
      daysWithoutCompassWork++;
    }
    if (compassServe && /no/.test(compassServe)) {
      nonNegotiableViolations++;
    }

    const hitMatches = raw.match(/^-\s*Hit:\s*(y|n|partial)$/gim) ?? [];
    for (const m of hitMatches) {
      if (/n$|partial$/i.test(m)) intentOutputDivergence++;
    }
  }

  return {
    daysWithoutCompassWork,
    intentOutputDivergence,
    nonNegotiableViolations,
    windowDays: counted,
  };
}

export async function countInboxItems(): Promise<number> {
  const { raw, exists } = await readMd(FILES.inbox());
  if (!exists) return 0;
  const matches = raw.match(/^[-*]\s+/gm);
  return matches?.length ?? 0;
}

export async function ensureFsAccess(): Promise<boolean> {
  try {
    await fs.stat(FILES.areasDir());
    return true;
  } catch {
    return false;
  }
}
