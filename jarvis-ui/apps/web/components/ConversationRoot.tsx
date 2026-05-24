"use client";

import {
  createContext,
  useCallback,
  useContext,
  useState,
  type ReactNode,
} from "react";

export type Speaker = "user" | "ai";

export interface TranscriptTurn {
  id: number;
  speaker: Speaker;
  text: string;
}

interface TranscriptContextValue {
  turns: TranscriptTurn[];
  addTurn: (speaker: Speaker, text: string) => void;
  clear: () => void;
}

const TranscriptContext = createContext<TranscriptContextValue>({
  turns: [],
  addTurn: () => {},
  clear: () => {},
});

export function useTranscript(): TranscriptContextValue {
  return useContext(TranscriptContext);
}

/**
 * Transcript store for the locally-rebuilt orb.
 *
 * Previously this wrapped @elevenlabs/react's ConversationProvider and pulled
 * turns from the cloud agent's onMessage. The orb now runs fully local
 * (VAD → /transcribe → /respond → /speak), so there's no ElevenLabs provider —
 * OrbStage pushes turns in directly via addTurn() as STT and the brain
 * produce them. Keeps the last 16 turns; Transcript renders the tail.
 */
export function ConversationRoot({ children }: { children: ReactNode }) {
  const [turns, setTurns] = useState<TranscriptTurn[]>([]);

  const addTurn = useCallback((speaker: Speaker, text: string) => {
    if (!text.trim()) return;
    setTurns((prev) => {
      const next: TranscriptTurn = {
        id: prev.length ? prev[prev.length - 1].id + 1 : 1,
        speaker,
        text,
      };
      const merged = [...prev, next];
      return merged.length > 16 ? merged.slice(merged.length - 16) : merged;
    });
  }, []);

  const clear = useCallback(() => setTurns([]), []);

  return (
    <TranscriptContext.Provider value={{ turns, addTurn, clear }}>
      {children}
    </TranscriptContext.Provider>
  );
}
