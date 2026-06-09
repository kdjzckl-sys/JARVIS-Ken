import { LeadsClient } from "@/components/dashboard/LeadsClient";
import { getLeads } from "@/lib/leads";

export const dynamic = "force-dynamic";

/**
 * BMW leads surface inside the agent dashboard. Server-renders the deduped
 * master + latest expansion run so the table is never blank on first paint;
 * the client then refreshes from /api/leads and handles search/filter/sort.
 */
export default async function LeadsPage() {
  const { leads, summary } = await getLeads();
  return <LeadsClient initialLeads={leads} initialSummary={summary} />;
}
