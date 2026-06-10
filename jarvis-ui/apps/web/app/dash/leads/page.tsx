import { LeadsClient } from "@/components/dashboard/LeadsClient";
import { getLeads, getD2dLeads } from "@/lib/leads";

export const dynamic = "force-dynamic";

/**
 * Leads surface inside the agent dashboard. Server-renders both sources — BMW's
 * deduped master + latest expansion run, and Kenneth's D2D field-sales tracker
 * (Lambo's `internships` deals) — so the tables are never blank on first paint;
 * the client then refreshes from /api/leads and handles search/filter/sort.
 */
export default async function LeadsPage() {
  const [{ leads, summary }, d2d] = await Promise.all([getLeads(), getD2dLeads()]);
  return (
    <LeadsClient
      initialLeads={leads}
      initialSummary={summary}
      initialD2d={d2d.leads}
      initialD2dSummary={d2d.summary}
    />
  );
}
