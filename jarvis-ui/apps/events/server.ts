/**
 * JARVIS event bus.
 *
 * Plain HTTP + WebSocket server on port 8300. Two endpoints:
 *
 *   POST  http://localhost:8300/emit       — accepts a JarvisEvent JSON body,
 *                                            broadcasts to every connected WS
 *                                            client. Used by dispatch_agent
 *                                            and by agent runners reporting
 *                                            progress.
 *
 *   GET   http://localhost:8300/healthz    — { ok: true, clients: N }
 *
 *   WS    ws://localhost:8300              — push channel; clients receive
 *                                            every JarvisEvent as JSON text.
 *
 * No auth — local-only. Bind to 127.0.0.1 explicitly so it isn't reachable
 * from the network.
 */
import { createServer, type IncomingMessage, type ServerResponse } from "node:http";
import { WebSocketServer, WebSocket } from "ws";
import type { JarvisEvent } from "./types.ts";

const PORT = Number(process.env.PORT) || 8300;
const HOST = "127.0.0.1";

function isJarvisEvent(x: unknown): x is JarvisEvent {
  if (!x || typeof x !== "object") return false;
  const o = x as Record<string, unknown>;
  if (typeof o.type !== "string") return false;
  if (typeof o.agent !== "string") return false;
  if (typeof o.ts !== "number") return false;
  // correlationId is required for the per-agent lifecycle events but NOT for
  // agent.handoff (the orchestrator emits handoffs outside a dispatch id).
  switch (o.type) {
    case "agent.dispatched":
      return typeof o.correlationId === "string" && typeof o.task === "string";
    case "agent.complete":
      return typeof o.correlationId === "string";
    case "agent.error":
      return typeof o.correlationId === "string" && typeof o.error === "string";
    case "agent.handoff":
      // from-agent handed task to the target agent (o.agent), routed via JARVIS.
      return typeof o.from === "string" && typeof o.task === "string";
    case "agent.escalate":
      return (
        typeof o.from === "string" &&
        typeof (o as Record<string, unknown>).severity === "string" &&
        typeof (o as Record<string, unknown>).surface === "string" &&
        typeof (o as Record<string, unknown>).headline === "string"
      );
    default:
      return false;
  }
}

const http = createServer(async (req: IncomingMessage, res: ServerResponse) => {
  // Lightweight CORS — Next dev runs on a different origin (3001) and may
  // hit this server from the browser via fetch.
  res.setHeader("Access-Control-Allow-Origin", "*");
  res.setHeader("Access-Control-Allow-Methods", "POST, GET, OPTIONS");
  res.setHeader("Access-Control-Allow-Headers", "Content-Type");

  if (req.method === "OPTIONS") {
    res.writeHead(204);
    res.end();
    return;
  }

  if (req.method === "GET" && req.url === "/healthz") {
    res.writeHead(200, { "Content-Type": "application/json" });
    res.end(JSON.stringify({ ok: true, clients: wss.clients.size }));
    return;
  }

  if (req.method === "POST" && req.url === "/emit") {
    const chunks: Buffer[] = [];
    for await (const c of req) chunks.push(c as Buffer);
    let payload: unknown;
    try {
      payload = JSON.parse(Buffer.concat(chunks).toString("utf8"));
    } catch {
      res.writeHead(400, { "Content-Type": "application/json" });
      res.end(JSON.stringify({ ok: false, error: "invalid JSON" }));
      return;
    }
    if (!isJarvisEvent(payload)) {
      res.writeHead(400, { "Content-Type": "application/json" });
      res.end(JSON.stringify({ ok: false, error: "invalid event shape" }));
      return;
    }
    broadcast(payload);
    res.writeHead(200, { "Content-Type": "application/json" });
    res.end(JSON.stringify({ ok: true, clients: wss.clients.size }));
    return;
  }

  res.writeHead(404);
  res.end("not found");
});

const wss = new WebSocketServer({ server: http });

function broadcast(ev: JarvisEvent) {
  const json = JSON.stringify(ev);
  for (const client of wss.clients) {
    if (client.readyState === WebSocket.OPEN) {
      client.send(json);
    }
  }
}

wss.on("connection", (ws) => {
  // Optional: send a hello so the client knows it connected before the
  // first real event.
  ws.send(JSON.stringify({ type: "hello", ts: Date.now() }));
});

http.listen(PORT, HOST, () => {
  console.log(`[events] listening on http://${HOST}:${PORT}`);
});
