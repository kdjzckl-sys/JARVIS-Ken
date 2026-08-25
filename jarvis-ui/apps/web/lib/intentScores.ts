import fs from "node:fs/promises";
import path from "node:path";

import { bandFor, scoreOf, type Deal, type DealsFile } from "@/config/pipelines";
import { getVaultPath } from "@/lib/vault";

/**
 * Read-side overlay for the intent layer (`bin/intent/`).
 *
 * WHY A SIDECAR AND NOT `deals.json`. The BMW ingest path in `deals.ts` treats a
 * non-zero stored `qual.intent` as "Kenneth qualified this deal himself" and stops
 * refreshing fit / BANT / notes for it. If the scorer wrote intent into the store,
 * it would silently freeze BMW's enrichment on every lead it touched — 608 of them.
 * So the score lives in its own file and is overlaid on the DISPLAY read path only,
 * exactly like `touchpoints` and `segment`. It is never persisted back.
 *
 * PRECEDENCE. A stored non-zero `qual.intent` is a human judgment (the board's
 * slider, or a deliberate qualification) and always wins. The overlay fills the
 * zeros — which is every machine-defaulted deal.
 */

export interface IntentComponent {
  type: string;
  points: number;
  n: number;
  idf: number;
  tier: number;
  newest_days: number;
  top_evidence: string;
  source: string;
  observed: string;
}

export interface IntentRow {
  intent: number;
  surge: number;
  subtotal: number;
  n_signals: number;
  components: IntentComponent[];
}

export interface IntentScores {
  engine: string;
  updated: string;
  taxonomy_version: number;
  scale_max: number;
  leads: Record<string, IntentRow>;
}

function scoresPath(): string {
  return path.join(getVaultPath(), "areas", "auctus", "intent", "scores.json");
}

/**
 * Load the sidecar. Returns null when the intent layer has never been run, when
 * the file is mid-write, or when it is malformed — the board must render fine
 * with no intent data at all, so every failure here is a silent no-overlay.
 */
export async function readIntentScores(): Promise<IntentScores | null> {
  try {
    const text = await fs.readFile(scoresPath(), "utf8");
    if (!text.trim()) return null;
    const clean = text.charCodeAt(0) === 0xfeff ? text.slice(1) : text;
    const parsed = JSON.parse(clean) as Partial<IntentScores>;
    if (!parsed || typeof parsed.leads !== "object" || parsed.leads === null) return null;
    return parsed as IntentScores;
  } catch {
    return null;
  }
}

/**
 * Overlay intent onto a deals file, recomputing score and band from it. Auctus
 * only — the D2D pipeline has no intent layer. A no-op when the sidecar is absent.
 */
export function withIntent(file: DealsFile, scores: IntentScores | null): DealsFile {
  if (!scores || file.pipeline !== "auctus") return file;
  return {
    ...file,
    deals: file.deals.map((d): Deal => {
      const row = scores.leads[d.id];
      if (!row || !row.intent) return d;
      // A human-set intent is never overwritten.
      if (d.qual.intent) return d;
      const intent = row.intent;
      const score = scoreOf(d.qual.fit, intent);
      return {
        ...d,
        qual: { ...d.qual, intent, score, band: bandFor(score) },
        intent_source: "signals",
        intent_surge: row.surge,
        intent_signals: row.n_signals,
        intent_top: row.components.slice(0, 3).map((c) => ({
          type: c.type,
          points: c.points,
          age_days: c.newest_days,
          evidence: c.top_evidence,
          source: c.source,
        })),
      };
    }),
  };
}

