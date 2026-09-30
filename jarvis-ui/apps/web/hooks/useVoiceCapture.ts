"use client";

import { useEffect, useRef } from "react";

interface Options {
  /** Fired with the captured speech segment (Float32 PCM @ 16 kHz, Silero). */
  onUtterance: (samples: Float32Array, sampleRate: number) => void;
  /** Fired when speech begins — lets the orb flip to a "listening" state. */
  onSpeechStart?: () => void;
}

/**
 * Continuous voice capture built on Silero VAD (@ricky0123/vad-web).
 *
 * Unlike the old useVoiceTrigger (which only fired a trigger and then unloaded
 * so ElevenLabs could grab the mic), this stays running for the lifetime of the
 * orb and hands the captured audio to onUtterance each time a speech segment
 * ends. That audio goes to the local /transcribe endpoint — the mic never
 * leaves this machine.
 *
 * Silero emits 16 kHz mono Float32, which is exactly what Whisper wants, so no
 * resampling is needed on the way to STT.
 */
export function useVoiceCapture({ onUtterance, onSpeechStart }: Options) {
  const onUtteranceRef = useRef(onUtterance);
  const onSpeechStartRef = useRef(onSpeechStart);
  onUtteranceRef.current = onUtterance;
  onSpeechStartRef.current = onSpeechStart;

  useEffect(() => {
    let vad: { destroy: () => void } | null = null;
    let cancelled = false;

    (async () => {
      try {
        // baseAssetPath = "/" → fetch the worklet + Silero .onnx from /public.
        // The ort-wasm loaders are copied into /_next/static/chunks at build
        // time (see next.config.ts), so dynamic imports resolve naturally.
        const { MicVAD } = await import("@ricky0123/vad-web");
        const instance = await MicVAD.new({
          baseAssetPath: "/",
          // Absolute, not the default page-relative path: on a nested route
          // (/os/auctus) ort fetched /os/ort-wasm-*.wasm and VAD failed to init.
          onnxWASMBasePath: "/",
          minSpeechMs: 384,
          positiveSpeechThreshold: 0.55,
          negativeSpeechThreshold: 0.4,
          onSpeechStart: () => {
            onSpeechStartRef.current?.();
          },
          onSpeechEnd: (audio: Float32Array) => {
            // Silero VAD output is 16 kHz mono.
            onUtteranceRef.current(audio, 16000);
          },
        });
        if (cancelled) {
          instance.destroy();
          return;
        }
        instance.start();
        vad = instance;
      } catch (err) {
        console.error("[voice-capture] init failed:", err);
      }
    })();

    return () => {
      cancelled = true;
      if (vad) vad.destroy();
    };
  }, []);
}
