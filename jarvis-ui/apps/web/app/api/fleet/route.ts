import { NextResponse } from "next/server";
import { getFleetAgents } from "@/lib/fleet";

export const dynamic = "force-dynamic";

/**
 * The full dispatchable fleet (every `.claude/agents/*.md` persona) for the
 * cockpit's "assign to agent" dropdown on the goals board. Read-only.
 */
export async function GET() {
  try {
    return NextResponse.json({ ok: true, agents: await getFleetAgents() });
  } catch {
    return NextResponse.json({ ok: false, agents: [] });
  }
}
