"use client";

import { useEffect, useRef, useState } from "react";
import { useConversation } from "@elevenlabs/react";
import { Orb, OrbStateCycler, type OrbState } from "./Orb";
import { useVoiceTrigger } from "@/hooks/useVoiceTrigger";

// User-speech amp threshold for the silence-watch. Tuned against ElevenLabs's
// getInputVolume() — typical room noise sits well under 0.03; speech easily
// crosses 0.1.
const SILENCE_AMP_THRESHOLD = 0.03;
// Auto-end the session after this many ms of mutual silence after JARVIS's
// last reply. Resets whenever JARVIS speaks or the user speaks.
const SILENCE_TIMEOUT_MS = 6000;

/**
 * Dynamic variables passed into the ElevenLabs agent at session start. The
 * agent's first-message template references these via {{greeting}} and
 * {{time_of_day}} so JARVIS opens with something contextually appropriate
 * instead of a canned line.
 */
function getSessionVariables(): Record<string, string> {
  const h = new Date().getHours();
  const bucket =
    h >= 5 && h < 12
      ? { time_of_day: "morning", greeting: "Morning" }
      : h >= 12 && h < 17
        ? { time_of_day: "afternoon", greeting: "Afternoon" }
        : h >= 17 && h < 22
          ? { time_of_day: "evening", greeting: "Evening" }
          : { time_of_day: "night", greeting: "Late night" };
  return bucket;
}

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

  // Poll amplitude from whichever side is active, and run the silence-watch
  // for auto-end on the same loop.
  const rafRef = useRef<number | null>(null);
  const lastActivityRef = useRef(0);
  useEffect(() => {
    if (conv.status !== "connected") {
      setAmp(0);
      return;
    }

    // Reset the silence clock at session start so we don't end immediately.
    lastActivityRef.current = performance.now();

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

          // Silence watch: any activity (JARVIS talking OR user above
          // threshold) resets the clock. After SILENCE_TIMEOUT_MS of mutual
          // silence, end the session.
          const userActive =
            conv.mode !== "speaking" && next > SILENCE_AMP_THRESHOLD;
          if (conv.mode === "speaking" || userActive) {
            lastActivityRef.current = t;
          } else if (t - lastActivityRef.current > SILENCE_TIMEOUT_MS) {
            conv.endSession();
          }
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
      await conv.startSession({
        dynamicVariables: getSessionVariables(),
      });
    } catch (err) {
      console.error("[JARVIS] startSession failed:", err);
      const e = err as { name?: string; message?: string };
      const denied =
        e?.name === "NotAllowedError" ||
        /permission|denied|notallowed/i.test(e?.message ?? "");
      flashError(denied ? "mic permission denied" : "session failed to start");
    }
  };

  // Speech (any sustained ≥384ms utterance) auto-starts a session. Only
  // enabled when no live session is running so the VAD releases the mic
  // before ElevenLabs grabs it.
  useVoiceTrigger({
    enabled: conv.status === "disconnected",
    onSpeech: () => {
      void activate();
    },
  });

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
