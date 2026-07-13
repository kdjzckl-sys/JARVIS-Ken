import { NextResponse } from "next/server";
import { getGoals } from "@/lib/goals";
import { createGoal, GoalWriteError, type GoalGate } from "@/lib/goalsWrite";
import { requireCockpitRequest } from "@/lib/cockpitGuard";

export const dynamic = "force-dynamic";

/**
 * Serves the repo-root goals/ layer to the cockpit. Polled by /dash every 4s so
 * the goals board reflects what the overnight goal-runner advanced.
 */
export async function GET() {
  try {
    return NextResponse.json({ ok: true, goals: await getGoals() });
  } catch {
    return NextResponse.json({ ok: false, goals: [] });
  }
}

interface CreateBody {
  title?: string;
  owner?: string;
  verify?: string;
  gateMode?: "checklist" | "cmd";
  gateCommand?: string;
  checklist?: unknown;
  review?: "once" | "weekly";
}

/**
 * Create a new goal/loop from the board. Writes a `goals/<slug>.md` the nightly
 * goal-runner will drive. Guarded — this is a filesystem write with the same
 * ambient authority as /api/dispatch.
 */
export async function POST(req: Request) {
  const blocked = requireCockpitRequest(req);
  if (blocked) return blocked;

  let body: CreateBody;
  try {
    body = (await req.json()) as CreateBody;
  } catch {
    return NextResponse.json({ ok: false, error: "invalid JSON body" }, { status: 400 });
  }

  const gate: GoalGate =
    body.gateMode === "cmd"
      ? { mode: "cmd", command: (body.gateCommand || "").trim() }
      : { mode: "checklist" };
  const checklist = Array.isArray(body.checklist)
    ? body.checklist.filter((x): x is string => typeof x === "string")
    : [];

  try {
    const res = await createGoal({
      title: (body.title || "").trim(),
      owner: (body.owner || "").trim(),
      verify: (body.verify || "").trim() || undefined,
      gate,
      checklist,
      review: body.review === "weekly" ? "weekly" : "once",
    });
    return NextResponse.json(res);
  } catch (e) {
    const msg = e instanceof GoalWriteError ? e.message : "failed to create goal";
    const status = e instanceof GoalWriteError ? 400 : 500;
    return NextResponse.json({ ok: false, error: msg }, { status });
  }
}
