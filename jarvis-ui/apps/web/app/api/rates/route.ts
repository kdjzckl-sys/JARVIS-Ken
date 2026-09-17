/**
 * GET /api/rates[?client=<slug>] — the Rate Exposure Diagnostic.
 *
 * Thin cache over lib/rates.getDiagnostic(), which shells out to
 * `os/auctus/rates/diagnostic.py --json`. Class C compute, Class A data.
 *
 * Without ?client it returns the SYNTHETIC rehearsal book, which carries its
 * own banner in the payload. The banner is never stripped here — a synthetic
 * artefact that loses its banner on the way to a screen is exactly the failure
 * the Tempo rule exists to prevent.
 */
import { NextResponse } from "next/server";
import { getDiagnostic } from "@/lib/rates";

export const dynamic = "force-dynamic";

// The engine spawns Python and reads a 83KB backtest artifact; the underlying
// data moves at most daily.
const TTL_MS = 5 * 60_000;
const cache = new Map<string, { at: number; body: unknown }>();

export async function GET(req: Request) {
  const client = new URL(req.url).searchParams.get("client") ?? "__demo";
  const hit = cache.get(client);
  if (hit && Date.now() - hit.at < TTL_MS) {
    return NextResponse.json(hit.body);
  }
  try {
    const body = await getDiagnostic(client === "__demo" ? undefined : client);
    cache.set(client, { at: Date.now(), body });
    return NextResponse.json(body);
  } catch (err) {
    return NextResponse.json(
      { error: err instanceof Error ? err.message : "diagnostic failed" },
      { status: 500 },
    );
  }
}
