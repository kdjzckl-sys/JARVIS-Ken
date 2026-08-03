/**
 * The floor's single source of truth: the last feed the server gave us,
 * indexed the way the 3D layer addresses characters.
 *
 * Nothing writes to this except the poller. The scene subscribes and reacts —
 * an agent's animation is a projection of its runtime state, never a thing the
 * UI decides on its own.
 */

import { create } from "zustand";
import { indexOfAgent } from "../data/agents";
import { ACTIVE_STATES, type FleetAgent, type FleetEvent, type OfficeFeed } from "./types";

interface FleetStore {
  feed: OfficeFeed | null;
  /** Live agents keyed by character index — the join to the GPU buffer. */
  byIndex: Record<number, FleetAgent>;
  /** Character indices currently holding work; the drivers stop wandering. */
  busy: Record<number, boolean>;
  /** Populated only when the feed itself is unreachable. */
  error: string | null;
  /** Feed timestamp of the last successful poll. */
  lastSyncAt: number | null;

  apply: (feed: OfficeFeed) => void;
  fail: (message: string) => void;
}

export const useFleetStore = create<FleetStore>()((set) => ({
  feed: null,
  byIndex: {},
  busy: {},
  error: null,
  lastSyncAt: null,

  apply: (feed) => {
    const byIndex: Record<number, FleetAgent> = {};
    const busy: Record<number, boolean> = {};
    for (const agent of feed.agents) {
      const index = indexOfAgent(agent.codename);
      if (index === undefined) continue; // roster changed under us; next poll fixes it
      byIndex[index] = agent;
      if (ACTIVE_STATES.has(agent.state)) busy[index] = true;
    }
    set({ feed, byIndex, busy, error: null, lastSyncAt: Date.now() });
  },

  fail: (message) => set({ error: message }),
}));

export function agentByIndex(index: number): FleetAgent | undefined {
  return useFleetStore.getState().byIndex[index];
}

export function isBusy(index: number): boolean {
  return Boolean(useFleetStore.getState().busy[index]);
}

/** Bus traffic involving a given agent, newest first. */
export function eventsFor(codename: string, limit = 12): FleetEvent[] {
  const feed = useFleetStore.getState().feed;
  if (!feed) return [];
  return feed.events.filter((e) => e.from === codename || e.to === codename).slice(0, limit);
}
