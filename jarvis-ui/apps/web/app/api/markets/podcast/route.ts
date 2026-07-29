import { NextResponse } from "next/server";
import { readVaultMarkdown } from "@/lib/vault";

export const dynamic = "force-dynamic";

/**
 * GET /api/markets/podcast — Kenny's read on The Breakdown (Blockworks).
 *
 * Kenny pulls the show's latest episodes through the Spotify MCP on his
 * podcast pass (see bin/agents/prompts/kenny-podcast.md) and overwrites this
 * file with the market-relevant synthesis. Same shape and same trust model as
 * /api/markets/commentary: one fixed vault path, read through the sandboxed
 * markdown reader (traversal / non-markdown rejected), rendered client-side by
 * renderMarkdownSafe so no raw HTML reaches the DOM. No user input on this path.
 *
 * The terminal never calls Spotify itself — the MCP is an interactive-session
 * connector, so the durable file is what keeps the panel alive between passes.
 */
const PODCAST_PATH = "areas/personal/kenny/podcast-brief.md";

export async function GET() {
  const raw = await readVaultMarkdown(PODCAST_PATH);
  return NextResponse.json({ raw, path: PODCAST_PATH, asOf: new Date().toISOString() });
}
