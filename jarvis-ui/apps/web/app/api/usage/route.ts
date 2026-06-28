import { NextResponse } from "next/server";
import { getUsage } from "@/lib/usage";

export const dynamic = "force-dynamic";

/** Today's agent token/cost spend for the AI-OPS panel. */
export async function GET() {
  try {
    return NextResponse.json({ ok: true, ...(await getUsage()) });
  } catch {
    return NextResponse.json({ ok: false, totalCost: 0, totalRuns: 0, perAgent: [] });
  }
}
