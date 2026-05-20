"use client";

import { useConversationClientTool } from "@elevenlabs/react";

/**
 * Registers JARVIS's client tools with the ElevenLabs conversation. These
 * handlers run in the browser when the agent calls a tool — no public URL,
 * no server webhook. Each handler hits its own Next.js API route on the
 * same machine, which reads the local vault filesystem.
 *
 * For these tools to actually fire, the ElevenLabs agent (in your dashboard)
 * must declare matching tool definitions. See README §"ElevenLabs setup".
 *
 * Vault tools:
 *  - read_compass()                    → the raw compass.md
 *  - read_today()                      → the raw today.md
 *  - read_area_state(area: string)     → areas/<area>/state.md
 */
export function ClientTools() {
  useConversationClientTool("read_compass", async () => {
    const res = await fetch("/api/vault/compass", { cache: "no-store" });
    if (!res.ok) return "Compass unavailable.";
    const { raw } = (await res.json()) as { raw: string | null };
    return raw ?? "Compass file is empty.";
  });

  useConversationClientTool("read_today", async () => {
    const res = await fetch("/api/vault/today", { cache: "no-store" });
    if (!res.ok) return "Today's focus contract unavailable.";
    const { raw } = (await res.json()) as { raw: string | null };
    return raw ?? "No focus contract for today yet.";
  });

  useConversationClientTool(
    "read_area_state",
    async (params: { area?: string }) => {
      const area = params?.area?.trim();
      if (!area) return "Missing area parameter.";
      const safe = encodeURI(area.replace(/^\/+|\/+$/g, ""));
      const res = await fetch(`/api/vault/area/${safe}`, { cache: "no-store" });
      if (!res.ok) return `No state file found for area "${area}".`;
      const { raw } = (await res.json()) as { raw: string | null };
      return raw ?? `Area "${area}" has no state yet.`;
    },
  );

  // dispatch_agent: agent name + task description. Returns a short
  // confirmation string the agent can speak ("Dispatched Mercedes on
  // construction-sector gap scan."). Validation lives in /api/dispatch.
  useConversationClientTool(
    "dispatch_agent",
    async (params: { agent_name?: string; task?: string }) => {
      const agent = params?.agent_name?.toLowerCase().trim();
      const task = params?.task?.trim();
      if (!agent) return "Missing agent_name.";
      if (!task) return "Missing task description.";

      try {
        const res = await fetch("/api/dispatch", {
          method: "POST",
          headers: { "content-type": "application/json" },
          body: JSON.stringify({ agent, task }),
        });
        const data = (await res.json()) as {
          ok: boolean;
          error?: string;
          correlationId?: string;
        };
        if (!data.ok) {
          return `Dispatch failed: ${data.error ?? "unknown error"}.`;
        }
        return `Dispatched ${agent} on: ${task}.`;
      } catch (err) {
        return `Dispatch failed: ${
          err instanceof Error ? err.message : String(err)
        }.`;
      }
    },
  );

  return null;
}
