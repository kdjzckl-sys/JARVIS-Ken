/**
 * GET /api/fed — the FOMC reaction-function engine's read on the next meeting.
 *
 * Thin cache in front of lib/fed.getFed(), which shells out to
 * `os/career/fomc/cli.py predict --json` and reads the backtest artifacts.
 *
 * Takes no input: the meeting is whatever is next on the scraped calendar, so
 * there is no injection surface and nothing user-controlled reaches the shell.
 *
 * Class C — no model call, no spend.
 */
import { NextResponse } from "next/server";
import { getFed } from "@/lib/fed";

export const dynamic = "force-dynamic";

// The prediction is deterministic given the cached FRED series, and those
// refresh at most daily. Recomputing would spawn Python on every poll.
const TTL_MS = 10 * 60_000;
let cache: { at: number; body: unknown } | null = null;
let inflight: Promise<unknown> | null = null;

export async function GET() {
  if (cache && Date.now() - cache.at < TTL_MS) {
    return NextResponse.json(cache.body);
  }
  if (!inflight) {
    inflight = (async () => {
      try {
        const body = await getFed();
        cache = { at: Date.now(), body };
        return body;
      } finally {
        inflight = null;
      }
    })();
  }
  return NextResponse.json(await inflight);
}
