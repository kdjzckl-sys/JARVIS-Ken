import { NextResponse } from "next/server";
import { requireCockpitRequest } from "@/lib/cockpitGuard";

export const dynamic = "force-dynamic";

/**
 * Two-way "talk to JARVIS" — the cockpit command box POSTs { text } here and
 * this route proxies it, SERVER-SIDE, to the jarvis-voice HTTP channel on
 * localhost (default :8765), then returns the orchestrator's reply.
 *
 * Why a server-side proxy: the daemon channel binds 127.0.0.1 only and is never
 * exposed to the network. The browser (including a phone over Tailscale) only
 * ever talks to this same-origin route on :3001; Next reaches the daemon on the
 * box. The bearer token is read from server env and added here, so it never
 * ships to the browser bundle.
 */
const CHANNEL_URL = process.env.JARVIS_HTTP_URL || "http://127.0.0.1:8765";
const TOKEN = process.env.JARVIS_HTTP_TOKEN || "";
// JARVIS_COCKPIT_ORIGIN is still honoured — it is now read by the shared guard
// in lib/cockpitGuard.ts rather than duplicated here.

// Orchestrator intents are usually fast, but a synchronous self-answer/recall
// can take a few seconds. Cap so a hung daemon can't hold the request open.
const TIMEOUT_MS = 120_000;

interface HandleBody {
  text?: string;
}

export async function POST(req: Request) {
  // CSRF defense. This route holds the daemon token server-side and triggers
  // shell-gated/vault side effects, so a hostile page the phone visits must not
  // be able to drive it. [Ultron audit P1-1, 2026-06-22]
  //
  // Now delegates to the shared guard instead of an inline copy. The inline
  // version's Origin layer failed OPEN twice over — it skipped the check when
  // JARVIS_COCKPIT_ORIGIN was unset AND when the request carried no Origin at
  // all — leaving the custom header carrying the entire defense on the
  // highest-authority route in the cockpit. requireCockpitRequest keeps the same
  // load-bearing header check and makes the Origin layer fail CLOSED, matching
  // every other state-changing route. Safe here: the only caller is CommandBox,
  // a browser component, and browsers attach Origin to every non-GET request.
  const blocked = requireCockpitRequest(req);
  if (blocked) return blocked;

  let body: HandleBody;
  try {
    body = (await req.json()) as HandleBody;
  } catch {
    return NextResponse.json({ ok: false, error: "invalid JSON body" }, { status: 400 });
  }

  const text = body.text?.trim();
  if (!text) {
    return NextResponse.json({ ok: false, error: "text is required" }, { status: 400 });
  }

  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), TIMEOUT_MS);
  try {
    const headers: Record<string, string> = { "content-type": "application/json" };
    if (TOKEN) headers["Authorization"] = `Bearer ${TOKEN}`;

    const r = await fetch(`${CHANNEL_URL}/handle`, {
      method: "POST",
      headers,
      body: JSON.stringify({ text }),
      signal: controller.signal,
    });
    const data = (await r.json().catch(() => ({}))) as Record<string, unknown>;
    if (!r.ok) {
      const detail =
        typeof data.error === "string" ? data.error : `daemon returned HTTP ${r.status}`;
      return NextResponse.json({ ok: false, error: detail }, { status: 502 });
    }
    return NextResponse.json(data);
  } catch (err) {
    const aborted = err instanceof Error && err.name === "AbortError";
    // Keep internal topology (the loopback URL, run-state hints) out of the
    // client response; log the detail server-side only. [Ultron audit P2-4]
    console.error(
      `[api/handle] daemon call failed (${CHANNEL_URL}):`,
      aborted ? "timeout" : err instanceof Error ? err.message : String(err),
    );
    return NextResponse.json(
      {
        ok: false,
        error: aborted
          ? "JARVIS took too long to answer (timed out)."
          : "JARVIS is unavailable right now.",
      },
      { status: 502 },
    );
  } finally {
    clearTimeout(timer);
  }
}
