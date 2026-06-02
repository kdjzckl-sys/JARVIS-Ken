"use client";

/**
 * Press-to-talk capture for the dashboard prompt box. Spins up a Silero MicVAD,
 * resolves with the first completed speech segment (16 kHz mono Float32), then
 * tears the mic down. Same VAD + asset path as the always-on cockpit capture
 * (useVoiceCapture) — the mic never leaves the machine; transcription is local.
 *
 * Returns null on timeout, mic-permission failure, or if VAD never fires.
 */
export async function captureOneUtterance(
  timeoutMs = 12000,
): Promise<Float32Array | null> {
  let vad: { destroy: () => void; start: () => void } | null = null;
  let timer: number | null = null;
  let done = false;

  return new Promise<Float32Array | null>((resolve) => {
    const finish = (v: Float32Array | null) => {
      if (done) return;
      done = true;
      if (timer !== null) window.clearTimeout(timer);
      try {
        vad?.destroy();
      } catch {
        // already torn down
      }
      resolve(v);
    };

    (async () => {
      try {
        const { MicVAD } = await import("@ricky0123/vad-web");
        const instance = await MicVAD.new({
          baseAssetPath: "/",
          minSpeechMs: 384,
          positiveSpeechThreshold: 0.55,
          negativeSpeechThreshold: 0.4,
          onSpeechEnd: (audio: Float32Array) => finish(audio),
        });
        if (done) {
          instance.destroy();
          return;
        }
        vad = instance;
        instance.start();
        timer = window.setTimeout(() => finish(null), timeoutMs);
      } catch (err) {
        console.error("[oneShotMic] init failed:", err);
        finish(null);
      }
    })();
  });
}
