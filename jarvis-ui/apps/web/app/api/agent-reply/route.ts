import { NextResponse } from "next/server";
import { getVaultPath } from "@/lib/vault";
import fs from "node:fs/promises";
import path from "node:path";

export const dynamic = "force-dynamic";

/**
 * POST { msg_id: string, text: string }
 *
 * Routes Kenneth's reply to a pending agent question:
 * 1. Read runtime/pending-questions/<msg_id>.json to find the reply_file path.
 * 2. Write the reply text to that file.
 * 3. Delete the pending-questions entry (removes the dashboard card).
 * 4. Update runtime/status.json to drop the answered question from pending_questions.
 */
export async function POST(req: Request) {
  let body: { msg_id?: string; text?: string };
  try {
    body = (await req.json()) as { msg_id?: string; text?: string };
  } catch {
    return NextResponse.json({ ok: false, error: "invalid JSON" }, { status: 400 });
  }

  const { msg_id, text } = body;
  if (!msg_id || !text?.trim()) {
    return NextResponse.json({ ok: false, error: "msg_id and text required" }, { status: 400 });
  }

  const repoRoot = path.join(getVaultPath(), "..");
  const pendingPath = path.join(repoRoot, "runtime", "pending-questions", `${msg_id}.json`);

  let pendingData: { reply_file?: string; from?: string };
  try {
    pendingData = JSON.parse(await fs.readFile(pendingPath, "utf-8")) as typeof pendingData;
  } catch {
    return NextResponse.json({ ok: false, error: "question not found or already answered" }, { status: 404 });
  }

  const replyFile = pendingData.reply_file;
  if (!replyFile) {
    return NextResponse.json({ ok: false, error: "no reply_file in pending question" }, { status: 500 });
  }

  // Write the reply.
  await fs.mkdir(path.dirname(replyFile), { recursive: true });
  await fs.writeFile(replyFile, text.trim(), "utf-8");

  // Remove the pending-questions entry.
  await fs.unlink(pendingPath).catch(() => {});

  // Drop this question from status.json's pending_questions list.
  try {
    const statusPath = path.join(repoRoot, "runtime", "status.json");
    const raw = await fs.readFile(statusPath, "utf-8");
    const data = JSON.parse(raw) as Record<string, unknown>;
    const current = (data.pending_questions ?? []) as Array<{ id?: string }>;
    data.pending_questions = current.filter((q) => q.id !== msg_id);
    const tmp = statusPath + ".tmp";
    await fs.writeFile(tmp, JSON.stringify(data, null, 2), "utf-8");
    await fs.rename(tmp, statusPath);
  } catch {
    // Best-effort; watcher will reconcile on next tick.
  }

  return NextResponse.json({ ok: true, from: pendingData.from ?? "agent" });
}
