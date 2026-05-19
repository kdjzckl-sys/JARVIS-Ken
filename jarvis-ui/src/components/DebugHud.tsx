"use client";

import { Canvas } from "@react-three/fiber";
import { useEffect, useMemo, useState } from "react";
import * as THREE from "three";
import { useMode } from "./ModeProvider";

function TestCanvas() {
  const mat = useMemo(() => new THREE.MeshBasicMaterial({ color: 0xff0000 }), []);
  return (
    <div style={{ width: 120, height: 120, marginTop: 8, border: "1px solid #74e6fb" }}>
      <Canvas camera={{ position: [0, 0, 3], fov: 45 }}>
        <mesh material={mat}>
          <boxGeometry args={[1, 1, 1]} />
        </mesh>
      </Canvas>
    </div>
  );
}

interface Snap {
  main?: string;
  online?: boolean;
  mic_amp?: number;
  tts_amp?: number;
  last_wake?: string | null;
  last_utterance?: string | null;
}

export function DebugHud() {
  const { mode } = useMode();
  const [sse, setSse] = useState("init");
  const [events, setEvents] = useState(0);
  const [lastAt, setLastAt] = useState("");
  const [snap, setSnap] = useState<Snap>({});
  // Track transitions so we can see them after the fact, not just the
  // momentary state. Captures the last 8 distinct `main` values.
  const [mainHistory, setMainHistory] = useState<string[]>([]);
  const [maxMicAmp, setMaxMicAmp] = useState(0);
  const [maxTtsAmp, setMaxTtsAmp] = useState(0);

  useEffect(() => {
    let cancelled = false;
    let source: EventSource | null = null;

    fetch("/api/status", { cache: "no-store" })
      .then((r) => r.json())
      .then((d) => { if (!cancelled) { setSnap(d); setSse((s) => s === "init" ? "fetched" : s); } })
      .catch(() => { if (!cancelled) setSse("fetch-fail"); });

    try {
      source = new EventSource("/api/status/events");
      source.addEventListener("open", () => { if (!cancelled) setSse("open"); });
      source.addEventListener("status", (e: MessageEvent) => {
        if (cancelled) return;
        try {
          const data = JSON.parse(e.data) as Snap;
          setSnap(data);
          setEvents((n) => n + 1);
          setLastAt(new Date().toLocaleTimeString());
          setSse("open");
          if (data.main) {
            setMainHistory((h) =>
              h[h.length - 1] === data.main ? h : [...h.slice(-7), data.main!],
            );
          }
          if (typeof data.mic_amp === "number") {
            setMaxMicAmp((m) => Math.max(m, data.mic_amp!));
          }
          if (typeof data.tts_amp === "number") {
            setMaxTtsAmp((m) => Math.max(m, data.tts_amp!));
          }
        } catch {}
      });
      source.addEventListener("error", () => { if (!cancelled) setSse("error"); });
    } catch (err) {
      setSse("ctor-fail: " + (err as Error).message);
    }

    return () => {
      cancelled = true;
      try { source?.close(); } catch {}
    };
  }, []);

  return (
    <div
      style={{
        position: "fixed",
        top: 8,
        right: 8,
        padding: "10px 14px",
        background: "rgba(0,0,0,0.85)",
        color: "#74e6fb",
        font: "13px/1.5 monospace",
        border: "2px solid #74e6fb",
        borderRadius: 6,
        zIndex: 99999,
        whiteSpace: "pre",
        pointerEvents: "auto",
      }}
    >
      {`── DEBUG HUD ──
SSE state : ${sse}
events    : ${events}
last at   : ${lastAt || "—"}
ui mode   : ${mode}
main      : ${snap.main ?? "—"}
online    : ${String(snap.online ?? "—")}
mic_amp   : ${(snap.mic_amp ?? 0).toFixed(3)}  (peak ${maxMicAmp.toFixed(3)})
tts_amp   : ${(snap.tts_amp ?? 0).toFixed(3)}  (peak ${maxTtsAmp.toFixed(3)})
history   : ${mainHistory.join(" → ") || "—"}
utterance : ${(snap.last_utterance ?? "—").slice(0, 30)}
`}
      <TestCanvas />
    </div>
  );
}
