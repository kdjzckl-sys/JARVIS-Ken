import { NextResponse } from "next/server";
import { getAgentsActivity, BUSINESSES } from "@/lib/agentsActivity";
import type { Business } from "@/config/agents";

export const dynamic = "force-dynamic";

/**
 * Live agent activity for the per-business dashboards. Optional `?business=`
 * filter (auctus | altego | personal | network); omitted returns all agents.
 * Polled by the dashboard client every few seconds.
 */
export async function GET(req: Request) {
  const url = new URL(req.url);
  const raw = url.searchParams.get("business");
  const business =
    raw && (BUSINESSES as string[]).includes(raw)
      ? (raw as Business)
      : undefined;
  const agents = await getAgentsActivity(business);
  return NextResponse.json({ ok: true, agents });
}
