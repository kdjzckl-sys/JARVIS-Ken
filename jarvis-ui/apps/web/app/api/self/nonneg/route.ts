/**
 * GET  /api/self/nonneg          — this week's non-negotiables score.
 * POST /api/self/nonneg          — record one: { id, held, day? }
 *
 * Thin layer over lib/nonneg, which shells out to `os/self/nonneg.py`.
 * Class C compute — no model call, no spend.
 *
 * No cache on GET. The fed route caches because recomputing spawns Python over
 * a daily-refreshing dataset; here the whole point is that a toggle shows up
 * immediately, and reading a handful of JSONL rows is cheap.
 */
import { NextResponse } from "next/server";
import { getWeek, recordOne, ValidationError } from "@/lib/nonneg";

export const dynamic = "force-dynamic";

export async function GET(req: Request) {
  const week = new URL(req.url).searchParams.get("week") ?? undefined;
  try {
    return NextResponse.json(await getWeek(week));
  } catch (err) {
    return NextResponse.json(
      { error: err instanceof Error ? err.message : "failed to score the week" },
      { status: 500 },
    );
  }
}

export async function POST(req: Request) {
  let body: unknown;
  try {
    body = await req.json();
  } catch {
    return NextResponse.json({ error: "body must be JSON" }, { status: 400 });
  }
  const { id, held, day } = (body ?? {}) as {
    id?: unknown;
    held?: unknown;
    day?: unknown;
  };
  if (typeof id !== "string" || typeof held !== "boolean") {
    return NextResponse.json(
      { error: "id (string) and held (boolean) are required" },
      { status: 400 },
    );
  }
  if (day !== undefined && typeof day !== "string") {
    return NextResponse.json({ error: "day must be a string" }, { status: 400 });
  }
  try {
    await recordOne(id, held, day);
    // Return the rescored week so the tile never renders an optimistic number
    // it then has to walk back.
    return NextResponse.json(await getWeek());
  } catch (err) {
    if (err instanceof ValidationError) {
      return NextResponse.json({ error: err.message }, { status: 400 });
    }
    return NextResponse.json(
      { error: err instanceof Error ? err.message : "failed to record" },
      { status: 500 },
    );
  }
}
