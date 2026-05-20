"use client";

import { ConversationProvider } from "@elevenlabs/react";
import { type ReactNode } from "react";

/**
 * Root provider for the ElevenLabs conversation. Wraps the whole page tree
 * so any descendant can call useConversation().
 *
 * agentId is read from NEXT_PUBLIC_ELEVENLABS_AGENT_ID. When it's missing,
 * we still mount the provider so hooks resolve cleanly — startSession()
 * will then fail with a useful error rather than crashing at mount.
 */
export function ConversationRoot({ children }: { children: ReactNode }) {
  const agentId = process.env.NEXT_PUBLIC_ELEVENLABS_AGENT_ID || "";

  return (
    <ConversationProvider agentId={agentId}>
      {children}
    </ConversationProvider>
  );
}
