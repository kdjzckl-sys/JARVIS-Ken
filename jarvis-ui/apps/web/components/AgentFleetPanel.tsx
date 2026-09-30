"use client";

import { useEffect, useState } from "react";
import type { AgentActivity } from "@/lib/agentsActivity";
import { AGENT_PALETTES } from "@/lib/agentPalette";

/** Each agent keeps its own brand color on the dot (per Kenneth); state drives
 *  brightness/glow. Error overrides to the urgent red.
 *
 *  The orb sixteen have a derived four-tone palette (AGENT_PALETTES); every
 *  other agent carries its colour on the payload from ALL_AGENT_META, so the
 *  support roster gets real identity colours rather than a wall of grey. */
function dotStyle(codename: string, state: string, fallback: string): React.CSSProperties {
  if (state === "error") return { background: "var(--urgent)", boxShadow: "0 0 6px var(--urgent)" };
  const core =
    AGENT_PALETTES[codename as keyof typeof AGENT_PALETTES]?.core ?? fallback ?? "#9aa0a6";
  if (state === "thinking") return { background: core, boxShadow: `0 0 7px ${core}` };
  return { background: core, opacity: 0.5 }; // idle — its color, dimmed
}

/**
 * AI OPS · FLEET — live status of the agent roster. Counts by state + a compact
 * grid of codename chips with status dots. Polls /api/agents (same source the
 * dashboard cards use).
 *
 * The roster is the FULL fleet — every `.claude/agents/*.md` persona, not just
 * the sixteen with an orbital slot — so build/ops agents (stark, dyno, chairman,
 * the outbound channel drafters, pirate, ...) are visible here too. That's ~32
 * rows, so the grid scrolls inside a bounded box instead of pushing the panels
 * below it off-screen.
 */
export function AgentFleetPanel({
  only,
  title = "AI Ops · Fleet",
}: {
  /** Restrict the grid to these codenames (an OS roster). Home passes nothing. */
  only?: string[];
  title?: string;
} = {}) {
  const [all, setAgents] = useState<AgentActivity[]>([]);
  const agents = only ? all.filter((a) => only.includes(a.codename)) : all;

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
    <div className="cmd-panel shrink-0 p-2.5">
      <div className="mb-1.5 flex items-center justify-between">
        <span className="cmd-head flex items-center gap-2">
          <span className="live-dot" /> {title}
        </span>
        <span className="flex gap-2 text-[10px] uppercase tracking-wide2">
          <span className="text-[var(--text-faint)]">{agents.length}</span>
          <span className="text-accent">{working} live</span>
          <span className="text-[var(--text-faint)]">{idle} idle</span>
          {errored > 0 && <span className="text-[var(--urgent)]">{errored} err</span>}
        </span>
      </div>
      <div className="max-h-[168px] overflow-y-auto pr-1">
        <div className="grid grid-cols-3 gap-x-2 gap-y-0.5">
          {agents.map((a) => (
            <div
              key={a.codename}
              className="flex items-center gap-1.5 overflow-hidden"
              title={`${a.label || a.codename} — ${a.role}${a.lastRun ? ` · last run ${a.lastRun}` : " · no runs yet"}`}
            >
              <span
                className="h-1.5 w-1.5 shrink-0 rounded-full"
                style={dotStyle(a.codename, a.state, a.color)}
              />
              <span className="truncate text-[10px] text-[var(--text-dim)]">{a.label || a.codename}</span>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
