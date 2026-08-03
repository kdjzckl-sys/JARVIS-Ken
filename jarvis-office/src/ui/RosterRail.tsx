import React, { useMemo } from "react";
import { useFleetStore } from "../jarvis/fleetStore";
import { useUiStore } from "../integration/store/uiStore";
import { indexOfAgent } from "../data/agents";
import { ZONES, zoneIdFor, type ZoneId } from "../data/zones";
import type { FleetAgent } from "../jarvis/types";
import { STATE_META, money, relativeTime } from "./state";

/**
 * Every agent in the fleet, grouped the way the floor is.
 *
 * The floor shows what's happening; this shows what exists. An agent that has
 * been idle for a week is invisible in a 3D crowd but obvious here, which is
 * the whole point of keeping both — and grouping the two the same way means a
 * heading here and a wing out there are the same thing. Clicking a heading
 * parks the camera over that area, which on a 36×37.5 m floor is the fastest
 * way to get anywhere.
 */
export const RosterRail: React.FC = () => {
  const feed = useFleetStore((s) => s.feed);
  const selected = useUiStore((s) => s.selectedNpcIndex);
  const focusedZone = useUiStore((s) => s.focusedZone);
  const setSelected = useUiStore((s) => s.setSelectedNpc);
  const setFocusedZone = useUiStore((s) => s.setFocusedZone);

  const groups = useMemo(() => {
    const byZone = new Map<ZoneId, FleetAgent[]>();
    for (const agent of feed?.agents ?? []) {
      const zone = zoneIdFor(agent.codename, agent.business);
      const list = byZone.get(zone);
      if (list) list.push(agent);
      else byZone.set(zone, [agent]);
    }
    return ZONES.filter((z) => byZone.has(z.id)).map((zone) => ({
      zone,
      agents: byZone.get(zone.id)!,
    }));
  }, [feed]);

  if (!feed) return null;

  return (
    <aside className="flex w-64 shrink-0 flex-col border-r border-white/5 bg-zinc-950">
      <div className="flex items-center justify-between px-4 py-3 text-[10px] uppercase tracking-widest text-zinc-500">
        <span>Fleet</span>
        <span>{feed.agents.length}</span>
      </div>
      <div className="min-h-0 flex-1 overflow-y-auto pb-6">
        {groups.map(({ zone, agents }) => {
          const isFocused = focusedZone === zone.id;
          const working = agents.filter((a) => a.state !== "idle").length;
          return (
            <section key={zone.id} className="mb-1">
              <button
                onClick={() => setFocusedZone(isFocused ? null : zone.id)}
                title={zone.sublabel}
                className={[
                  "sticky top-0 z-10 flex w-full items-center gap-2 px-4 py-1.5 text-left backdrop-blur transition-colors",
                  isFocused ? "bg-white/10" : "bg-zinc-950/95 hover:bg-white/5",
                ].join(" ")}
              >
                <span
                  className="h-2 w-2 shrink-0 rounded-[2px]"
                  style={{ backgroundColor: zone.accent }}
                />
                <span className="flex-1 truncate text-[10px] font-medium uppercase tracking-wider text-zinc-500">
                  {zone.label}
                </span>
                <span className="shrink-0 text-[10px] tabular-nums text-zinc-600">
                  {working > 0 ? `${working}/${agents.length}` : agents.length}
                </span>
              </button>
              {agents.map((agent) => {
                const index = indexOfAgent(agent.codename);
                const meta = STATE_META[agent.state];
                const isSelected = index !== undefined && index === selected;
                return (
                  <button
                    key={agent.codename}
                    onClick={() => setSelected(isSelected ? null : (index ?? null))}
                    className={[
                      "flex w-full items-center gap-2.5 px-4 py-1.5 text-left transition-colors",
                      isSelected ? "bg-white/10" : "hover:bg-white/5",
                    ].join(" ")}
                  >
                    <span
                      className="h-4 w-1 shrink-0 rounded-full"
                      style={{ backgroundColor: agent.color }}
                    />
                    <span className="min-w-0 flex-1">
                      <span className="block truncate text-[13px] text-zinc-200">{agent.label}</span>
                      <span className={`block truncate text-[10px] ${meta.text}`}>
                        {agent.state === "idle" ? `last run ${relativeTime(agent.lastRun)}` : meta.label}
                      </span>
                    </span>
                    {agent.spendToday > 0 && (
                      <span className="shrink-0 text-[10px] tabular-nums text-zinc-600">
                        {money(agent.spendToday)}
                      </span>
                    )}
                    <span className={`h-1.5 w-1.5 shrink-0 rounded-full ${meta.dot}`} />
                  </button>
                );
              })}
            </section>
          );
        })}
      </div>
    </aside>
  );
};
