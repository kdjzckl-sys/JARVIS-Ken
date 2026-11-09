import { NextResponse } from "next/server";
import { readVaultMarkdown } from "@/lib/vault";

export const dynamic = "force-dynamic";

/**
 * GET /api/markets/desks — the S&T desk pulse: all ten desks off the day's
 * tape, the street's desk moves, and the 22-bank board, written for coffee
 * chats.
 *
 * Kenny's desk pass (bin/agents/prompts/kenny-desks.md, Sun-Thu ~19:00 ET)
 * writes the cards; os/career/desk-pulse/desk_pulse.py `build` assembles this
 * one file. Same shape and trust model as /api/markets/podcast: one fixed vault
 * path, read through the sandboxed markdown reader (traversal / non-markdown
 * rejected), rendered client-side by renderMarkdownSafe. No user input on this path.
 */
const DESKS_PATH = "areas/personal/kenny/desk-brief.md";

export async function GET() {
  const raw = await readVaultMarkdown(DESKS_PATH);
  return NextResponse.json({ raw, path: DESKS_PATH, asOf: new Date().toISOString() });
}
