"use client";

import { createContext, useCallback, useContext, useEffect, useState } from "react";
import { useSound } from "./SoundManager";

export type Mode = "operator" | "theater";

interface Ctx {
  mode: Mode;
  toggle: () => void;
  setMode: (m: Mode) => void;
}

const ModeContext = createContext<Ctx | null>(null);

const STORAGE_KEY = "jarvis-mode";

export function ModeProvider({ children }: { children: React.ReactNode }) {
  // Default to theater until we read storage (avoids theme flash).
  const [mode, setModeState] = useState<Mode>("theater");
  const [hydrated, setHydrated] = useState(false);
  const { play } = useSound();

  useEffect(() => {
    try {
      const stored = localStorage.getItem(STORAGE_KEY);
      if (stored === "theater" || stored === "operator") {
        setModeState(stored);
      }
    } catch {
      /* ignore */
    }
    setHydrated(true);
  }, []);

  // Reflect onto <html data-mode="…"> so CSS vars cascade everywhere.
  useEffect(() => {
    if (!hydrated) return;
    document.documentElement.setAttribute("data-mode", mode);
    try {
      localStorage.setItem(STORAGE_KEY, mode);
    } catch {
      /* ignore */
    }
  }, [mode, hydrated]);

  const setMode = useCallback((m: Mode) => setModeState(m), []);
  const toggle = useCallback(
    () => setModeState((m) => (m === "operator" ? "theater" : "operator")),
    [],
  );

  // Global keybind: backtick toggles, escape closes nothing here.
  useEffect(() => {
    function onKey(e: KeyboardEvent) {
      if (e.target instanceof HTMLElement) {
        const tag = e.target.tagName;
        if (tag === "INPUT" || tag === "TEXTAREA" || e.target.isContentEditable) {
          return;
        }
      }
      if (e.key === "`") {
        e.preventDefault();
        toggle();
        play("toggle");
      }
    }
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [toggle, play]);

  return (
    <ModeContext.Provider value={{ mode, toggle, setMode }}>
      {children}
    </ModeContext.Provider>
  );
}

export function useMode() {
  const ctx = useContext(ModeContext);
  if (!ctx) throw new Error("useMode must be used within ModeProvider");
  return ctx;
}
