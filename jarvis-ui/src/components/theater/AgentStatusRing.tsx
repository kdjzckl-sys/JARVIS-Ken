"use client";

export type AgentCodename = "mercedes" | "aston" | "bugatti" | "ferrari" | "bmw";
export type AgentState = "idle" | "thinking" | "writing" | "error";

/**
 * Brand colors per Kenneth's spec:
 *   Mercedes  — blackish      #1a1a1a
 *   Aston     — racing green  #005c2e
 *   Bugatti   — royal blue    #1a3a8a
 *   Ferrari   — Rosso Corsa   #d40000
 *   BMW       — two-tone black/blue (handled separately as a gradient)
 *
 * Black on a dark HUD reads as invisible, so Mercedes uses a thin desaturated
 * highlight (#3a3a3a) when "idle" and only goes to true black on the body fill
 * with a white outer ring for contrast. BMW is rendered with a conic gradient.
 */
interface BrandStyle {
  hex: string;        // primary stroke / text color
  outline?: string;   // optional contrasting outline color
  label: string;
}

/**
 * `hex` is the body color. `glow` is the halo color (defaults to hex
 * itself for bright agents). For dark-bodied agents (Mercedes, BMW) we use
 * a brighter glow so they still register on the dark HUD.
 */
const BRAND: Record<AgentCodename, BrandStyle & { glow?: string }> = {
  mercedes: { hex: "#1a1a1a", outline: "#d4d4d8", glow: "#d4d4d8", label: "Mercedes" },
  aston:    { hex: "#0a7a3f", label: "Aston" },
  bugatti:  { hex: "#2a5cd1", label: "Bugatti" },
  ferrari:  { hex: "#ff2a2a", label: "Ferrari" },
  bmw:      { hex: "#1a3a8a", outline: "#1a1a1a", glow: "#4a8cff", label: "BMW" },
};

/**
 * Position each satellite orb on a circle around the center. Five agents
 * placed at 72° intervals, starting from -90° (top). Angles in degrees.
 */
const POSITIONS: Record<AgentCodename, number> = {
  mercedes: -90,        // top
  aston:    -18,        // upper right
  bugatti:  54,         // lower right
  ferrari:  126,        // lower left
  bmw:      -162,       // upper left
};

interface Props {
  codename: AgentCodename;
  state: AgentState;
  active?: boolean;
  /** Radius (in vmin) from the center of the viewport. Default 32vmin. */
  radius?: number;
  /** Diameter (in vmin) of the satellite orb itself. Default 9vmin. */
  size?: number;
}

/**
 * Satellite orb for one agent. Renders at a polar coordinate around the
 * viewport center. Dim when idle, pulses + glows when its agent is thinking.
 * "Active" amplifies the glow so the in-flight agent is unmistakable.
 */
export function AgentStatusRing({
  codename,
  state,
  active,
  radius = 32,
  size = 9,
}: Props) {
  const { hex, outline, glow, label } = BRAND[codename];
  const glowColor = glow ?? hex;
  const angleRad = (POSITIONS[codename] * Math.PI) / 180;
  const x = Math.cos(angleRad) * radius;
  const y = Math.sin(angleRad) * radius;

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
      : `radial-gradient(circle at 35% 30%, ${hex}ee 0%, ${hex}66 45%, ${hex}11 75%, transparent 100%)`;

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
              : `radial-gradient(circle at 35% 30%, ${hex}ff, ${hex}55 65%, transparent 100%)`,
            opacity: isActive ? 1 : 0.6,
            transition: "opacity 240ms ease-out",
            border: outline ? `1px solid ${outline}55` : undefined,
          }}
        />
        {/* Error pip */}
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
        {/* Codename label — uses the glow color so it stays visible
            against the dark background regardless of body color. */}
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
      </div>
    </div>
  );
}
