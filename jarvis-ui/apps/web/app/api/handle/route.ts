import { NextResponse } from "next/server";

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
// Optional: the exact cockpit origin (e.g. https://desktop-xxxx.tailnet.ts.net).
// When set, requests carrying a different Origin are rejected.
const ALLOWED_ORIGIN = process.env.JARVIS_COCKPIT_ORIGIN || "";

// Orchestrator intents are usually fast, but a synchronous self-answer/recall
// can take a few seconds. Cap so a hung daemon can't hold the request open.
const TIMEOUT_MS = 120_000;

interface HandleBody {
  text?: string;
}

export async function POST(req: Request) {
  // CSRF defense. This route holds the daemon token server-side and triggers
  // shell-gated/vault side effects, so a hostile page the phone visits must not
  // be able to drive it. Require a non-simple custom header (forces a CORS
  // preflight that a cross-origin caller can't satisfy without our CORS
  // headers, which we never send), and reject a mismatched Origin when one is
  // configured. [Ultron audit P1-1, 2026-06-22]
  if (req.headers.get("x-jarvis-cockpit") !== "1") {
    return NextResponse.json({ ok: false, error: "forbidden" }, { status: 403 });
  }
  const origin = req.headers.get("origin");
  if (ALLOWED_ORIGIN && origin && origin !== ALLOWED_ORIGIN) {
    return NextResponse.json({ ok: false, error: "forbidden" }, { status: 403 });
  }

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
