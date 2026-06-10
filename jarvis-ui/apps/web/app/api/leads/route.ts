import { NextResponse } from "next/server";
import { getLeads, getD2dLeads } from "@/lib/leads";

export const dynamic = "force-dynamic";

/**
 * Leads for the agent dashboard — BMW's deduped real-estate lists (master plus
 * the latest expansion run) and Kenneth's own D2D field-sales tracker (Lambo's
 * `internships` deals). Both read-only; the editable D2D board is `/pipeline`.
 */
export async function GET() {
  const [bmw, d2d] = await Promise.all([getLeads(), getD2dLeads()]);
  return NextResponse.json({
    ok: true,
    leads: bmw.leads,
    summary: bmw.summary,
    d2d,
  });
}
