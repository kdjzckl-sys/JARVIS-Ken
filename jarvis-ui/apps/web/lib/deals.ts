import { promises as fs } from "fs";
import path from "path";
import { getVaultPath } from "./vault";
import {
  PIPELINES,
  scoreOf,
  bandFor,
  dealIdFromTitle,
  coercePriority,
  type PipelineKey,
  type DealsFile,
  type Deal,
  type Priority,
} from "@/config/pipelines";

/**
 * Server-side reader/writer for Lambo's interactive deal store. The UI's
 * pipeline board is a *co-writer* of `deals.json` alongside Lambo (the agent) —
 * this module is the only place the UI touches it, so the contract stays in one
 * spot. Two invariants hold the line against divergence:
 *
 *   1. `deals.json` is the live per-deal state (the Kanban cards).
 *   2. `log.csv` stays the append-only audit trail. On an Auctus stage move we
 *      append a `stage-change` row in Lambo's own event grammar, so Lambo can
 *      still recompute every funnel count from the log without ever trusting
 *      a number this UI wrote. D2D counts stay aggregate — a card move there
 *      patches `deals.json` only (the doors/convos rows are session-logged).
 */

const REL: Record<PipelineKey, { deals: string; log: string }> = {
  auctus: {
    deals: "areas/auctus/lambo/deals.json",
    log: "areas/auctus/lambo/log.csv",
  },
  internships: {
    deals: "areas/internships/lambo/deals.json",
    log: "areas/internships/lambo/log.csv",
  },
};

function today(): string {
  return new Date().toISOString().slice(0, 10);
}

function dealsPath(key: PipelineKey): string {
  return path.join(getVaultPath(), REL[key].deals);
}

function emptyFile(key: PipelineKey): DealsFile {
  return { pipeline: key, updated: "", deals: [] };
}

/** Coerce a parsed deal to the current schema, recomputing score/band defensively. */
function normalizeDeal(raw: Partial<Deal>, key: PipelineKey): Deal {
  const cfg = PIPELINES[key];
  const checklist: Record<string, boolean> = {};
  for (const c of cfg.checklist) checklist[c.key] = Boolean(raw.qual?.checklist?.[c.key]);
  const fit = Number(raw.qual?.fit) || 0;
  const intent = Number(raw.qual?.intent) || 0;
  const score = scoreOf(fit, intent);
  const stamp = raw.updated || raw.created || "";
  return {
    id: raw.id || dealIdFromTitle(raw.title || ""),
    title: raw.title || "",
    subtitle: raw.subtitle || "",
    stage: cfg.stages.some((s) => s.key === raw.stage) ? (raw.stage as string) : cfg.stages[0].key,
    acv: raw.acv === null || raw.acv === undefined ? null : Number(raw.acv),
    next_action: raw.next_action || "",
    next_touch: raw.next_touch || "",
    source: raw.source || "",
    priority: coercePriority(raw.priority),
    qual: {
      fit,
      intent,
      score,
      band: bandFor(score),
      checklist,
      disqualified: Boolean(raw.qual?.disqualified),
      reason: raw.qual?.reason || "",
    },
    notes: raw.notes || "",
    created: raw.created || stamp || "",
    updated: stamp || "",
  };
}

export async function readDeals(key: PipelineKey): Promise<DealsFile> {
  try {
    const text = await fs.readFile(dealsPath(key), "utf8");
    const parsed = JSON.parse(text) as Partial<DealsFile>;
    return {
      pipeline: key,
      updated: parsed.updated || "",
      deals: (parsed.deals || []).map((d) => normalizeDeal(d, key)),
    };
  } catch {
    // Absent or unparseable — surface an empty pipeline, never fabricate.
    return emptyFile(key);
  }
}

export async function readAllDeals(): Promise<Record<PipelineKey, DealsFile>> {
  const [auctus, internships] = await Promise.all([
    readDeals("auctus"),
    readDeals("internships"),
  ]);
  return { auctus, internships };
}

async function writeDeals(key: PipelineKey, file: DealsFile): Promise<void> {
  file.pipeline = key;
  file.updated = today();
  await fs.writeFile(dealsPath(key), JSON.stringify(file, null, 2) + "\n", "utf8");
}

/** Quote a CSV cell if it contains a comma, quote, or newline. */
function csvCell(v: string | number | null): string {
  const s = v === null || v === undefined ? "" : String(v);
  return /[",\n]/.test(s) ? `"${s.replace(/"/g, '""')}"` : s;
}

/**
 * Append a stage-change event to Lambo's Auctus `log.csv`, matching its schema:
 * `date,company,event,from_stage,to_stage,acv,source,notes`. Ensures the file
 * ends in a newline before appending so rows never run together.
 */
async function appendStageChange(
  key: PipelineKey,
  deal: Deal,
  fromStage: string,
  toStage: string,
): Promise<void> {
  if (!PIPELINES[key].logsToCsv) return;
  const abs = path.join(getVaultPath(), REL[key].log);
  const row =
    [
      today(),
      csvCell(deal.title),
      "stage-change",
      fromStage,
      toStage,
      csvCell(deal.acv),
      csvCell(deal.source),
      csvCell(`via /pipeline board${deal.qual.disqualified ? " · disqualified" : ""}`),
    ].join(",") + "\n";
  let existing = "";
  try {
    existing = await fs.readFile(abs, "utf8");
  } catch {
    // No log yet — Lambo seeds the header on first run; we only append events.
  }
  const prefix = existing && !existing.endsWith("\n") ? "\n" : "";
  await fs.appendFile(abs, prefix + row, "utf8");
}

/** Move one deal to a new stage. Patches deals.json + (Auctus) logs the event. */
export async function moveDeal(
  key: PipelineKey,
  id: string,
  toStage: string,
): Promise<Deal | null> {
  const cfg = PIPELINES[key];
  if (!cfg.stages.some((s) => s.key === toStage)) return null;
  const file = await readDeals(key);
  const deal = file.deals.find((d) => d.id === id);
  if (!deal) return null;
  const fromStage = deal.stage;
  if (fromStage === toStage) return deal;
  deal.stage = toStage;
  deal.updated = today();
  await writeDeals(key, file);
  await appendStageChange(key, deal, fromStage, toStage);
  return deal;
}

/** Demo seed cards — phased out automatically once real BMW leads land. */
const DEMO_IDS = new Set(["demo-acme-realty", "demo-borough-brokers", "demo-d2d-maple-st"]);

/**
 * Append new leads as `sourced` deals — the BMW → Lambo intake. Idempotent and
 * non-destructive: a company already in the store (by id) is skipped, never
 * overwritten, so a manual stage move / ACV / priority the board already holds
 * survives re-ingest. Once real leads land, the demo seed cards phase out.
 * Writes only when something actually changed.
 */
export async function addSourcedDeals(
  key: PipelineKey,
  incoming: Partial<Deal>[],
): Promise<{ added: number; skipped: number; total: number }> {
  const file = await readDeals(key);
  const ids = new Set(file.deals.map((d) => d.id));
  let added = 0;
  let skipped = 0;
  for (const inc of incoming) {
    const norm = normalizeDeal(inc, key);
    if (!norm.id || ids.has(norm.id)) {
      skipped++;
      continue;
    }
    ids.add(norm.id);
    norm.created = norm.created || today();
    norm.updated = norm.updated || today();
    file.deals.push(norm);
    added++;
  }

  let changed = added > 0;
  if (added > 0) {
    const before = file.deals.length;
    file.deals = file.deals.filter((d) => !DEMO_IDS.has(d.id));
    if (file.deals.length !== before) changed = true;
  }
  if (changed) await writeDeals(key, file);
  return { added, skipped, total: file.deals.length };
}

/**
 * Set a deal's manual priority (Kenneth's R/Y/G override). Patches `deals.json`
 * only — priority is a work-order flag, not a funnel event, so it deliberately
 * does NOT append to `log.csv`. Bumps `updated` so the later-timestamp-wins
 * reconciliation lets a board edit beat a stale agent snapshot.
 */
export async function setPriority(
  key: PipelineKey,
  id: string,
  priority: Priority,
): Promise<Deal | null> {
  const file = await readDeals(key);
  const deal = file.deals.find((d) => d.id === id);
  if (!deal) return null;
  deal.priority = priority;
  deal.updated = today();
  await writeDeals(key, file);
  return deal;
}

/**
 * Create or update a deal. New deals (no matching id) are appended; existing
 * ones are merged. Recomputes score/band from fit+intent. If the stage changed,
 * logs the stage-change event too.
 */
export async function upsertDeal(key: PipelineKey, input: Partial<Deal>): Promise<Deal | null> {
  const file = await readDeals(key);
  const incoming = normalizeDeal(input, key);
  if (!incoming.title) return null;
  if (!incoming.id) incoming.id = dealIdFromTitle(incoming.title);
  incoming.updated = today();

  const idx = file.deals.findIndex((d) => d.id === incoming.id);
  let fromStage: string | null = null;
  if (idx === -1) {
    incoming.created = incoming.created || today();
    file.deals.push(incoming);
  } else {
    fromStage = file.deals[idx].stage;
    incoming.created = file.deals[idx].created || incoming.created;
    file.deals[idx] = incoming;
  }
  await writeDeals(key, file);
  if (fromStage !== null && fromStage !== incoming.stage) {
    await appendStageChange(key, incoming, fromStage, incoming.stage);
  }
  return incoming;
}

export async function deleteDeal(key: PipelineKey, id: string): Promise<boolean> {
  const file = await readDeals(key);
  const before = file.deals.length;
  file.deals = file.deals.filter((d) => d.id !== id);
  if (file.deals.length === before) return false;
  await writeDeals(key, file);
  return true;
}
