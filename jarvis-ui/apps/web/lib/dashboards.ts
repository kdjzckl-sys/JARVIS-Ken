import { readDeals } from "./deals";
import { ingestBmwLeads } from "./bmwIngest";
import { PIPELINES } from "@/config/pipelines";

/**
 * Live aggregation for the Auctus pipeline dashboard card. Reads Lambo's
 * per-deal store (`areas/auctus/lambo/deals.json`) directly — the live source of
 * truth for current per-deal state — instead of the rendered `board.md` summary,
 * so the card reflects deals the moment BMW enters them or the board moves them.
 *
 * `readDeals` is fail-soft (missing / malformed JSON → empty pipeline), so this
 * never throws: a broken file surfaces as the honest empty state, not a crash.
 */

export interface AuctusDashboard {
  /** Count of deals currently in each stage, keyed by stage key (incl. won/lost). */
  stages: Record<string, number>;
  /** Sum of acv across OPEN deals (not won, not lost). Deals with no acv add nothing. */
  pipelineValue: number;
  /** Sum of acv across Closed-won deals. */
  wonValue: number;
  /** True once there is at least one deal — drives the "NO DATA YET" badge. */
  hasData: boolean;
  /** Open deals carrying no acv — lets the card show "— (ACV unset)" honestly. */
  acvUnsetCount: number;
}

/** Stages that are terminal — excluded from open-pipeline value. */
const TERMINAL = new Set(["won", "lost"]);

export async function getAuctusDashboard(): Promise<AuctusDashboard> {
  await ingestBmwLeads().catch(() => {}); // pull in new BMW leads before aggregating
  const file = await readDeals("auctus"); // fail-soft → { deals: [] }

  const stages: Record<string, number> = {};
  for (const s of PIPELINES.auctus.stages) stages[s.key] = 0;

  let pipelineValue = 0;
  let wonValue = 0;
  let acvUnsetCount = 0;

  for (const d of file.deals) {
    stages[d.stage] = (stages[d.stage] ?? 0) + 1;
    const acv = typeof d.acv === "number" ? d.acv : null; // readDeals already coerces, belt-and-suspenders
    if (d.stage === "won") {
      if (acv !== null) wonValue += acv;
    } else if (!TERMINAL.has(d.stage)) {
      if (acv !== null) pipelineValue += acv;
      else acvUnsetCount += 1;
    }
  }

  return {
    stages,
    pipelineValue,
    wonValue,
    hasData: file.deals.length > 0,
    acvUnsetCount,
  };
}
