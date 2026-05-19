"use client";

import { useEffect, useState } from "react";
import { AGENTS, agentOffsetVmin, type AgentCodename } from "@/config/agents";

export type { AgentCodename };
export type AgentState = "idle" | "thinking" | "writing" | "error";

interface Props {
  codename: AgentCodename;
  state: AgentState;
  active?: boolean;
  /** Recent error message — when state==='error' this renders a brief readable
   *  label below the sphere for 3 seconds. */
  lastError?: string | null;
  /** Radius (in vmin) from the center of the viewport. Default 32vmin. */
  radius?: number;
  /** Diameter (in vmin) of the satellite orb itself. Default 9vmin. */
  size?: number;
}

/**
 * Satellite orb for one agent. Renders at a polar coordinate around the
 * viewport center. Dim when idle, pulses + glows when its agent is thinking.
 * "Active" amplifies the glow so the in-flight agent is unmistakable.
 *
 * Brand colors, positions, and labels live in @/config/agents — this
 * component is presentational.
 */
export function AgentStatusRing({
  codename,
  state,
  active,
  lastError,
  radius = 32,
  size = 9,
}: Props) {
  const def = AGENTS[codename];
  const { color, outline, glow, label } = def;
  const glowColor = glow ?? color;
  const { x, y } = agentOffsetVmin(codename, radius);

  // Error banner visibility: appears the moment we see an error message,
  // dismisses itself after 3s. Re-triggers whenever a new error arrives.
  const [showError, setShowError] = useState(false);
  useEffect(() => {
    if (state === "error" && lastError) {
      setShowError(true);
      const t = window.setTimeout(() => setShowError(false), 3000);
      return () => window.clearTimeout(t);
    }
    setShowError(false);
  }, [state, lastError]);

  const isActive = active || state === "thinking";
  const intensity =
    state === "thinking" ? 0.95 :
    state === "writing"  ? 0.7  :
    state === "error"    ? 0.85 :
                           0.32;

  // BMW gets a black-to-blue conic gradient; everyone else gets a soft radial
  // with the brand hex at the core. A faint glow-tinted ring sits behind
  // every orb so dark-bodied agents (Mercedes, BMW) still register.
  const orbBackground =
    codename === "bmw"
      ? `conic-gradient(from 220deg, #0a0a14 0deg, #16213a 90deg, #2c4cb0 180deg, #1a3a8a 270deg, #0a0a14 360deg)`
      : `radial-gradient(circle at 35% 30%, ${color}ee 0%, ${color}66 45%, ${color}11 75%, transparent 100%)`;

  return (
    <div
      className="pointer-events-none absolute inset-0 grid place-items-center"
      aria-hidden
    >
      <div
        className="absolute"
        style={{
          transform: `translate(${x}vmin, ${y}vmin)`,
          height: `${size}vmin`,
          width: `${size}vmin`,
        }}
      >
        {/* Outer halo — grows + glows when active. Glow color decouples
            from body color so dark agents still register on the dark HUD. */}
        <div
          className={isActive ? "animate-pulse-soft" : undefined}
          style={{
            position: "absolute",
            inset: 0,
            borderRadius: "50%",
            background: orbBackground,
            opacity: intensity,
            filter: isActive
              ? `drop-shadow(0 0 ${size * 1.5}px ${glowColor}) drop-shadow(0 0 ${size * 0.5}px ${glowColor})`
              : `drop-shadow(0 0 ${size * 0.6}px ${glowColor}88)`,
            transition: "filter 240ms ease-out, opacity 240ms ease-out",
          }}
        />
        {/* Thin ring outline — gives dark bodies a visible silhouette. */}
        <div
          style={{
            position: "absolute",
            inset: 0,
            borderRadius: "50%",
            border: `1px solid ${glowColor}66`,
            opacity: isActive ? 0.9 : 0.5,
          }}
        />
        {/* Inner highlight for body */}
        <div
          style={{
            position: "absolute",
            inset: "18%",
            borderRadius: "50%",
            background: codename === "bmw"
              ? "linear-gradient(135deg, #0d0d12 0%, #1a1a1a 40%, #1a3a8a 100%)"
              : `radial-gradient(circle at 35% 30%, ${color}ff, ${color}55 65%, transparent 100%)`,
            opacity: isActive ? 1 : 0.6,
            transition: "opacity 240ms ease-out",
            border: outline ? `1px solid ${outline}55` : undefined,
          }}
        />
        {/* Error pip — persistent until the next dispatch clears it. */}
        {state === "error" && (
          <div
            style={{
              position: "absolute",
              top: "-6px",
              right: "-6px",
              height: "8px",
              width: "8px",
              borderRadius: "50%",
              background: "#ff3b3b",
              boxShadow: "0 0 12px #ff3b3b",
            }}
          />
        )}
        {/* Codename label — identifying, not a state label. Always rendered. */}
        <div
          className="absolute text-[10.5px] font-medium tracking-[0.22em] uppercase"
          style={{
            top: "calc(100% + 6px)",
            left: "50%",
            transform: "translateX(-50%)",
            color: glowColor,
            opacity: isActive ? 1 : 0.75,
            textShadow: isActive ? `0 0 8px ${glowColor}` : undefined,
            whiteSpace: "nowrap",
          }}
        >
          {label}
        </div>
        {/* Error message — the one explicit text exception to the no-state-
            labels rule. Readable, brief, replaces silent failure. */}
        {showError && lastError ? (
          <div
            className="absolute text-[10px] font-normal normal-case tracking-normal"
            style={{
              top: "calc(100% + 24px)",
              left: "50%",
              transform: "translateX(-50%)",
              color: "#ff8888",
              background: "rgba(60, 10, 10, 0.7)",
              border: "1px solid rgba(255, 100, 100, 0.4)",
              padding: "3px 8px",
              borderRadius: "3px",
              maxWidth: "32vmin",
              whiteSpace: "nowrap",
              overflow: "hidden",
              textOverflow: "ellipsis",
              backdropFilter: "blur(4px)",
            }}
          >
            {lastError}
          </div>
        ) : null}
      </div>
    </div>
  );
}
