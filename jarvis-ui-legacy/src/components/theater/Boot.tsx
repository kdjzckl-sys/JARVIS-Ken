"use client";

import { useMode } from "../ModeProvider";
import { useEffect, useState } from "react";

/**
 * Brief, skippable "JARVIS online" overlay when entering theater mode.
 * Plays exactly once per mode-flip, gated on a session flag so it doesn't
 * fire on every page navigation.
 */
export function Boot() {
  const { mode } = useMode();
  const [show, setShow] = useState(false);

  useEffect(() => {
    if (mode !== "theater") {
      setShow(false);
      return;
    }
    try {
      if (sessionStorage.getItem("jarvis-booted") === "1") return;
      sessionStorage.setItem("jarvis-booted", "1");
    } catch {
      /* ignore */
    }
    setShow(true);
    const id = setTimeout(() => setShow(false), 1100);
    return () => clearTimeout(id);
  }, [mode]);

  if (!show) return null;

  return (
    <div
      onClick={() => setShow(false)}
      className="pointer-events-auto fixed inset-0 z-50 grid place-items-center bg-[#02060b]/70 backdrop-blur-sm"
      role="status"
    >
      <div className="flex flex-col items-center gap-3">
        <div className="relative">
          <div className="h-20 w-20 rounded-full border border-[color:var(--accent-edge)] animate-ring-spin" />
          <div className="absolute inset-2 rounded-full border border-dashed border-[color:var(--accent-edge)]/60 animate-ring-spin-rev" />
          <div className="absolute inset-0 grid place-items-center">
            <span className="reactor scale-[2]" />
          </div>
        </div>
        <p className="font-mono text-[11px] tracking-[0.42em] text-[color:var(--accent)] uppercase animate-data-tick">
          JARVIS · online
        </p>
        <p className="font-mono text-[9.5px] tracking-[0.32em] text-[color:var(--fg-faint)] uppercase">
          click to skip
        </p>
      </div>
    </div>
  );
}
