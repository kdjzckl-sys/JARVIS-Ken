"use client";

/**
 * UI sound synthesis via Web Audio. No external audio files.
 *
 * Why synth: lets a single AudioContext drive every effect, keeps the bundle
 * tiny, and the "movie HUD" sound is just oscillators with sharp envelopes
 * — perfect for synthesis.
 *
 * Browser autoplay rules: AudioContext starts suspended. We resume() on the
 * first real user interaction. Sounds triggered by clicks/keystrokes after
 * that play fine.
 */

import {
  createContext,
  useCallback,
  useContext,
  useEffect,
  useMemo,
  useRef,
  useState,
} from "react";

type Effect = "tick" | "blip" | "toggle" | "confirm" | "wake";

interface Ctx {
  enabled: boolean;
  toggle: () => void;
  setEnabled: (v: boolean) => void;
  play: (e: Effect) => void;
}

const SoundContext = createContext<Ctx | null>(null);
const STORAGE_KEY = "jarvis-sound";

export function SoundProvider({ children }: { children: React.ReactNode }) {
  const [enabled, setEnabledState] = useState(true);
  const [hydrated, setHydrated] = useState(false);
  const ctxRef = useRef<AudioContext | null>(null);
  const masterRef = useRef<GainNode | null>(null);

  useEffect(() => {
    try {
      const stored = localStorage.getItem(STORAGE_KEY);
      if (stored === "0") setEnabledState(false);
      else if (stored === "1") setEnabledState(true);
    } catch {
      /* ignore */
    }
    setHydrated(true);
  }, []);

  useEffect(() => {
    if (!hydrated) return;
    try {
      localStorage.setItem(STORAGE_KEY, enabled ? "1" : "0");
    } catch {
      /* ignore */
    }
  }, [enabled, hydrated]);

  const setEnabled = useCallback((v: boolean) => setEnabledState(v), []);
  const toggle = useCallback(() => setEnabledState((v) => !v), []);

  const getCtx = useCallback((): AudioContext | null => {
    if (typeof window === "undefined") return null;
    if (!ctxRef.current) {
      try {
        const AC =
          (window.AudioContext ||
            (window as typeof window & { webkitAudioContext: typeof AudioContext })
              .webkitAudioContext) as typeof AudioContext;
        const ctx = new AC();
        const master = ctx.createGain();
        master.gain.value = 0.18; // global ceiling — UI sounds should be quiet
        master.connect(ctx.destination);
        ctxRef.current = ctx;
        masterRef.current = master;
      } catch {
        return null;
      }
    }
    if (ctxRef.current.state === "suspended") {
      ctxRef.current.resume().catch(() => undefined);
    }
    return ctxRef.current;
  }, []);

  const play = useCallback(
    (effect: Effect) => {
      if (!enabled) return;
      const ctx = getCtx();
      if (!ctx || !masterRef.current) return;
      const t0 = ctx.currentTime;

      switch (effect) {
        case "tick":
          // sharp short click — for buttons
          synthTone(ctx, masterRef.current, {
            freq: 1850,
            duration: 0.04,
            type: "square",
            attack: 0.001,
            decay: 0.035,
            peakGain: 0.6,
            startAt: t0,
          });
          break;

        case "blip":
          // very subtle hover acknowledgement — barely there
          synthTone(ctx, masterRef.current, {
            freq: 2400,
            duration: 0.025,
            type: "sine",
            attack: 0.001,
            decay: 0.022,
            peakGain: 0.18,
            startAt: t0,
          });
          break;

        case "toggle":
          // ascending sweep — mode flip
          synthSweep(ctx, masterRef.current, {
            freqStart: 480,
            freqEnd: 1400,
            duration: 0.22,
            type: "sawtooth",
            attack: 0.01,
            decay: 0.21,
            peakGain: 0.4,
            startAt: t0,
          });
          break;

        case "confirm":
          // two-step rising chime
          synthTone(ctx, masterRef.current, {
            freq: 880,
            duration: 0.06,
            type: "sine",
            attack: 0.002,
            decay: 0.055,
            peakGain: 0.5,
            startAt: t0,
          });
          synthTone(ctx, masterRef.current, {
            freq: 1320,
            duration: 0.08,
            type: "sine",
            attack: 0.002,
            decay: 0.075,
            peakGain: 0.5,
            startAt: t0 + 0.07,
          });
          break;

        case "wake":
          // boot-up sweep — used by the boot overlay
          synthSweep(ctx, masterRef.current, {
            freqStart: 260,
            freqEnd: 1800,
            duration: 0.55,
            type: "triangle",
            attack: 0.04,
            decay: 0.5,
            peakGain: 0.45,
            startAt: t0,
          });
          synthTone(ctx, masterRef.current, {
            freq: 1320,
            duration: 0.18,
            type: "sine",
            attack: 0.005,
            decay: 0.17,
            peakGain: 0.35,
            startAt: t0 + 0.45,
          });
          break;
      }
    },
    [enabled, getCtx],
  );

  const value = useMemo(
    () => ({ enabled, toggle, setEnabled, play }),
    [enabled, toggle, setEnabled, play],
  );

  return <SoundContext.Provider value={value}>{children}</SoundContext.Provider>;
}

export function useSound() {
  const ctx = useContext(SoundContext);
  if (!ctx) throw new Error("useSound must be used within SoundProvider");
  return ctx;
}

// ────────────────────────────────────────────────────────────────────────
// Synth helpers
// ────────────────────────────────────────────────────────────────────────

interface EnvelopeOpts {
  duration: number;
  type: OscillatorType;
  attack: number;
  decay: number;
  peakGain: number;
  startAt: number;
}

interface ToneOpts extends EnvelopeOpts {
  freq: number;
}

function synthTone(
  ctx: AudioContext,
  dest: AudioNode,
  o: ToneOpts,
): void {
  const osc = ctx.createOscillator();
  const gain = ctx.createGain();
  osc.type = o.type;
  osc.frequency.value = o.freq;

  gain.gain.setValueAtTime(0, o.startAt);
  gain.gain.linearRampToValueAtTime(o.peakGain, o.startAt + o.attack);
  gain.gain.exponentialRampToValueAtTime(
    0.0001,
    o.startAt + o.attack + o.decay,
  );

  osc.connect(gain).connect(dest);
  osc.start(o.startAt);
  osc.stop(o.startAt + o.duration + 0.02);
}

interface SweepOpts extends EnvelopeOpts {
  freqStart: number;
  freqEnd: number;
}

function synthSweep(
  ctx: AudioContext,
  dest: AudioNode,
  o: SweepOpts,
): void {
  const osc = ctx.createOscillator();
  const gain = ctx.createGain();
  osc.type = o.type;
  osc.frequency.setValueAtTime(o.freqStart, o.startAt);
  osc.frequency.exponentialRampToValueAtTime(
    Math.max(1, o.freqEnd),
    o.startAt + o.duration,
  );

  gain.gain.setValueAtTime(0, o.startAt);
  gain.gain.linearRampToValueAtTime(o.peakGain, o.startAt + o.attack);
  gain.gain.exponentialRampToValueAtTime(
    0.0001,
    o.startAt + o.attack + o.decay,
  );

  osc.connect(gain).connect(dest);
  osc.start(o.startAt);
  osc.stop(o.startAt + o.duration + 0.04);
}
