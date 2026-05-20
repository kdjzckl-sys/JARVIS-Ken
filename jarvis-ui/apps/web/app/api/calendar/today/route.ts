import { NextResponse } from "next/server";
import { listTodayEvents } from "@/lib/calendar";

export const dynamic = "force-dynamic";
export const revalidate = 300; // cache up to 5 min — matches spec's "refresh every 5 minutes"

export async function GET() {
  try {
    const events = await listTodayEvents(5);
    return NextResponse.json({ events });
  } catch (err) {
    const message = err instanceof Error ? err.message : String(err);
    return NextResponse.json({ events: [], error: message }, { status: 500 });
  }
}
