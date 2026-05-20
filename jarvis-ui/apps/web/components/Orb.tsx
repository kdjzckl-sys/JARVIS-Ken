"use client";

import { useEffect, useState } from "react";

/**
 * Derived agent state. We map the four useConversation() observables
 * (status + mode + isSpeaking) into a single visual state at step 6.
 * For step 5 the Orb takes a state prop and can be cycled manually for QA.
 */
export type OrbState =
  | "idle"
  | "connecting"
  | "listening"
  | "thinking"
  | "talking"
  | "error";

interface Props {
  state?: OrbState;
  /** 0..1, animates amplitude pulse for listening/talking. Wired in step 6. */
  amplitude?: number;
  /** Single deliberate click to start/end the conversation. Wired in step 6. */
  onActivate?: () => void;
}

/**
 * Central orb. Pure CSS: layered radial gradients + keyframe animations.
 * No canvas, no Three.js. Audio reactivity comes from a CSS variable
 * driven by the conversation hook at step 6.
 *
 * Sizing: 32vmin. Sits at the visual center of the page.
 */
export function Orb({ state = "idle", amplitude = 0, onActivate }: Props) {
  // amplitude is mapped to a CSS var so the keyframe animations layer on top
  // of the audio-driven scale. Clamp to [0, 1].
  const amp = Math.max(0, Math.min(1, amplitude));

  const interactive = !!onActivate;

  return (
    <button
      type="button"
      onClick={onActivate}
      disabled={!interactive}
      aria-label={
        state === "idle"
          ? "Start conversation with JARVIS"
          : state === "connecting"
            ? "Connecting"
            : state === "talking"
              ? "JARVIS is speaking"
              : state === "listening"
                ? "Listening"
                : state === "thinking"
                  ? "Thinking"
                  : "Conversation error"
      }
      data-orb-state={state}
      className="group relative grid place-items-center rounded-full focus:outline-none focus-visible:ring-2 focus-visible:ring-accent"
      style={{
        height: "32vmin",
        width: "32vmin",
        // CSS var available to all nested layers.
        ["--amp" as unknown as string]: amp.toFixed(3),
        cursor: interactive ? "pointer" : "default",
      }}
    >
      {/* outermost halo — biggest, faintest, pulses on listening/talking */}
      <span className="orb-halo absolute inset-[-16%] rounded-full" aria-hidden />

      {/* mid ring — visible during connecting/thinking, rotates slowly */}
      <span className="orb-ring absolute inset-0 rounded-full" aria-hidden />

      {/* core sphere — always visible, brightness tracks state */}
      <span className="orb-core absolute inset-[12%] rounded-full" aria-hidden />

      {/* inner highlight — gives the sphere depth */}
      <span className="orb-highlight absolute inset-[22%] rounded-full" aria-hidden />
    </button>
  );
}

/**
 * Dev-only state cycler. Mounts a tiny corner control to manually flip
 * the Orb through every state — useful for QA before wiring to the
 * actual conversation hook. Render only in dev.
 */
export function OrbStateCycler({
  state,
  setState,
}: {
  state: OrbState;
  setState: (s: OrbState) => void;
}) {
  const [mounted, setMounted] = useState(false);
  useEffect(() => setMounted(true), []);
  if (!mounted) return null;

  const states: OrbState[] = [
    "idle",
    "connecting",
    "listening",
    "thinking",
    "talking",
    "error",
  ];

  return (
    <div className="fixed bottom-3 left-3 z-50 flex gap-1 rounded border border-accent-edge bg-bg-raised/80 px-2 py-1 text-[10px] uppercase tracking-wide2 backdrop-blur">
      <span className="text-text-faint">orb:</span>
      {states.map((s) => (
        <button
          key={s}
          type="button"
          onClick={() => setState(s)}
          className={
            s === state
              ? "text-accent"
              : "text-text-dim hover:text-accent transition-colors"
          }
        >
          {s}
        </button>
      ))}
    </div>
  );
}
