/**
 * The contract between the feed server and the floor. Mirrors what
 * `server.mjs` emits from `/api/office` — nothing here is invented client-side.
 */

/** What an agent is doing right now, derived from disk. Drives the animation. */
export type FleetState =
  | "running" // a live process holds its lock
  | "dispatched" // sent work on the bus, hasn't reported back
  | "blocked" // waiting on an answer only Kenneth can give
  | "stalled" // died holding its lock — the silent-failure case
  | "done" // finished within the last few minutes
  | "cached" // answered from the result cache, spent nothing
  | "skipped" // declined to run (budget cap, gate)
  | "error" // last run failed
  | "idle"; // nothing to report

export interface FleetAgent {
  codename: string;
  label: string;
  business: string;
  color: string;
  role: string;
  description: string;

  state: FleetState;
  /** Human-readable one-liner for the current state. */
  detail: string;
  /** When the current state began (epoch ms), when that's knowable. */
  since: number | null;

  lastRun: number | null;
  lastStatus: string | null;
  lastBrief: string | null;
  lastCost: number;
  lastTurns: number;
  lastDurationMs: number;
  spendToday: number;
  runsToday: number;
}

export interface FleetEvent {
  id: string;
  ts: number;
  from: string;
  to: string;
  type: string;
  status: string | null;
  task: string;
  brief: string | null;
}

export interface OfficeFeed {
  ts: number;
  daemon: { online: boolean; main: string | null };
  agents: FleetAgent[];
  events: FleetEvent[];
  stats: {
    total: number;
    running: number;
    dispatched: number;
    blocked: number;
    stalled: number;
    spendToday: number;
  };
}

/** States that mean "this agent is actively holding work right now". */
export const ACTIVE_STATES: ReadonlySet<FleetState> = new Set<FleetState>([
  "running",
  "dispatched",
  "blocked",
  "stalled",
]);
