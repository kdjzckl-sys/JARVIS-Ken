"use client";

import { useCallback, useRef, useState } from "react";
import { Orb, type OrbState } from "./Orb";
import { useVoiceCapture } from "@/hooks/useVoiceCapture";
import { useTranscript } from "./ConversationRoot";
import {
  cancelSpeech,
  float32ToWav,
  type HistoryTurn,
  respond,
  speak,
  transcribe,
  unlockAudio,
} from "@/lib/orbBackend";

// Ignore speech segments shorter than this — coughs, clicks, half-words. The
// VAD already gates on minSpeechMs, this is a belt-and-suspenders floor.
const MIN_SEGMENT_S = 0.2;

/**
 * Owns the orb's runtime state for the LOCAL pipeline:
 *
 *   speak → VAD captures audio → /transcribe → /respond → /speak → orb
 *
 * No ElevenLabs. State machine:
 *   idle ──(speech start)──▶ listening ──(speech end)──▶ thinking
 *        ──(reply)──▶ talking ──(playback ends)──▶ idle
 *
 * While thinking/talking we ignore new utterances (busyRef) so JARVIS's own
 * voice bleeding into the mic can't trigger a feedback loop. Tap the orb to
 * cut off the current reply.
 */
export function OrbStage({ color }: { color?: string } = {}) {
  const [state, setState] = useState<OrbState>("idle");
  const [amp, setAmp] = useState(0);
  const [errorMessage, setErrorMessage] = useState<string | null>(null);
  const { addTurn, turns } = useTranscript();

  const busyRef = useRef(false);
  const errorTimerRef = useRef<number | null>(null);
  // Latest turns, readable inside the async handler without stale closure.
  // At respond() time this holds the conversation BEFORE the current utterance.
  const turnsRef = useRef(turns);
  turnsRef.current = turns;

  const flashError = useCallback((msg: string) => {
    setErrorMessage(msg);
    setState("error");
    if (errorTimerRef.current !== null) window.clearTimeout(errorTimerRef.current);
    errorTimerRef.current = window.setTimeout(() => {
      setErrorMessage(null);
      setState("idle");
      setAmp(0);
      errorTimerRef.current = null;
    }, 3500);
  }, []);

  const handleSpeechStart = useCallback(() => {
    // Only show "listening" when we're actually free to act on it.
    if (!busyRef.current) setState("listening");
  }, []);

  const handleUtterance = useCallback(
    async (samples: Float32Array, sampleRate: number) => {
      if (busyRef.current) return; // mid-turn: ignore (no self-trigger loop)
      if (samples.length < sampleRate * MIN_SEGMENT_S) {
        setState("idle");
        return;
      }
      busyRef.current = true;
      try {
        setState("thinking");

        const wav = float32ToWav(samples, sampleRate);
        const userText = await transcribe(wav);
        if (!userText) {
          setState("idle");
          return;
        }
        addTurn("user", userText);

        const history: HistoryTurn[] = turnsRef.current.map((t) => ({
          role: t.speaker === "ai" ? "assistant" : "user",
          text: t.text,
        }));
        const result = await respond(userText, history);
        const reply = (result.spoken || "").trim();
        if (!reply) {
          setState("idle");
          return;
        }
        addTurn("ai", reply);

        setState("talking");
        await speak(reply, { onAmplitude: setAmp });

        setState("idle");
        setAmp(0);
      } catch (err) {
        console.error("[orb] turn failed:", err);
        flashError("local backend unreachable");
      } finally {
        busyRef.current = false;
        setAmp(0);
      }
    },
    [addTurn, flashError],
  );

  useVoiceCapture({
    onUtterance: handleUtterance,
    onSpeechStart: handleSpeechStart,
  });

  // Tap the orb: unlock audio (browser gesture requirement) and, if JARVIS is
  // mid-reply, interrupt it.
  const activate = useCallback(() => {
    unlockAudio();
    if (busyRef.current) {
      cancelSpeech();
      setState("idle");
      setAmp(0);
    }
  }, []);

  return (
    <Orb
      state={state}
      amplitude={amp}
      onActivate={activate}
      errorMessage={errorMessage}
      color={color}
    />
  );
}
