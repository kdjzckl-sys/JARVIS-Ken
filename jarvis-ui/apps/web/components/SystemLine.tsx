"use client";

import { useAgentEvents } from "@/hooks/useAgentEvents";
import { AGENT_CODENAMES } from "@/config/agents";

/**
 * One live status line for the HUD: how many agents exist, how many are working
 * or in error, and whether the event bus is connected. Reads the same ws bus the
 * orb scene does, so it stays honest — bus offline ⇒ "all idle" reads true to
 * what the page can actually see.
 */
export function SystemLine() {
  const { agents, busConnected } = useAgentEvents();
  const total = AGENT_CODENAMES.length;
  let working = 0;
  let errored = 0;
  for (const c of AGENT_CODENAMES) {
    const s = agents[c];
    if (s.kind === "dispatched") working++;
    else if (s.kind === "error") errored++;
  }

  const dotColor = errored > 0 ? "#ff5050" : working > 0 ? "var(--accent)" : "var(--accent-dim)";
  const status =
    errored > 0
      ? `${errored} error${errored > 1 ? "s" : ""}`
      : working > 0
        ? `${working} working`
        : "all idle";

  return (
    <div className="flex items-center gap-2 text-[11px] uppercase tracking-wide2 text-[var(--text-faint)]">
      <span
        className="inline-block h-1.5 w-1.5 rounded-full"
        style={{ background: dotColor, boxShadow: `0 0 6px ${dotColor}` }}
      />
      <span>
        {total} agents · {status}
      </span>
      <span className="text-[var(--text-faint)]/60">
        · bus {busConnected ? "live" : "offline"}
      </span>
    </div>
  );
}
