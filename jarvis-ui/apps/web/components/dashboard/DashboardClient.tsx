"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { AgentCard } from "./AgentCard";
import { AgentPromptBox } from "./AgentPromptBox";
import { KpiPanel } from "./KpiPanel";
import { DeliverabilityTile } from "./DeliverabilityTile";
import type { AgentActivity } from "@/lib/agentsActivity";
import type { KpiBoard } from "@/lib/kpis";
import type { DeliverabilityReport } from "@/lib/deliverability";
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
  initialKpis = [],
  initialDeliverability = null,
}: {
  business: Business;
  label: string;
  initial: AgentActivity[];
  initialKpis?: KpiBoard[];
  initialDeliverability?: DeliverabilityReport | null;
}) {
  const [agents, setAgents] = useState<AgentActivity[]>(initial);
  const [kpis, setKpis] = useState<KpiBoard[]>(initialKpis);
  const [deliverability, setDeliverability] = useState<DeliverabilityReport | null>(
    initialDeliverability,
  );
  // Deliverability is BMW-only — currently just Auctus has an outreach domain.
  const showDeliverability = business === "auctus";
  // Kenny's Markets domain links straight through to his live terminal.
  const showTerminal = business === "markets";

  useEffect(() => {
    let cancelled = false;
    const tick = async () => {
      try {
        const [aRes, kRes, dRes] = await Promise.all([
          fetch(`/api/agents?business=${business}`, { cache: "no-store" }),
          fetch(`/api/kpis?business=${business}`, { cache: "no-store" }),
          showDeliverability
            ? fetch(`/api/deliverability?business=${business}`, { cache: "no-store" })
            : Promise.resolve(null),
        ]);
        if (aRes.ok) {
          const data = (await aRes.json()) as { agents?: AgentActivity[] };
          if (!cancelled && data.agents) setAgents(data.agents);
        }
        if (kRes.ok) {
          const data = (await kRes.json()) as { boards?: KpiBoard[] };
          if (!cancelled && data.boards) setKpis(data.boards);
        }
        if (dRes && dRes.ok) {
          const data = (await dRes.json()) as { report?: DeliverabilityReport | null };
          if (!cancelled) setDeliverability(data.report ?? null);
        }
      } catch {
        // bus/file read hiccup — keep the last good snapshot
      }
    };
    const id = window.setInterval(tick, 4000);
    return () => {
      cancelled = true;
      window.clearInterval(id);
    };
  }, [business, showDeliverability]);

  // The Auctus tab shows both pipeline funnels as board.md-sourced KpiPanels —
  // Auctus B2B and D2D field sales (see getKpiBoardsForBusiness). Each panel's
  // title links to the interactive /pipeline board. No funnel is filtered out.
  const kpiPanels = kpis;
  const hasPanels = kpiPanels.length > 0;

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
        <div className="flex items-center gap-4">
          {showTerminal ? (
            <Link
              href="/markets"
              className="text-accent text-[12px] uppercase tracking-wide2 hover:underline"
            >
              terminal ›
            </Link>
          ) : null}
          <Link
            href="/pipeline"
            className="text-[12px] uppercase tracking-wide2 text-[var(--text-dim)] hover:text-accent"
          >
            pipeline ›
          </Link>
          <Link
            href="/"
            className="text-[12px] uppercase tracking-wide2 text-[var(--text-dim)] hover:text-accent"
          >
            orb ›
          </Link>
        </div>
      </header>

      <section className="flex-1 overflow-y-auto px-8 pb-4">
        {hasPanels || showDeliverability ? (
          <div className="mb-4 grid grid-cols-1 gap-3 lg:grid-cols-2">
            {kpiPanels.map((b) => (
              <KpiPanel key={b.key} board={b} />
            ))}
            {showDeliverability ? <DeliverabilityTile report={deliverability} /> : null}
          </div>
        ) : null}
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
