"use client";

import { ConversationProvider } from "@elevenlabs/react";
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
  clear: () => void;
}

const TranscriptContext = createContext<TranscriptContextValue>({
  turns: [],
  clear: () => {},
});

export function useTranscript(): TranscriptContextValue {
  return useContext(TranscriptContext);
}

/**
 * Root provider for the ElevenLabs conversation + the local transcript store.
 *
 * agentId comes from NEXT_PUBLIC_ELEVENLABS_AGENT_ID; missing-id still mounts
 * cleanly — startSession just warns until set.
 *
 * Transcript: we keep the last 16 turns (more than enough for the visible
 * window; older ones get pruned). When the session ends, we clear.
 */
export function ConversationRoot({ children }: { children: ReactNode }) {
  const agentId = process.env.NEXT_PUBLIC_ELEVENLABS_AGENT_ID || "";
  const [turns, setTurns] = useState<TranscriptTurn[]>([]);

  const handleMessage = useCallback(
    (payload: { message: string; source: Speaker }) => {
      if (!payload.message?.trim()) return;
      setTurns((prev) => {
        const next: TranscriptTurn = {
          id: prev.length ? prev[prev.length - 1].id + 1 : 1,
          speaker: payload.source,
          text: payload.message,
        };
        const merged = [...prev, next];
        return merged.length > 16 ? merged.slice(merged.length - 16) : merged;
      });
    },
    [],
  );

  const handleDisconnect = useCallback(() => {
    // Per spec: transcript clears ~3s after the session ends.
    window.setTimeout(() => setTurns([]), 3000);
  }, []);

  const clear = useCallback(() => setTurns([]), []);

  return (
    <TranscriptContext.Provider value={{ turns, clear }}>
      <ConversationProvider
        agentId={agentId}
        onMessage={handleMessage}
        onDisconnect={handleDisconnect}
      >
        {children}
      </ConversationProvider>
    </TranscriptContext.Provider>
  );
}
