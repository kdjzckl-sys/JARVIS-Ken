import { NextResponse } from "next/server";
import { readVaultMarkdown } from "@/lib/vault";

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
  return NextResponse.json({ raw, path: COMMENTARY_PATH, asOf: new Date().toISOString() });
}
