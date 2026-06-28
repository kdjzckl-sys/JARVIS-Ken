"use client";

import { useEffect, useState } from "react";
import type { AgentActivity } from "@/lib/agentsActivity";

const DOT: Record<string, string> = {
  thinking: "var(--accent)",
  error: "var(--urgent)",
  idle: "rgba(233,231,225,0.28)",
};

/**
 * AI OPS · FLEET — live status of the agent roster. Counts by state + a compact
 * grid of codename chips with status dots. Polls /api/agents (same source the
 * dashboard cards use).
 */
export function AgentFleetPanel() {
  const [agents, setAgents] = useState<AgentActivity[]>([]);

  useEffect(() => {
    let cancel = false;
    const tick = async () => {
      try {
        const r = await fetch("/api/agents", { cache: "no-store" });
        if (r.ok) {
          const d = (await r.json()) as { agents?: AgentActivity[] };
          if (!cancel && d.agents) setAgents(d.agents);
        }
      } catch {
        /* keep last */
      }
    };
    const id = window.setInterval(tick, 4000);
    tick();
    return () => {
      cancel = true;
      window.clearInterval(id);
    };
  }, []);

  if (agents.length === 0) return null;
  const working = agents.filter((a) => a.state === "thinking").length;
  const errored = agents.filter((a) => a.state === "error").length;
  const idle = agents.length - working - errored;

  return (
    <div className="cmd-panel p-3">
      <div className="mb-2 flex items-center justify-between">
        <span className="cmd-head flex items-center gap-2">
          <span className="live-dot" /> AI Ops · Fleet
        </span>
        <span className="text-[10px] tabular-nums text-[var(--text-dim)]">{agents.length} agents</span>
      </div>
      <div className="mb-2 flex gap-3 text-[10px] uppercase tracking-wide2">
        <span className="text-accent">{working} live</span>
        <span className="text-[var(--text-faint)]">{idle} idle</span>
        {errored > 0 && <span className="text-[var(--urgent)]">{errored} err</span>}
      </div>
      <div className="grid grid-cols-2 gap-x-3 gap-y-1">
        {agents.map((a) => (
          <div key={a.codename} className="flex items-center gap-1.5 overflow-hidden">
            <span
              className="h-1.5 w-1.5 shrink-0 rounded-full"
              style={{
                background: DOT[a.state] ?? DOT.idle,
                boxShadow: a.state === "thinking" ? "0 0 6px var(--accent)" : undefined,
              }}
            />
            <span className="truncate text-[11px] text-[var(--text-dim)]">{a.label || a.codename}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
