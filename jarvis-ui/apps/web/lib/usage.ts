import { promises as fs } from "fs";
import path from "path";
import { getVaultPath } from "./vault";

export type UsageStat = { agent: string; cost: number; runs: number };
export type UsageSummary = {
  totalCost: number;
  totalRuns: number;
  today: string;
  perAgent: UsageStat[];
};

/**
 * Today's agent spend, parsed from runtime/agent-usage.log (one line per run:
 * "<ts> agent=<a> status=ok cost_usd=<n> ..."). Powers the AI-OPS token/cost panel.
 */
export async function getUsage(): Promise<UsageSummary> {
  const today = new Date().toISOString().slice(0, 10);
  let raw = "";
  try {
    raw = await fs.readFile(path.join(getVaultPath(), "runtime", "agent-usage.log"), "utf8");
  } catch {
    return { totalCost: 0, totalRuns: 0, today, perAgent: [] };
  }

  const byAgent = new Map<string, UsageStat>();
  let totalCost = 0;
  let totalRuns = 0;
  for (const line of raw.split(/\r?\n/)) {
    if (!line.startsWith(today)) continue;
    const agent = /agent=(\S+)/.exec(line)?.[1] ?? "?";
    const cost = parseFloat(/cost_usd=([0-9.]+)/.exec(line)?.[1] ?? "0") || 0;
    const ok = /status=ok/.test(line);
    totalCost += cost;
    if (ok) totalRuns += 1;
    const cur = byAgent.get(agent) ?? { agent, cost: 0, runs: 0 };
    cur.cost += cost;
    if (ok) cur.runs += 1;
    byAgent.set(agent, cur);
  }

  const perAgent = [...byAgent.values()]
    .filter((s) => s.cost > 0 || s.runs > 0)
    .sort((a, b) => b.cost - a.cost)
    .slice(0, 6);
  return { totalCost, totalRuns, today, perAgent };
}
