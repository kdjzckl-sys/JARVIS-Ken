"use client";

import { useEffect, useRef, useState } from "react";
import { type AgentCodename } from "@/config/agents";

export type AgentLiveState =
  | { kind: "idle" }
  | { kind: "dispatched"; correlationId: string; task: string; since: number }
  | { kind: "error"; correlationId: string; message: string; flashedAt: number };

export type AgentLiveMap = Record<AgentCodename, AgentLiveState>;

/** One row in the rolling comms log the feed renders. */
export interface CommsLogEntry {
  id: string;
  ts: number;
  kind: "dispatched" | "handoff" | "complete" | "error" | "expired";
  agent: AgentCodename; // subject / target
  from?: AgentCodename; // handoff source
  task?: string;
  error?: string;
}

/** A transient agent->JARVIS->agent routing signal the orb animates. Its
 * identity (id) changes on every handoff so the scene can react via effect. */
export interface HandoffPing {
  id: string;
  from: AgentCodename;
  to: AgentCodename;
  task: string;
  ts: number;
}

const LOG_CAP = 60;

/**
 * A `dispatched` agent is cleared by agent.complete / agent.error — but not
 * every dispatch path emits one. `/api/dispatch` (the cockpit prompt box)
 * announces the dispatch on the bus and returns WITHOUT running the agent, so
 * nothing downstream ever completes it. With no ceiling the agent stays lit
 * forever and the central orb keeps wearing that agent's palette until the tab
 * reloads — the orb reporting fleet activity that ended, or never started.
 *
 * So dispatched state expires on its own. 10 minutes sits above the longest
 * real agent run and well below "I left the tab open".
 */
const DISPATCH_TTL_MS = 10 * 60 * 1000;
const DISPATCH_SWEEP_MS = 15_000;

const INITIAL: AgentLiveMap = {
  mercedes: { kind: "idle" },
  bmw: { kind: "idle" },
  aston: { kind: "idle" },
  bugatti: { kind: "idle" },
  ferrari: { kind: "idle" },
  midas: { kind: "idle" },
  pagani: { kind: "idle" },
  extro: { kind: "idle" },
  ford: { kind: "idle" },
  kenny: { kind: "idle" },
  nissan: { kind: "idle" },
  ultron: { kind: "idle" },
  vision: { kind: "idle" },
  structuro: { kind: "idle" },
  bolt: { kind: "idle" },
  lambo: { kind: "idle" },
};

interface RawEvent {
  type: string;
  agent?: AgentCodename;
  from?: AgentCodename;
  correlationId?: string;
  task?: string;
  error?: string;
  ts?: number;
}

/**
 * Subscribe to the event bus on ws://localhost:8300. Tracks per-agent live
 * state derived from agent.dispatched / agent.complete / agent.error, plus a
 * local expiry for dispatches that never report back (DISPATCH_TTL_MS).
 *
 * Reconnects with a short backoff if the bus drops. Safe to leave mounted
 * even when the bus is offline — state stays idle until events arrive.
 */
export function useAgentEvents(): {
  agents: AgentLiveMap;
  busConnected: boolean;
  log: CommsLogEntry[];
  lastHandoff: HandoffPing | null;
} {
  const [agents, setAgents] = useState<AgentLiveMap>(INITIAL);
  const [busConnected, setBusConnected] = useState(false);
  const [log, setLog] = useState<CommsLogEntry[]>([]);
  const [lastHandoff, setLastHandoff] = useState<HandoffPing | null>(null);
  const seq = useRef(0);

  // Mirror of `agents` so the sweep below can read current state without
  // re-creating its interval on every event.
  const agentsRef = useRef(agents);
  agentsRef.current = agents;

  // Expire stale `dispatched` state (see DISPATCH_TTL_MS). Independent of the
  // bus connection: a dispatch orphaned by a dropped bus is exactly the case
  // this exists to clear.
  useEffect(() => {
    const sweep = window.setInterval(() => {
      const now = Date.now();
      const stale = (Object.keys(agentsRef.current) as AgentCodename[]).filter(
        (code) => {
          const s = agentsRef.current[code];
          return s.kind === "dispatched" && now - s.since > DISPATCH_TTL_MS;
        },
      );
      if (stale.length === 0) return;

      setAgents((m) => {
        const next = { ...m };
        for (const code of stale) {
          // Re-check against the live map: a fresh dispatch for the same agent
          // may have landed since the ref was read.
          const s = m[code];
          if (s.kind === "dispatched" && now - s.since > DISPATCH_TTL_MS) {
            next[code] = { kind: "idle" };
          }
        }
        return next;
      });

      setLog((l) => {
        const rows: CommsLogEntry[] = stale.map((code) => ({
          id: `expired:${now}:${code}:${seq.current++}`,
          ts: now,
          kind: "expired" as const,
          agent: code,
        }));
        const next = [...l, ...rows];
        return next.length > LOG_CAP ? next.slice(next.length - LOG_CAP) : next;
      });
    }, DISPATCH_SWEEP_MS);
    return () => window.clearInterval(sweep);
  }, []);

  useEffect(() => {
    const url = process.env.NEXT_PUBLIC_EVENT_BUS_URL || "ws://localhost:8300";
    let ws: WebSocket | null = null;
    let timer: number | null = null;
    let cancelled = false;
    let backoffMs = 1000;

    const connect = () => {
      if (cancelled) return;
      try {
        ws = new WebSocket(url);
      } catch {
        scheduleReconnect();
        return;
      }
      ws.addEventListener("open", () => {
        if (cancelled) return;
        setBusConnected(true);
        backoffMs = 1000;
      });
      ws.addEventListener("close", () => {
        if (cancelled) return;
        setBusConnected(false);
        scheduleReconnect();
      });
      ws.addEventListener("error", () => {
        // close handler does the work.
      });
      ws.addEventListener("message", (evt) => {
        if (cancelled) return;
        let parsed: RawEvent | null = null;
        try {
          parsed = JSON.parse(typeof evt.data === "string" ? evt.data : "");
        } catch {
          return;
        }
        if (!parsed) return;
        if (!parsed.agent) return; // hello frame or unrelated
        const agent = parsed.agent;
        const ts = parsed.ts ?? Date.now();
        const mkId = () => `${parsed!.type}:${ts}:${agent}:${seq.current++}`;
        const pushLog = (entry: CommsLogEntry) =>
          setLog((l) => {
            const next = [...l, entry];
            return next.length > LOG_CAP ? next.slice(next.length - LOG_CAP) : next;
          });

        if (parsed.type === "agent.handoff") {
          // Agent-to-agent message, routed via JARVIS. Doesn't change the
          // target's energy here — the target's own agent.dispatched (which
          // follows) flips it to working. We record the routed edge + log row.
          if (!parsed.from) return;
          const ping: HandoffPing = {
            id: mkId(),
            from: parsed.from,
            to: agent,
            task: parsed.task ?? "",
            ts,
          };
          pushLog({
            id: ping.id,
            ts,
            kind: "handoff",
            agent,
            from: parsed.from,
            task: parsed.task ?? "",
          });
          setLastHandoff(ping);
          return;
        }

        if (parsed.type === "agent.dispatched") {
          pushLog({ id: mkId(), ts, kind: "dispatched", agent, task: parsed.task ?? "" });
          setAgents((m) => ({
            ...m,
            [agent]: {
              kind: "dispatched",
              correlationId: parsed!.correlationId ?? "",
              task: parsed!.task ?? "",
              since: ts,
            },
          }));
        } else if (parsed.type === "agent.complete") {
          pushLog({ id: mkId(), ts, kind: "complete", agent });
          setAgents((m) => ({ ...m, [agent]: { kind: "idle" } }));
        } else if (parsed.type === "agent.error") {
          pushLog({ id: mkId(), ts, kind: "error", agent, error: parsed.error ?? "error" });
          setAgents((m) => ({
            ...m,
            [agent]: {
              kind: "error",
              correlationId: parsed!.correlationId ?? "",
              message: parsed!.error ?? "error",
              flashedAt: ts,
            },
          }));
          // Auto-clear errors after 3s — matches the spec's "flash + brief
          // error label, then fade out."
          window.setTimeout(() => {
            setAgents((m) =>
              m[agent].kind === "error" &&
              (m[agent] as { flashedAt: number }).flashedAt === ts
                ? { ...m, [agent]: { kind: "idle" } }
                : m,
            );
          }, 3000);
        }
      });
    };

    const scheduleReconnect = () => {
      if (cancelled) return;
      timer = window.setTimeout(() => {
        backoffMs = Math.min(backoffMs * 1.5, 5000);
        connect();
      }, backoffMs);
    };

    connect();

    return () => {
      cancelled = true;
      if (timer !== null) window.clearTimeout(timer);
      if (ws) ws.close();
    };
  }, []);

  return { agents, busConnected, log, lastHandoff };
}
