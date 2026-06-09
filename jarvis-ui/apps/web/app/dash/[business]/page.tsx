import { notFound } from "next/navigation";
import { DashboardClient } from "@/components/dashboard/DashboardClient";
import {
  getAgentsActivity,
  BUSINESS_LABELS,
  BUSINESSES,
} from "@/lib/agentsActivity";
import { getKpiBoardsForBusiness } from "@/lib/kpis";
import { getAuctusDashboard, type AuctusDashboard } from "@/lib/dashboards";
import type { Business } from "@/config/agents";

export const dynamic = "force-dynamic";

/**
 * Per-business agent dashboard — /dash/auctus, /dash/altego, /dash/personal,
 * /dash/network. Server-renders the current activity snapshot; the client then
 * polls /api/agents for live updates.
 */
export default async function BusinessDashboard({
  params,
}: {
  params: Promise<{ business: string }>;
}) {
  const { business } = await params;
  if (!(BUSINESSES as string[]).includes(business)) notFound();
  const biz = business as Business;

  const [initial, kpiBoards, auctusDashboard] = await Promise.all([
    getAgentsActivity(biz),
    getKpiBoardsForBusiness(biz),
    biz === "auctus"
      ? getAuctusDashboard()
      : Promise.resolve<AuctusDashboard | null>(null),
  ]);

  return (
    <DashboardClient
      business={biz}
      label={BUSINESS_LABELS[biz]}
      initial={initial}
      initialKpis={kpiBoards}
      initialAuctusDashboard={auctusDashboard}
    />
  );
}
