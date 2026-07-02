import { NextResponse } from "next/server";
import { getVaultPath } from "@/lib/vault";
import { requireCockpitRequest } from "@/lib/cockpitGuard";
import fs from "node:fs/promises";
import path from "node:path";

export const dynamic = "force-dynamic";

/**
 * POST { msg_id: string, text: string }
 *
 * Routes Kenneth's reply to a pending agent question:
 * 1. Read runtime/pending-questions/<msg_id>.json to find the reply_file path.
 * 2. Write the reply text to that file.
 * 3. Delete the pending-questions entry — this is the single source of truth.
 *    The jarvis-voice AgentBusWatcher reconciles status.json from the
 *    pending-questions/ directory every ~4s, dropping the card. status.json is
 *    written exclusively by Python's StatusBus, so this route must NOT touch it
 *    (Python would clobber any edit on its next flush).
 */
export async function POST(req: Request) {
  // CSRF: writes Kenneth's reply to a runtime file + clears the pending question.
  // [Ultron audit] Guard before any filesystem side effect.
  const blocked = requireCockpitRequest(req);
  if (blocked) return blocked;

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

  // getVaultPath() is the repo root; the bus watcher keeps pending-questions
  // under repo-root/runtime (NOT jarvis-voice/runtime, which is the StatusBus).
  const pendingPath = path.join(getVaultPath(), "runtime", "pending-questions", `${msg_id}.json`);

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

  // Path-traversal guard. reply_file originates in a bus message and is
  // attacker-influenceable; without containment a crafted agent.question could
  // point it anywhere and this write becomes an arbitrary-file write of
  // Kenneth's answer text. Confine it to runtime/agent-replies/.
  const repliesBase = path.resolve(getVaultPath(), "runtime", "agent-replies");
  const resolved = path.resolve(replyFile);
  if (resolved !== repliesBase && !resolved.startsWith(repliesBase + path.sep)) {
    return NextResponse.json(
      { ok: false, error: "reply_file outside allowed directory" },
      { status: 400 },
    );
  }

  // Write the reply.
  await fs.mkdir(path.dirname(resolved), { recursive: true });
  await fs.writeFile(resolved, text.trim(), "utf-8");

  // Remove the pending-questions entry. The watcher reconciles status.json
  // from this directory on its next tick (~4s), which clears the dashboard
  // card. The client also removes it optimistically so there's no visible lag.
  await fs.unlink(pendingPath).catch(() => {});

  return NextResponse.json({ ok: true, from: pendingData.from ?? "agent" });
}
