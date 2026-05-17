"use client";

import { cn } from "@/lib/utils";

export type AgentCodename = "mercedes" | "aston" | "bugatti" | "ferrari";
export type AgentState = "idle" | "thinking" | "writing" | "error";

const COLORS: Record<AgentCodename, { hex: string; label: string }> = {
  mercedes: { hex: "#c9c9d1", label: "Mercedes" },
  aston:    { hex: "#00563f", label: "Aston" },
  bugatti:  { hex: "#001b6e", label: "Bugatti" },
  ferrari:  { hex: "#d40000", label: "Ferrari" },
};

const QUADRANT_ROTATION: Record<AgentCodename, number> = {
  mercedes: -45,   // top-right
  aston:     45,   // bottom-right
  bugatti:  135,   // bottom-left
  ferrari: -135,   // top-left
};

interface Props {
  codename: AgentCodename;
  state: AgentState;
  size?: number;          // vmin, controls outer diameter of the arc
  active?: boolean;       // amplifies glow / pulse
}

/**
 * A quadrant arc rendered at one of 4 corners around the reactor. Idle = faint
 * line. Thinking = pulsing glow + spinning sweep. Error = red dot accent.
 */
export function AgentStatusRing({ codename, state, size = 100, active }: Props) {
  const { hex, label } = COLORS[codename];
  const rotation = QUADRANT_ROTATION[codename];

  const intensity =
    state === "thinking" ? 0.95 :
    state === "writing"  ? 0.6 :
    state === "error"    ? 0.85 :
                           0.22;

  return (
    <div
      className="pointer-events-none absolute inset-0 grid place-items-center"
      style={{ transform: `rotate(${rotation}deg)` }}
      aria-hidden
    >
      {/* Outer arc — a circle with a conic-gradient mask exposing one quadrant. */}
      <div
        className={cn(
          "absolute rounded-full",
          state === "thinking" && "animate-ring-spin",
        )}
        style={{
          height: `${size}vmin`,
          width: `${size}vmin`,
          background: `conic-gradient(from 270deg,
            ${hex} 0deg,
            ${hex}99 28deg,
            ${hex}33 50deg,
            transparent 60deg,
            transparent 360deg)`,
          WebkitMask: `radial-gradient(circle,
            transparent ${size / 2 - 0.7}vmin,
            black ${size / 2 - 0.6}vmin,
            black ${size / 2 - 0.3}vmin,
            transparent ${size / 2 - 0.2}vmin)`,
          mask: `radial-gradient(circle,
            transparent ${size / 2 - 0.7}vmin,
            black ${size / 2 - 0.6}vmin,
            black ${size / 2 - 0.3}vmin,
            transparent ${size / 2 - 0.2}vmin)`,
          opacity: intensity,
          filter: active || state === "thinking"
            ? `drop-shadow(0 0 8px ${hex}cc)`
            : undefined,
        }}
      />

      {/* Error pip */}
      {state === "error" && (
        <div
          className="absolute h-2 w-2 rounded-full"
          style={{
            transform: `rotate(${-rotation}deg) translate(${size / 2.4}vmin, -${size / 2.4}vmin)`,
            background: "#ff3b3b",
            boxShadow: "0 0 12px #ff3b3b",
          }}
        />
      )}

      {/* Codename label — counter-rotate so text reads upright */}
      <div
        className="absolute text-[10.5px] font-medium tracking-[0.22em] uppercase"
        style={{
          transform: `rotate(${-rotation}deg) translate(${size / 2.45}vmin, -${size / 12}vmin)`,
          color: hex,
          opacity: state === "idle" ? 0.55 : 0.95,
          textShadow: state === "thinking" ? `0 0 8px ${hex}` : undefined,
        }}
      >
        {label}
      </div>
    </div>
  );
}
