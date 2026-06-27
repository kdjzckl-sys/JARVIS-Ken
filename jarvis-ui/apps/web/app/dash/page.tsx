import { RollupClient } from "@/components/dashboard/RollupClient";
import { getAgentsActivity } from "@/lib/agentsActivity";
import { getKpiBoards } from "@/lib/kpis";
import { getGoals } from "@/lib/goals";

export const dynamic = "force-dynamic";

/**
 * Dashboard index — the cross-business cockpit. Server-renders a snapshot of all
 * agents + KPI boards + goals; RollupClient then polls live and reduces them to a
 * one-screen rollup (goals progress, per-business health, headline KPIs, briefs).
 */
export default async function DashIndex() {
  const [agents, boards, goals] = await Promise.all([
    getAgentsActivity(),
    getKpiBoards(),
    getGoals(),
  ]);

  return <RollupClient initialAgents={agents} initialBoards={boards} initialGoals={goals} />;
}
