import { NextResponse } from "next/server";
import { stat } from "node:fs/promises";
import path from "node:path";
import { readVaultMarkdown, getVaultPath } from "@/lib/vault";

export const dynamic = "force-dynamic";

/**
 * GET /api/markets/commentary — Kenny's latest terminal read.
 *
 * Kenny (the autonomous markets pass — see bin/agents/prompts/kenny-markets.md)
 * overwrites this file each run with the current "so what" on the tape. We read
 * the single stable latest-path through the sandboxed vault reader (traversal /
 * non-markdown rejected); the client renders it via renderMarkdownSafe, so no
 * raw HTML reaches the DOM. No user input on this path — the path is fixed.
 */
const COMMENTARY_PATH = "areas/personal/kenny/commentary.md";

export async function GET() {
  const raw = await readVaultMarkdown(COMMENTARY_PATH);

  // When Kenny actually WROTE this read — not when it was served. `asOf: now`
  // was meaningless: the panel repainted every 60s and the timestamp moved with
  // it, so a read written at 10:20 looked current at 13:00. Kenny only runs six
  // times a day (and the 25m result cache in bin/agents/registry.ps1 can defer a
  // replay on top of that), so the file is routinely hours old. The panel needs
  // the real write time to say so honestly.
  //
  // COMMENTARY_PATH is a fixed constant, never user input, so this stat cannot
  // be steered — but it still resolves under the vault root, same as the reader.
  let writtenAt: string | null = null;
  try {
    const abs = path.resolve(getVaultPath(), COMMENTARY_PATH);
    writtenAt = (await stat(abs)).mtime.toISOString();
  } catch {
    // Missing/unreadable file — `raw` is already null in that case and the panel
    // degrades to its empty state. Never fail the request over a timestamp.
  }

  return NextResponse.json({ raw, path: COMMENTARY_PATH, writtenAt });
}
