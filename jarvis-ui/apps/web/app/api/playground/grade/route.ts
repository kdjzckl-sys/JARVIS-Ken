import { NextResponse } from "next/server";
import { gradeCard } from "@/lib/playground";

export const dynamic = "force-dynamic";

/**
 * Grade one drill card. Body: { id, correct }. Persists the spaced-repetition
 * reschedule to deck.jsonl so the same misses come back sooner — this is the
 * playground's memory, and it's what makes drilling actually stick.
 */
export async function POST(req: Request) {
  try {
    const { id, correct } = (await req.json()) as { id?: string; correct?: boolean };
    if (!id || typeof correct !== "boolean") {
      return NextResponse.json({ ok: false, error: "id and correct required" }, { status: 400 });
    }
    const card = await gradeCard(id, correct);
    if (!card) return NextResponse.json({ ok: false, error: "card not found" }, { status: 404 });
    return NextResponse.json({ ok: true, card });
  } catch {
    return NextResponse.json({ ok: false, error: "grade failed" }, { status: 500 });
  }
}
