"use client";

import { useEffect, useState } from "react";
import { type AgentCodename } from "@/config/agents";

export type AgentLiveState =
  | { kind: "idle" }
  | { kind: "dispatched"; correlationId: string; task: string; since: number }
  | { kind: "error"; correlationId: string; message: string; flashedAt: number };

export type AgentLiveMap = Record<AgentCodename, AgentLiveState>;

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
  correlationId?: string;
  task?: string;
  error?: string;
  ts?: number;
}

/**
 * Subscribe to the event bus on ws://localhost:8300. Tracks per-agent live
 * state derived from agent.dispatched / agent.complete / agent.error.
 *
 * Reconnects with a short backoff if the bus drops. Safe to leave mounted
 * even when the bus is offline — state stays idle until events arrive.
 */
export function useAgentEvents(): {
  agents: AgentLiveMap;
  busConnected: boolean;
} {
  const [agents, setAgents] = useState<AgentLiveMap>(INITIAL);
  const [busConnected, setBusConnected] = useState(false);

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

        if (parsed.type === "agent.dispatched") {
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
          setAgents((m) => ({ ...m, [agent]: { kind: "idle" } }));
        } else if (parsed.type === "agent.error") {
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

  return { agents, busConnected };
}
