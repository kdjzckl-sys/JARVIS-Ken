import { NextResponse } from "next/server";
import { getKpiBoardsForBusiness, getKpiBoards } from "@/lib/kpis";

export const dynamic = "force-dynamic";

/**
 * Lambo KPI boards for the dashboards. `?business=auctus` scopes to that
 * business's funnels; omitted returns every board. Polled by the dashboard
 * client alongside /api/agents.
 */
export async function GET(req: Request) {
  const business = new URL(req.url).searchParams.get("business");
  const boards = business
    ? await getKpiBoardsForBusiness(business)
    : await getKpiBoards();
  return NextResponse.json({ ok: true, boards });
}
