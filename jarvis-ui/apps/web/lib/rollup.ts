import type { AgentActivity } from "./agentsActivity";
import type { KpiBoard } from "./kpis";
import { BUSINESS_LABELS, BUSINESSES, type Business } from "@/config/agents";

/**
 * Pure rollup builder for the /dash cockpit index. Takes the same data the
 * per-business pages poll (all agents + all KPI boards) and reduces it to a
 * one-screen cross-business view: per-business health, a headline KPI where one
 * exists, recent briefs across everything, and any agents currently in error.
 *
 * Pure (no fs) so the server seeds it and the client recomputes it on each poll
 * from the API payloads.
 */

export interface BizSummary {
  business: Business;
  label: string;
  total: number;
  working: number;
  error: number;
  lastActivity: string | null; // normalized "YYYY-MM-DD HH:MM"
  headlineKpi: { label: string; value: string } | null;
}

export interface BriefRef {
  codename: string;
  label: string;
  color: string;
  business: Business;
  path: string;
  ts: string | null;
}

export interface ErrorRef {
  codename: string;
  label: string;
  business: Business;
  message: string;
}

export interface RollupData {
  businesses: BizSummary[];
  briefs: BriefRef[];
  errors: ErrorRef[];
}

/** Normalize mixed run timestamps to a lexically-sortable "YYYY-MM-DD HH:MM". */
function sortKey(ts: string | null): string {
  if (!ts) return "";
  return ts.replace("T", " ").slice(0, 16);
}

/**
 * Pick the headline KPI for a business's board: the first KPI with real data,
 * else null. Today only Auctus has boards, and they're empty until Lambo logs.
 */
function headlineKpi(
  boards: KpiBoard[],
  business: Business,
): { label: string; value: string } | null {
  if (business !== "auctus") return null;
  const board = boards.find((b) => b.hasData);
  if (!board) return null;
  const k = board.kpis.find((k) => !/no data|—/.test(k.value));
  if (!k) return null;
  return { label: k.label.replace(/\s*\([^)]*\)\s*$/, ""), value: k.value };
}

export function buildRollup(
  agents: AgentActivity[],
  boards: KpiBoard[],
): RollupData {
  const businesses: BizSummary[] = BUSINESSES.map((b) => {
    const inBiz = agents.filter((a) => a.business === b);
    const lastActivity =
      inBiz
        .map((a) => sortKey(a.lastRun))
        .filter(Boolean)
        .sort()
        .pop() ?? null;
    return {
      business: b,
      label: BUSINESS_LABELS[b],
      total: inBiz.length,
      working: inBiz.filter((a) => a.state === "thinking").length,
      error: inBiz.filter((a) => a.state === "error").length,
      lastActivity,
      headlineKpi: headlineKpi(boards, b),
    };
  });

  const briefs: BriefRef[] = agents
    .filter((a) => a.lastBrief)
    .map((a) => ({
      codename: a.codename,
      label: a.label,
      color: a.color,
      business: a.business,
      path: a.lastBrief as string,
      ts: a.lastRun,
    }))
    .sort((x, y) => sortKey(y.ts).localeCompare(sortKey(x.ts)))
    .slice(0, 8);

  const errors: ErrorRef[] = agents
    .filter((a) => a.state === "error" && a.lastError)
    .map((a) => ({
      codename: a.codename,
      label: a.label,
      business: a.business,
      message: a.lastError as string,
    }));

  return { businesses, briefs, errors };
}
