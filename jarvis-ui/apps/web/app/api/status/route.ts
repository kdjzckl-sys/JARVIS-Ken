import { NextResponse } from "next/server";
import { getVaultPath } from "@/lib/vault";
import fs from "node:fs/promises";
import path from "node:path";

export const dynamic = "force-dynamic";

/**
 * Read jarvis-voice/runtime/status.json and return pending_escalations +
 * pending_questions. Polled by the dashboard every 4s to surface agent bus
 * notifications. This is the StatusBus file (same one /api/agents reads) —
 * NOT repo-root/runtime, which only holds the bus + reply queues.
 */
export async function GET() {
  try {
    const statusPath = path.join(getVaultPath(), "jarvis-voice", "runtime", "status.json");
    const raw = await fs.readFile(statusPath, "utf-8");
    const data = JSON.parse(raw) as Record<string, unknown>;
    return NextResponse.json({
      ok: true,
      pending_escalations: data.pending_escalations ?? [],
      pending_questions: data.pending_questions ?? [],
    });
  } catch {
    return NextResponse.json({ ok: false, pending_escalations: [], pending_questions: [] });
  }
}
