import { NextResponse } from "next/server";
import { getLeads } from "@/lib/leads";

export const dynamic = "force-dynamic";

/**
 * BMW real-estate leads for the agent dashboard — the deduped master plus the
 * latest expansion run. Read-only; sourced from the BMW agent's CSVs.
 */
export async function GET() {
  const { leads, summary } = await getLeads();
  return NextResponse.json({ ok: true, leads, summary });
}
