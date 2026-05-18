import { VAULT_PATH } from "@/lib/vault/paths";
import { promises as fs } from "node:fs";
import { watch } from "node:fs";
import path from "node:path";

export const dynamic = "force-dynamic";
export const revalidate = 0;

/**
 * Server-Sent Events stream for JARVIS status. Watches
 * `<vault>/jarvis-voice/runtime/status.json` with fs.watch and pushes the
 * fresh JSON as an `event: status` message whenever the file changes.
 *
 * Why SSE instead of WebSockets: status is one-way (server → client),
 * connection is HTTP-friendly through any proxy, browser EventSource has
 * automatic reconnection. Polling at 1500ms shows ~750ms of visible lag;
 * SSE drops that to ~50ms (fs.watch debounce).
 *
 * Heartbeat every 15s keeps proxies/load-balancers from closing idle
 * connections.
 */
export async function GET(req: Request) {
  if (!VAULT_PATH) {
    return new Response(
      "data: " + JSON.stringify({ error: "VAULT_PATH not configured" }) + "\n\n",
      {
        status: 200,
        headers: SSE_HEADERS,
      },
    );
  }
  const statusFile = path.join(VAULT_PATH, "jarvis-voice", "runtime", "status.json");

  const stream = new ReadableStream({
    async start(controller) {
      const enc = new TextEncoder();
      let lastPayload = "";
      let alive = true;

      // Send a comment to open the stream + force flush immediately.
      controller.enqueue(enc.encode(": connected\n\n"));

      const send = (kind: "status" | "ping", data: string) => {
        if (!alive) return;
        try {
          controller.enqueue(
            enc.encode(`event: ${kind}\ndata: ${data}\n\n`),
          );
        } catch {
          alive = false;
        }
      };

      const pushIfChanged = async () => {
        try {
          const raw = await fs.readFile(statusFile, "utf-8");
          // status_bus.py writes with indent=2, so the file has embedded
          // newlines. SSE requires the `data:` value on a single line —
          // any subsequent unprefixed line is ignored by EventSource,
          // truncating the payload to just "{". Re-serialize compact.
          const payload = JSON.stringify(JSON.parse(raw));
          if (payload === lastPayload) return;
          lastPayload = payload;
          send("status", payload);
        } catch {
          // status.json missing or mid-write — ignore this tick, fs.watch
          // will fire again when the writer finishes os.replace().
        }
      };

      // Initial state
      await pushIfChanged();

      // File watcher — pushes within ~10ms of a write completing.
      // fs.watch fires multiple events per atomic-replace (the .json.tmp
      // → status.json rename triggers both "rename" and "change"). pushIfChanged
      // dedupes by comparing payload strings.
      let watcher: ReturnType<typeof watch> | null = null;
      try {
        watcher = watch(statusFile, { persistent: false }, () => {
          pushIfChanged().catch(() => {});
        });
      } catch {
        // File doesn't exist yet — fall back to slow polling so we pick
        // it up when jarvis-voice next writes.
      }

      // Slow poll as a belt-and-suspenders fallback when fs.watch misses
      // events (rare on Windows when notepad-style writers move-and-rename).
      const pollId = setInterval(() => {
        pushIfChanged().catch(() => {});
      }, 2000);

      // Heartbeat — keep idle connections alive.
      const pingId = setInterval(() => {
        send("ping", String(Date.now()));
      }, 15000);

      // Clean shutdown on client disconnect.
      const close = () => {
        if (!alive) return;
        alive = false;
        clearInterval(pollId);
        clearInterval(pingId);
        try { watcher?.close(); } catch { /* ignore */ }
        try { controller.close(); } catch { /* ignore */ }
      };
      req.signal.addEventListener("abort", close);
    },
  });

  return new Response(stream, { headers: SSE_HEADERS });
}

const SSE_HEADERS: HeadersInit = {
  "content-type": "text/event-stream; charset=utf-8",
  "cache-control": "no-cache, no-transform",
  "connection": "keep-alive",
  "x-accel-buffering": "no",
};
