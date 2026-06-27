import { NextResponse } from "next/server";
import { getGoals } from "@/lib/goals";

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
