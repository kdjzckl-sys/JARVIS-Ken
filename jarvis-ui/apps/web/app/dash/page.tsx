import { RollupClient } from "@/components/dashboard/RollupClient";
import { getAgentsActivity } from "@/lib/agentsActivity";
import { getKpiBoards } from "@/lib/kpis";

export const dynamic = "force-dynamic";

/**
 * Dashboard index — the cross-business cockpit. Server-renders a snapshot of all
 * agents + KPI boards; RollupClient then polls live and reduces them to a
 * one-screen rollup (per-business health, headline KPIs, recent briefs, errors).
 */
export default async function DashIndex() {
  const [agents, boards] = await Promise.all([
    getAgentsActivity(),
    getKpiBoards(),
  ]);

  return <RollupClient initialAgents={agents} initialBoards={boards} />;
}
