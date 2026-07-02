import { NextResponse } from "next/server";
import { AGENT_CODENAMES, type AgentCodename } from "@/config/agents";
import { requireCockpitRequest } from "@/lib/cockpitGuard";

export const dynamic = "force-dynamic";

// Every agent that has an orb on the UI is launchable — validate against the
// single source of truth in config/agents.ts so adding an orb there is all it
// takes. (This route only signals the bus; the agent runner does the work.)
const AGENTS = AGENT_CODENAMES;
type Agent = AgentCodename;

interface DispatchBody {
  agent?: string;
  task?: string;
  correlationId?: string;
}

/**
 * Server-side dispatch. The client tool calls this — the route validates
 * inputs and POSTs an agent.dispatched event to the bus on localhost:8300.
 * Keeping the bus call server-side means the bus URL is configurable via
 * env without exposing it to the browser bundle.
 *
 * This route does NOT actually run the agent — that's the agent runner's
 * job (Mercedes, BMW, etc., wherever they live). It only signals the bus
 * so the UI lights up.
 */
export async function POST(req: Request) {
  // CSRF: this route fires an agent.dispatched side effect on the loopback bus.
  // Its authority is its network position, so a hostile tailnet page must not be
  // able to drive it. Forced-preflight custom header + fail-closed Origin.
  // [Ultron audit P0] — guard first, before touching the body.
  const blocked = requireCockpitRequest(req);
  if (blocked) return blocked;

  let body: DispatchBody;
  try {
    body = (await req.json()) as DispatchBody;
  } catch {
    return NextResponse.json(
      { ok: false, error: "invalid JSON body" },
      { status: 400 },
    );
  }

  const agent = body.agent?.toLowerCase().trim();
  const task = body.task?.trim();
  if (!agent || !AGENTS.includes(agent as Agent)) {
    return NextResponse.json(
      {
        ok: false,
        error: `unknown agent "${body.agent}". Known: ${AGENTS.join(", ")}.`,
      },
      { status: 400 },
    );
  }
  if (!task) {
    return NextResponse.json(
      { ok: false, error: "task is required" },
      { status: 400 },
    );
  }

  const correlationId =
    body.correlationId ||
    `${Date.now().toString(36)}-${Math.random().toString(36).slice(2, 8)}`;

  const busUrl = process.env.EVENT_BUS_URL || "http://localhost:8300";
  try {
    const r = await fetch(`${busUrl}/emit`, {
      method: "POST",
      headers: { "content-type": "application/json" },
      body: JSON.stringify({
        type: "agent.dispatched",
        agent,
        correlationId,
        task,
        ts: Date.now(),
      }),
    });
    if (!r.ok) {
      return NextResponse.json(
        { ok: false, error: `bus rejected: HTTP ${r.status}`, correlationId },
        { status: 502 },
      );
    }
  } catch (err) {
    return NextResponse.json(
      {
        ok: false,
        error: `bus unreachable at ${busUrl}: ${err instanceof Error ? err.message : String(err)}`,
        correlationId,
      },
      { status: 502 },
    );
  }

  return NextResponse.json({ ok: true, correlationId });
}
