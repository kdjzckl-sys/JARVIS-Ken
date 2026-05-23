"use client";

import { useEffect, useRef } from "react";

interface Options {
  enabled: boolean;
  onSpeech: () => void;
}

/**
 * Voice-activity trigger built on Silero VAD (@ricky0123/vad-web). Fires
 * onSpeech when a sustained speech segment is detected, then unloads so the
 * ElevenLabs conversation can claim the mic.
 *
 * Speech must last ≥384ms to count — kills coughs, single-word background
 * noise, and the click/pop of a chair. Tune via minSpeechMs if it's too
 * eager or too sluggish in practice.
 *
 * Setup:
 *   npm i @ricky0123/vad-web
 * No API key. No model drop. Silero ships inside the package.
 */
export function useVoiceTrigger({ enabled, onSpeech }: Options) {
  const onSpeechRef = useRef(onSpeech);
  onSpeechRef.current = onSpeech;

  useEffect(() => {
    if (!enabled) return;

    let vad: { destroy: () => void } | null = null;
    let cancelled = false;

    (async () => {
      try {
        const { MicVAD } = await import("@ricky0123/vad-web");
        const instance = await MicVAD.new({
          minSpeechMs: 384,
          positiveSpeechThreshold: 0.55,
          negativeSpeechThreshold: 0.4,
          onSpeechEnd: () => {
            onSpeechRef.current();
          },
        });
        if (cancelled) {
          instance.destroy();
          return;
        }
        instance.start();
        vad = instance;
      } catch (err) {
        console.error("[voice-trigger] init failed:", err);
      }
    })();

    return () => {
      cancelled = true;
      if (vad) vad.destroy();
    };
  }, [enabled]);
}
