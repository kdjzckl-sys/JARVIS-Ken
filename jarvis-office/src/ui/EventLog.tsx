import React from "react";
import { useFleetStore } from "../jarvis/fleetStore";
import { useUiStore } from "../integration/store/uiStore";
import { indexOfAgent } from "../data/agents";
import { relativeTime } from "./state";

const TYPE_LABEL: Record<string, string> = {
  "agent.dispatch": "dispatched",
  "agent.dispatch_result": "ack",
  "agent.escalate": "escalated",
  "agent.question": "asked",
  "agent.reply": "replied",
};

/**
 * The bus, newest first — who handed work to whom.
 *
 * This is the "why is that character walking over there" panel. It reads the
 * same `agent-bus.jsonl` the fleet actually coordinates through, so the log and
 * the floor can't disagree.
 */
export const EventLog: React.FC = () => {
  // Select the array itself, never a fresh `?? []` — a new reference on every
  // read makes the store subscription re-render forever (React #185).
  const events = useFleetStore((s) => s.feed?.events);
  const setSelected = useUiStore((s) => s.setSelectedNpc);

  return (
    <section className="flex h-44 shrink-0 flex-col border-t border-white/5 bg-zinc-950">
      <h3 className="px-4 py-2 text-[10px] uppercase tracking-widest text-zinc-600">Bus</h3>
      <div className="min-h-0 flex-1 overflow-y-auto px-4 pb-3">
        {!events?.length && <p className="text-[11px] text-zinc-600">No traffic on the bus.</p>}
        <ul className="space-y-1.5">
          {(events ?? []).slice(0, 60).map((e) => (
            <li key={e.id} className="flex items-baseline gap-2 text-[11px]">
              <span className="w-14 shrink-0 tabular-nums text-zinc-600">{relativeTime(e.ts)}</span>
              <button
                onClick={() => setSelected(indexOfAgent(e.from) ?? null)}
                className="shrink-0 text-zinc-300 transition-colors hover:text-white"
              >
                {e.from || "—"}
              </button>
              <span className="shrink-0 text-zinc-600">{TYPE_LABEL[e.type] ?? e.type}</span>
              {e.to && (
                <button
                  onClick={() => setSelected(indexOfAgent(e.to) ?? null)}
                  className="shrink-0 text-zinc-300 transition-colors hover:text-white"
                >
                  {e.to}
                </button>
              )}
              {e.task && <span className="truncate text-zinc-600">— {e.task}</span>}
            </li>
          ))}
        </ul>
      </div>
    </section>
  );
};
