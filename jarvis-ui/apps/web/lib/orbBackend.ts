/**
 * Local orb backend client — talks to jarvis-tts (default :8001), which serves
 * STT (/transcribe), the orchestrator brain (/respond), and Piper TTS (/speak).
 * No ElevenLabs, no cloud. This is the data layer for the locally-rebuilt orb.
 *
 *   audio (16k Float32) → transcribe() → respond() → speak()
 *
 * speak() plays through a Web Audio graph with an analyser so the orb can react
 * to JARVIS's own voice amplitude; cancelSpeech() interrupts in-flight playback.
 */

const BACKEND =
  process.env.NEXT_PUBLIC_JARVIS_TTS_URL || "http://127.0.0.1:8001";

export interface BrainResult {
  action: string;
  spoken: string;
  detail: Record<string, unknown>;
}

// ── PCM → WAV (browser VAD hands us 16 kHz Float32; the server wants WAV) ──
export function float32ToWav(samples: Float32Array, sampleRate = 16000): Blob {
  const n = samples.length;
  const buf = new ArrayBuffer(44 + n * 2);
  const view = new DataView(buf);
  const writeStr = (off: number, s: string) => {
    for (let i = 0; i < s.length; i++) view.setUint8(off + i, s.charCodeAt(i));
  };
  writeStr(0, "RIFF");
  view.setUint32(4, 36 + n * 2, true);
  writeStr(8, "WAVE");
  writeStr(12, "fmt ");
  view.setUint32(16, 16, true); // fmt chunk size
  view.setUint16(20, 1, true); // PCM
  view.setUint16(22, 1, true); // mono
  view.setUint32(24, sampleRate, true);
  view.setUint32(28, sampleRate * 2, true); // byte rate
  view.setUint16(32, 2, true); // block align
  view.setUint16(34, 16, true); // bits per sample
  writeStr(36, "data");
  view.setUint32(40, n * 2, true);
  let off = 44;
  for (let i = 0; i < n; i++) {
    const s = Math.max(-1, Math.min(1, samples[i]));
    view.setInt16(off, s < 0 ? s * 0x8000 : s * 0x7fff, true);
    off += 2;
  }
  return new Blob([buf], { type: "audio/wav" });
}

// ── STT ────────────────────────────────────────────────────────────────
export async function transcribe(wav: Blob, signal?: AbortSignal): Promise<string> {
  const res = await fetch(`${BACKEND}/transcribe`, {
    method: "POST",
    headers: { "Content-Type": "audio/wav" },
    body: wav,
    signal,
  });
  if (!res.ok) throw new Error(`transcribe failed: ${res.status}`);
  const data = (await res.json()) as { text?: string };
  return (data.text ?? "").trim();
}

// ── Brain ────────────────────────────────────────────────────────────────
export interface HistoryTurn {
  role: "user" | "assistant";
  text: string;
}

export async function respond(
  text: string,
  history?: HistoryTurn[],
  signal?: AbortSignal,
): Promise<BrainResult> {
  const res = await fetch(`${BACKEND}/respond`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ text, history: history ?? [] }),
    signal,
  });
  if (!res.ok) throw new Error(`respond failed: ${res.status}`);
  return (await res.json()) as BrainResult;
}

// ── TTS + playback with amplitude ─────────────────────────────────────────
let audioCtx: AudioContext | null = null;
let currentSource: AudioBufferSourceNode | null = null;
let rafId = 0;

function getCtx(): AudioContext {
  if (!audioCtx) {
    const Ctor =
      window.AudioContext ||
      (window as unknown as { webkitAudioContext: typeof AudioContext })
        .webkitAudioContext;
    audioCtx = new Ctor();
  }
  return audioCtx;
}

/**
 * Resume the AudioContext from inside a user gesture. Browsers start it
 * suspended until the user interacts, which would otherwise make the first
 * spoken reply silent. Call this from a click/tap handler (the orb tap).
 */
export function unlockAudio(): void {
  const ctx = getCtx();
  if (ctx.state === "suspended") void ctx.resume();
}

/** Stop any in-flight playback immediately (interrupt / barge-in). */
export function cancelSpeech(): void {
  if (rafId) {
    cancelAnimationFrame(rafId);
    rafId = 0;
  }
  if (currentSource) {
    try {
      currentSource.stop();
    } catch {
      // already stopped
    }
    currentSource = null;
  }
}

interface SpeakOptions {
  onAmplitude?: (amp: number) => void;
  signal?: AbortSignal;
}

/**
 * Fetch synthesized speech for `text` and play it, reporting normalized
 * amplitude (0..1) per animation frame. Resolves when playback finishes or is
 * aborted. Decodes via Web Audio (AudioBufferSourceNode → analyser → output)
 * so we get clean amplitude and reliable stop().
 */
export async function speak(text: string, opts: SpeakOptions = {}): Promise<void> {
  const { onAmplitude, signal } = opts;
  const res = await fetch(`${BACKEND}/speak`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ text }),
    signal,
  });
  if (!res.ok) throw new Error(`speak failed: ${res.status}`);
  const bytes = await res.arrayBuffer();

  const ctx = getCtx();
  if (ctx.state === "suspended") await ctx.resume();
  // slice(0) — decodeAudioData detaches the buffer; keep our copy intact.
  const audioBuf = await ctx.decodeAudioData(bytes.slice(0));

  cancelSpeech(); // never overlap two utterances

  const src = ctx.createBufferSource();
  src.buffer = audioBuf;
  const analyser = ctx.createAnalyser();
  analyser.fftSize = 256;
  analyser.smoothingTimeConstant = 0.7;
  src.connect(analyser);
  analyser.connect(ctx.destination);
  currentSource = src;

  const data = new Uint8Array(analyser.frequencyBinCount);

  return new Promise<void>((resolve) => {
    const onAbort = () => {
      try {
        src.stop();
      } catch {
        // already stopped
      }
    };
    signal?.addEventListener("abort", onAbort, { once: true });

    const tick = () => {
      analyser.getByteFrequencyData(data);
      let sum = 0;
      for (let i = 0; i < data.length; i++) sum += data[i];
      onAmplitude?.(Math.min(1, sum / data.length / 255));
      rafId = requestAnimationFrame(tick);
    };

    src.onended = () => {
      if (rafId) {
        cancelAnimationFrame(rafId);
        rafId = 0;
      }
      onAmplitude?.(0);
      if (currentSource === src) currentSource = null;
      signal?.removeEventListener("abort", onAbort);
      resolve();
    };

    src.start();
    tick();
  });
}
