import { NextResponse } from "next/server";
import { getVaultPath } from "@/lib/vault";
import { readAnsweredIds } from "@/lib/answeredFlags";
import fs from "node:fs/promises";
import path from "node:path";

export const dynamic = "force-dynamic";

/**
 * Read jarvis-voice/runtime/status.json and return pending_escalations +
 * pending_questions. Polled by the dashboard every 4s to surface agent bus
 * notifications. This is the StatusBus file (same one /api/agents reads) —
 * NOT repo-root/runtime, which only holds the bus + reply queues.
 *
 * Escalations Kenneth has already answered are filtered out here rather than
 * in the client. The daemon holds each escalation in status.json's last-10
 * until ten newer ones evict it (~2 days at Chairman's cadence), so a flag
 * answered once would otherwise keep coming back every refresh. Filtering on
 * read — instead of rewriting status.json — keeps the daemon the sole writer
 * of that file and avoids a cross-process write race.
 */
export async function GET() {
  try {
    const statusPath = path.join(getVaultPath(), "jarvis-voice", "runtime", "status.json");
    const raw = await fs.readFile(statusPath, "utf-8");
    const data = JSON.parse(raw) as Record<string, unknown>;

    const answered = await readAnsweredIds();
    const escalations = (data.pending_escalations ?? []) as Array<{ id?: string }>;
    const open = escalations.filter((e) => !e.id || !answered.has(e.id));

    return NextResponse.json({
      ok: true,
      pending_escalations: open,
      pending_questions: data.pending_questions ?? [],
    });
  } catch {
    return NextResponse.json({ ok: false, pending_escalations: [], pending_questions: [] });
  }
}
