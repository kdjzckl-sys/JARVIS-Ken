"use client";

import { useEffect, useState } from "react";
import { useMode } from "../ModeProvider";
import { AgentStatusRing, type AgentCodename, type AgentState } from "./AgentStatusRing";
import { CentralOrb, type OrbMode } from "./CentralOrb";

interface AgentSnapshot {
  state: AgentState;
  last_run: string | null;
  last_brief: string | null;
}

interface Snapshot {
  online: boolean;
  main: string;
  last_wake: string | null;
  last_utterance: string | null;
  last_response: string | null;
  agents: Record<AgentCodename, AgentSnapshot>;
}

const AGENTS: AgentCodename[] = ["mercedes", "aston", "bugatti", "ferrari", "bmw"];
const RECONNECT_MS = 1500;

const FALLBACK: Snapshot = {
  online: false,
  main: "offline",
  last_wake: null,
  last_utterance: null,
  last_response: null,
  agents: {
    mercedes: { state: "idle", last_run: null, last_brief: null },
    aston:    { state: "idle", last_run: null, last_brief: null },
    bugatti:  { state: "idle", last_run: null, last_brief: null },
    ferrari:  { state: "idle", last_run: null, last_brief: null },
    bmw:      { state: "idle", last_run: null, last_brief: null },
  },
};

/**
 * Fetches /api/status every 1.5s and renders four quadrant rings + a
 * small "active agent" / main-state indicator. Theater-only.
 */
export function AgentStatusOverlay() {
  const { mode } = useMode();
  const [snap, setSnap] = useState<Snapshot>(FALLBACK);

  useEffect(() => {
    if (mode !== "theater") return;
    let cancelled = false;
    let source: EventSource | null = null;
    let reconnectTimer: number | null = null;

    // Initial state pull — gives us something to render before the first
    // SSE event arrives. After this we rely on the stream.
    fetch("/api/status", { cache: "no-store" })
      .then((r) => r.json())
      .then((data) => { if (!cancelled) setSnap(data as Snapshot); })
      .catch(() => { /* swallow */ });

    function connect() {
      if (cancelled) return;
      source = new EventSource("/api/status/events");
      source.addEventListener("status", (e: MessageEvent) => {
        try {
          const data = JSON.parse(e.data) as Snapshot;
          if (!cancelled) setSnap(data);
        } catch {
          /* ignore malformed payload */
        }
      });
      source.addEventListener("error", () => {
        // EventSource auto-reconnects but Next.js dev server restarts kill
        // the stream silently — fall back to manual reconnect-after-delay.
        try { source?.close(); } catch { /* ignore */ }
        source = null;
        if (!cancelled) {
          reconnectTimer = window.setTimeout(connect, RECONNECT_MS);
        }
      });
    }
    connect();

    return () => {
      cancelled = true;
      if (reconnectTimer !== null) window.clearTimeout(reconnectTimer);
      try { source?.close(); } catch { /* ignore */ }
    };
  }, [mode]);

  if (mode !== "theater") return null;

  const activeAgent = AGENTS.find((a) => snap.agents[a]?.state === "thinking");
  const orbMode = mapMainToOrbMode(snap.online ? snap.main : "offline");

  return (
    <div
      aria-hidden
      className="pointer-events-none fixed inset-0 z-0 grid place-items-center overflow-hidden"
    >
      <CentralOrb mode={orbMode} />

      {AGENTS.map((code) => (
        <AgentStatusRing
          key={code}
          codename={code}
          state={snap.agents[code]?.state ?? "idle"}
          active={activeAgent === code}
        />
      ))}

      {/* Main-state label below the reactor */}
      <div
        className="absolute bottom-[14vmin] flex flex-col items-center gap-1 text-[10.5px] tracking-[0.22em] uppercase"
        style={{ color: "rgba(116, 230, 251, 0.78)" }}
      >
        <span>{snap.online ? snap.main : "offline"}</span>
        {snap.last_utterance ? (
          <span
            className="max-w-[60vmin] truncate font-normal normal-case tracking-normal"
            style={{ color: "rgba(116, 230, 251, 0.5)" }}
          >
            &ldquo;{snap.last_utterance}&rdquo;
          </span>
        ) : null}
      </div>
    </div>
  );
}

/**
 * Map the Python status_bus `main` field onto the orb's visual mode set.
 * Unknown states fall back to "idle" so a future state name doesn't blank
 * the orb.
 */
function mapMainToOrbMode(main: string): OrbMode {
  switch (main) {
    case "listening":
      return "listening";
    case "thinking":
      return "thinking";
    case "speaking":
      return "speaking";
    case "offline":
      return "offline";
    default:
      return "idle";
  }
}
