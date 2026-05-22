"use client";

import { useEffect, useRef, useState } from "react";
import { useConversation } from "@elevenlabs/react";
import { Orb, OrbStateCycler, type OrbState } from "./Orb";

/**
 * Owns the orb's runtime state. Maps the four observables from useConversation
 * (status + mode + isSpeaking) onto a single OrbState. Click the orb to
 * start/end a session. Amplitude polled at ~30Hz off rAF.
 *
 * Dev cycler overrides the derived state so you can preview every visual
 * even when the session isn't live.
 */
export function OrbStage() {
  const conv = useConversation();
  const [override, setOverride] = useState<OrbState | null>(null);
  const [amp, setAmp] = useState(0);
  const [localError, setLocalError] = useState<string | null>(null);
  const errorTimerRef = useRef<number | null>(null);
  const isDev = process.env.NODE_ENV !== "production";

  useEffect(() => {
    return () => {
      if (errorTimerRef.current !== null) {
        window.clearTimeout(errorTimerRef.current);
      }
    };
  }, []);

  const flashError = (msg: string) => {
    setLocalError(msg);
    if (errorTimerRef.current !== null) {
      window.clearTimeout(errorTimerRef.current);
    }
    errorTimerRef.current = window.setTimeout(() => {
      setLocalError(null);
      errorTimerRef.current = null;
    }, 4000);
  };

  // Derive orb state from the conversation observables.
  const derived: OrbState =
    conv.status === "disconnected"
      ? "idle"
      : conv.status === "connecting"
        ? "connecting"
        : conv.status === "error"
          ? "error"
          : conv.mode === "speaking"
            ? "talking"
            : "listening";

  const state: OrbState = override ?? (localError ? "error" : derived);

  // Poll amplitude from whichever side is active.
  const rafRef = useRef<number | null>(null);
  useEffect(() => {
    if (conv.status !== "connected") {
      setAmp(0);
      return;
    }

    let last = 0;
    const tick = (t: number) => {
      // Throttle to ~30Hz — orb only re-styles when amp actually moves.
      if (t - last > 33) {
        last = t;
        try {
          const next =
            conv.mode === "speaking"
              ? conv.getOutputVolume()
              : conv.getInputVolume();
          setAmp((prev) => (Math.abs(prev - next) < 0.01 ? prev : next));
        } catch {
          // Volume getters throw if audio context not ready yet.
        }
      }
      rafRef.current = window.requestAnimationFrame(tick);
    };
    rafRef.current = window.requestAnimationFrame(tick);
    return () => {
      if (rafRef.current !== null) window.cancelAnimationFrame(rafRef.current);
    };
  }, [conv.status, conv.mode, conv]);

  // Mic permission is requested by startSession() itself.
  const activate = async () => {
    if (conv.status === "connected" || conv.status === "connecting") {
      conv.endSession();
      return;
    }
    if (!process.env.NEXT_PUBLIC_ELEVENLABS_AGENT_ID) {
      console.warn(
        "[JARVIS] NEXT_PUBLIC_ELEVENLABS_AGENT_ID is not set. Add it to apps/web/.env.local and restart.",
      );
      flashError("agent id not configured");
      return;
    }
    try {
      await conv.startSession();
    } catch (err) {
      console.error("[JARVIS] startSession failed:", err);
      const e = err as { name?: string; message?: string };
      const denied =
        e?.name === "NotAllowedError" ||
        /permission|denied|notallowed/i.test(e?.message ?? "");
      flashError(denied ? "mic permission denied" : "session failed to start");
    }
  };

  return (
    <>
      <Orb
        state={state}
        amplitude={amp}
        onActivate={activate}
        errorMessage={localError}
      />
      {isDev ? (
        <OrbStateCycler
          state={state}
          setState={(s) => setOverride(s === derived ? null : s)}
        />
      ) : null}
    </>
  );
}
