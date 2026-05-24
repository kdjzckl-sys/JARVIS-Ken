"use client";

import { useEffect, useState } from "react";
import {
  AGENT_CODENAMES,
  AGENTS,
  agentOffsetVmin,
  type AgentCodename,
} from "@/config/agents";
import { useAgentEvents, type AgentLiveState } from "@/hooks/useAgentEvents";

const RADIUS_VMIN = 28;
const SIZE_VMIN = 7;

/**
 * Five satellite spheres around the central orb. Hidden by default
 * (opacity 0, scale 0.85). On agent.dispatched the corresponding sphere
 * fades in + pulses; on agent.complete or agent.error it fades back out.
 *
 * Brand colors come from @/config/agents — Mercedes + BMW use the `glow`
 * override since their bodies are too dark to register on the HUD.
 *
 * Pure CSS animations driven by data attributes. No canvas, no Three.js.
 */
export function OrbitalAgents() {
  const { agents } = useAgentEvents();

  return (
    <div className="pointer-events-none absolute inset-0 grid place-items-center">
      {/* Neural-network links from the central orb out to each agent. Rendered
          first so they sit BEHIND the orb (which is a later sibling in the DOM)
          and the satellites. Faint when idle; bright + firing when working. */}
      {AGENT_CODENAMES.map((codename) => (
        <AgentLink
          key={`link-${codename}`}
          codename={codename}
          state={agents[codename]}
        />
      ))}
      {AGENT_CODENAMES.map((codename) => (
        <AgentSatellite
          key={codename}
          codename={codename}
          state={agents[codename]}
        />
      ))}
    </div>
  );
}

function AgentLink({
  codename,
  state,
}: {
  codename: AgentCodename;
  state: AgentLiveState;
}) {
  const def = AGENTS[codename];
  const color = def.glow ?? def.color;
  const active = state.kind === "dispatched";
  return (
    <div
      className="agent-link"
      data-active={active ? "true" : "false"}
      style={
        {
          ["--link-color"]: color,
          ["--link-len"]: `${RADIUS_VMIN}vmin`,
          transform: `rotate(${def.positionDeg}deg)`,
        } as React.CSSProperties
      }
    >
      <span className="agent-link-pulse" />
    </div>
  );
}

function AgentSatellite({
  codename,
  state,
}: {
  codename: AgentCodename;
  state: AgentLiveState;
}) {
  const def = AGENTS[codename];
  const { x, y } = agentOffsetVmin(codename, RADIUS_VMIN);
  const color = def.glow ?? def.color;

  // Brief "complete flash" — when state transitions from dispatched → idle
  // we want a 200ms bright flash before the fade. Track previous state.
  const [flashing, setFlashing] = useState(false);
  const prevKind = usePrevious(state.kind);
  useEffect(() => {
    if (prevKind === "dispatched" && state.kind === "idle") {
      setFlashing(true);
      const t = window.setTimeout(() => setFlashing(false), 220);
      return () => window.clearTimeout(t);
    }
  }, [prevKind, state.kind]);

  const visualState: "idle" | "dispatched" | "flash" | "error" = flashing
    ? "flash"
    : state.kind === "dispatched"
      ? "dispatched"
      : state.kind === "error"
        ? "error"
        : "idle";

  return (
    <div
      className="absolute"
      style={{
        transform: `translate(${x}vmin, ${y}vmin)`,
        height: `${SIZE_VMIN}vmin`,
        width: `${SIZE_VMIN}vmin`,
      }}
    >
      <div
        className="agent-sat"
        data-state={visualState}
        style={
          {
            ["--agent-color"]: color,
            ["--agent-body"]: def.color,
            ["--agent-outline"]: def.outline ?? color,
          } as React.CSSProperties
        }
      >
        <span className="agent-sat-body" />
        <span className="agent-sat-outline" />
        <span className="agent-sat-label">{def.label}</span>
        {state.kind === "error" ? (
          <span className="agent-sat-error">{state.message}</span>
        ) : null}
      </div>
    </div>
  );
}

function usePrevious<T>(value: T): T | undefined {
  const [snapshot, setSnapshot] = useState<{ prev: T | undefined; curr: T }>({
    prev: undefined,
    curr: value,
  });
  useEffect(() => {
    setSnapshot((s) => ({ prev: s.curr, curr: value }));
  }, [value]);
  return snapshot.prev;
}
