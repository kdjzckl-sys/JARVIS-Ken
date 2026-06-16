import { NextResponse } from "next/server";
import { getVaultPath } from "@/lib/vault";
import fs from "node:fs/promises";
import path from "node:path";

export const dynamic = "force-dynamic";

/**
 * Read runtime/status.json and return pending_escalations + pending_questions.
 * Polled by the dashboard every 4s to surface agent bus notifications.
 */
export async function GET() {
  try {
    const statusPath = path.join(getVaultPath(), "..", "runtime", "status.json");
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
