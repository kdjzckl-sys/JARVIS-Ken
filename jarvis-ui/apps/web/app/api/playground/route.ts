import { NextResponse } from "next/server";
import { getPlaygroundState } from "@/lib/playground";

export const dynamic = "force-dynamic";

/** Serves the learning playground state (deck stats, due cards, weak spots) to /learn. */
export async function GET() {
  try {
    return NextResponse.json({ ok: true, ...(await getPlaygroundState()) });
  } catch {
    return NextResponse.json({ ok: false });
  }
}
