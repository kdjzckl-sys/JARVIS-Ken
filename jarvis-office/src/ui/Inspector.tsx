import React, { useMemo } from "react";
import { useFleetStore } from "../jarvis/fleetStore";
import { useUiStore } from "../integration/store/uiStore";
import type { FleetEvent } from "../jarvis/types";
import { STATE_META, duration, money, relativeTime } from "./state";

/**
 * What the selected agent is, is doing, and last did.
 *
 * Every field here is something JARVIS wrote to disk. Nothing is summarised or
 * inferred — if the usage log has no cost for a run, this shows no cost.
 */
export const Inspector: React.FC = () => {
  const index = useUiStore((s) => s.selectedNpcIndex);
  const setSelected = useUiStore((s) => s.setSelectedNpc);
  const agent = useFleetStore((s) => (index === null ? undefined : s.byIndex[index]));
  // Select the stable slice and filter in a memo. Returning a fresh array from
  // the selector re-fires the subscription on every render — React #185.
  const allEvents = useFleetStore((s) => s.feed?.events);
  const events = useMemo<FleetEvent[]>(() => {
    if (!agent || !allEvents) return [];
    return allEvents.filter((e) => e.from === agent.codename || e.to === agent.codename).slice(0, 8);
  }, [allEvents, agent?.codename]);

  if (index === null || !agent) return null;
  const meta = STATE_META[agent.state];

  return (
    <aside className="flex w-80 shrink-0 flex-col border-l border-white/5 bg-zinc-950">
      <header className="flex items-start gap-3 border-b border-white/5 px-4 py-3">
        <span className="mt-1 h-8 w-1 shrink-0 rounded-full" style={{ backgroundColor: agent.color }} />
        <div className="min-w-0 flex-1">
          <h2 className="truncate text-sm font-medium text-zinc-100">{agent.label}</h2>
          <p className="truncate text-[11px] text-zinc-500">{agent.role || agent.codename}</p>
        </div>
        <button
          onClick={() => setSelected(null)}
          className="text-zinc-600 transition-colors hover:text-zinc-300"
          aria-label="Close"
        >
          ✕
        </button>
      </header>

      <div className="min-h-0 flex-1 space-y-5 overflow-y-auto px-4 py-4">
        <div>
          <div className={`flex items-center gap-2 text-xs font-medium ${meta.text}`}>
            <span className={`h-1.5 w-1.5 rounded-full ${meta.dot}`} />
            {meta.label}
          </div>
          {agent.detail && (
            <p className="mt-1.5 text-[11px] leading-relaxed text-zinc-400">{agent.detail}</p>
          )}
        </div>

        {agent.description && (
          <Section title="Brief">
            <p className="text-[11px] leading-relaxed text-zinc-400">{agent.description}</p>
          </Section>
        )}

        <Section title="Last run">
          <dl className="space-y-1 text-[11px]">
            <Row label="When" value={relativeTime(agent.lastRun)} />
            <Row label="Result" value={agent.lastStatus ?? "—"} />
            <Row label="Cost" value={money(agent.lastCost)} />
            <Row label="Turns" value={agent.lastTurns ? String(agent.lastTurns) : "—"} />
            <Row label="Duration" value={duration(agent.lastDurationMs)} />
          </dl>
          {agent.lastBrief && (
            <p className="mt-2 break-all font-mono text-[10px] leading-relaxed text-zinc-600">
              {agent.lastBrief}
            </p>
          )}
        </Section>

        <Section title="Today">
          <dl className="space-y-1 text-[11px]">
            <Row label="Runs" value={String(agent.runsToday)} />
            <Row label="Spend" value={money(agent.spendToday)} />
          </dl>
        </Section>

        {events.length > 0 && (
          <Section title="Bus traffic">
            <ul className="space-y-2">
              {events.map((e) => (
                <EventRow key={e.id} event={e} codename={agent.codename} />
              ))}
            </ul>
          </Section>
        )}
      </div>
    </aside>
  );
};

const Section: React.FC<{ title: string; children: React.ReactNode }> = ({ title, children }) => (
  <section>
    <h3 className="mb-1.5 text-[10px] uppercase tracking-widest text-zinc-600">{title}</h3>
    {children}
  </section>
);

const Row: React.FC<{ label: string; value: string }> = ({ label, value }) => (
  <div className="flex justify-between gap-3">
    <dt className="text-zinc-600">{label}</dt>
    <dd className="truncate text-right tabular-nums text-zinc-300">{value}</dd>
  </div>
);

const EventRow: React.FC<{ event: FleetEvent; codename: string }> = ({ event, codename }) => {
  const outbound = event.from === codename;
  return (
    <li className="border-l border-white/10 pl-2.5">
      <div className="flex items-baseline justify-between gap-2 text-[10px]">
        <span className="text-zinc-400">
          {outbound ? `→ ${event.to || "—"}` : `← ${event.from || "—"}`}
        </span>
        <span className="shrink-0 text-zinc-600">{relativeTime(event.ts)}</span>
      </div>
      {event.task && (
        <p className="mt-0.5 line-clamp-3 text-[10px] leading-relaxed text-zinc-500">{event.task}</p>
      )}
    </li>
  );
};
