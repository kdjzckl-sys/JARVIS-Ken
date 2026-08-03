import { NextResponse } from "next/server";
import { readNetwork } from "@/lib/network";

export const dynamic = "force-dynamic";

/**
 * Snapshot of the network CRM for the /network board's poll.
 *
 * Read-only: it parses `areas/network/**` markdown and overlays `decisions.json`.
 * No guard, matching the cockpit's other GET routes — it performs no side effect
 * and exposes nothing the page it serves doesn't already render.
 */
export async function GET() {
  try {
    const snapshot = await readNetwork();
    return NextResponse.json({ ok: true, snapshot });
  } catch (e) {
    return NextResponse.json(
      { ok: false, error: e instanceof Error ? e.message : String(e) },
      { status: 500 },
    );
  }
}
