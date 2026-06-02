"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { AgentCard } from "./AgentCard";
import { AgentPromptBox } from "./AgentPromptBox";
import type { AgentActivity } from "@/lib/agentsActivity";
import type { Business } from "@/config/agents";

/**
 * One business dashboard: the grid of agent cards (polled live every 4s) plus
 * the voice-to-prompt box scoped to this business's agents. Seeded with the
 * server-rendered snapshot so the page is never blank on first paint.
 */
export function DashboardClient({
  business,
  label,
  initial,
}: {
  business: Business;
  label: string;
  initial: AgentActivity[];
}) {
  const [agents, setAgents] = useState<AgentActivity[]>(initial);

  useEffect(() => {
    let cancelled = false;
    const tick = async () => {
      try {
        const r = await fetch(`/api/agents?business=${business}`, {
          cache: "no-store",
        });
        if (!r.ok) return;
        const data = (await r.json()) as { agents?: AgentActivity[] };
        if (!cancelled && data.agents) setAgents(data.agents);
      } catch {
        // bus/file read hiccup — keep the last good snapshot
      }
    };
    const id = window.setInterval(tick, 4000);
    return () => {
      cancelled = true;
      window.clearInterval(id);
    };
  }, [business]);

  const options = agents.map((a) => ({ codename: a.codename, label: a.label }));

  return (
    <main className="flex h-screen w-screen flex-col overflow-hidden">
      <header className="flex items-center justify-between px-8 py-4">
        <div className="flex items-baseline gap-3">
          <Link
            href="/dash"
            className="text-[12px] uppercase tracking-wide2 text-[var(--text-dim)] hover:text-accent"
          >
            ‹ dashboards
          </Link>
          <h1 className="text-accent text-[18px] font-medium tracking-wide2 uppercase">
            {label}
          </h1>
          <span className="text-[11px] text-[var(--text-faint)]">
            {agents.length} agents
          </span>
        </div>
        <Link
          href="/"
          className="text-[12px] uppercase tracking-wide2 text-[var(--text-dim)] hover:text-accent"
        >
          orb ›
        </Link>
      </header>

      <section className="flex-1 overflow-y-auto px-8 pb-4">
        <div className="grid grid-cols-1 gap-3 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4">
          {agents.map((a) => (
            <AgentCard key={a.codename} a={a} />
          ))}
        </div>
      </section>

      <footer className="px-8 py-4">
        <AgentPromptBox agents={options} />
      </footer>
    </main>
  );
}
