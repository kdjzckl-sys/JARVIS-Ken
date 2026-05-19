"use client";

import { useEffect, useState } from "react";
import { AGENT_CODENAMES, type AgentCodename } from "@/config/agents";
import { useMode } from "../ModeProvider";
import { AgentStatusRing, type AgentState } from "./AgentStatusRing";
import { AgentStreams } from "./AgentStreams";
import { CentralOrb, type OrbMode } from "./CentralOrb";

interface AgentSnapshot {
  state: AgentState;
  last_run: string | null;
  last_brief: string | null;
  last_error: string | null;
}

interface Snapshot {
  online: boolean;
  main: string;
  last_wake: string | null;
  last_utterance: string | null;
  last_response: string | null;
  mic_amp: number;
  tts_amp: number;
  agents: Record<AgentCodename, AgentSnapshot>;
}

const RECONNECT_MS = 1500;

const FALLBACK: Snapshot = {
  online: false,
  main: "offline",
  last_wake: null,
  last_utterance: null,
  last_response: null,
  mic_amp: 0,
  tts_amp: 0,
  agents: {
    mercedes: { state: "idle", last_run: null, last_brief: null, last_error: null },
    aston:    { state: "idle", last_run: null, last_brief: null, last_error: null },
    bugatti:  { state: "idle", last_run: null, last_brief: null, last_error: null },
    ferrari:  { state: "idle", last_run: null, last_brief: null, last_error: null },
    bmw:      { state: "idle", last_run: null, last_brief: null, last_error: null },
  },
};

/**
 * Fetches /api/status/events (SSE) and renders the central orb + five
 * orbital agent rings + the inter-agent particle streams. Theater-only.
 *
 * State is encoded by motion (orb color/distort/speed, audio-reactive
 * amplitude, particle streams, glow). No "SPEAKING" / "IDLE" text label —
 * the visuals say what the system is doing.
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
      .then((data) => { if (!cancelled) setSnap(mergeWithFallback(data)); })
      .catch(() => { /* swallow */ });

    function connect() {
      if (cancelled) return;
      source = new EventSource("/api/status/events");
      source.addEventListener("status", (e: MessageEvent) => {
        try {
          const data = JSON.parse(e.data);
          if (!cancelled) setSnap(mergeWithFallback(data));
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

  const activeAgent = AGENT_CODENAMES.find((a) => snap.agents[a]?.state === "thinking");
  const orbMode = mapMainToOrbMode(snap.online ? snap.main : "offline");
  // Audio reactivity: only the channel matching the current main state drives
  // the orb. Listening uses mic, speaking uses tts; thinking/idle/offline
  // pass amplitude=0 so the orb breathes on its base config alone.
  const amplitude =
    orbMode === "listening" ? snap.mic_amp :
    orbMode === "speaking"  ? snap.tts_amp :
                              0;

  // Map snapshot agent states for AgentStreams. It only needs codename →
  // state, so flatten upfront to keep the canvas re-render path tight.
  const agentStates = AGENT_CODENAMES.map((code) => ({
    codename: code,
    state: snap.agents[code]?.state ?? "idle",
  }));

  return (
    <div
      aria-hidden
      className="pointer-events-none fixed inset-0 z-0 grid place-items-center overflow-hidden"
    >
      <CentralOrb mode={orbMode} amplitude={amplitude} />

      <AgentStreams agents={agentStates} />

      {AGENT_CODENAMES.map((code) => (
        <AgentStatusRing
          key={code}
          codename={code}
          state={snap.agents[code]?.state ?? "idle"}
          lastError={snap.agents[code]?.last_error ?? null}
          active={activeAgent === code}
        />
      ))}

      {/* No bottom-center main-state label. The orb's motion encodes state —
          color/distort/speed for the mode, amplitude for live audio. Adding
          a text label would re-introduce the seam this rewrite removed. */}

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

/** Soft merge so older status.json files without the new fields don't blank
 *  the orb. Defaults pulled from FALLBACK. */
function mergeWithFallback(data: Partial<Snapshot> | null | undefined): Snapshot {
  if (!data || typeof data !== "object") return FALLBACK;
  const incoming = data as Partial<Snapshot>;
  const agents = { ...FALLBACK.agents };
  if (incoming.agents) {
    for (const code of AGENT_CODENAMES) {
      const a = incoming.agents[code];
      if (a) {
        agents[code] = {
          state: a.state ?? "idle",
          last_run: a.last_run ?? null,
          last_brief: a.last_brief ?? null,
          last_error: a.last_error ?? null,
        };
      }
    }
  }
  return {
    online: incoming.online ?? FALLBACK.online,
    main: incoming.main ?? FALLBACK.main,
    last_wake: incoming.last_wake ?? null,
    last_utterance: incoming.last_utterance ?? null,
    last_response: incoming.last_response ?? null,
    mic_amp: typeof incoming.mic_amp === "number" ? incoming.mic_amp : 0,
    tts_amp: typeof incoming.tts_amp === "number" ? incoming.tts_amp : 0,
    agents,
  };
}
