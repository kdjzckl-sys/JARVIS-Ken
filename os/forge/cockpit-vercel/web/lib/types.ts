// Shapes of a VALIDATED snapshot. Only ever applied after lib/validate.ts has
// passed the object against schema/snapshot.schema.json.

export type OsId = "torque" | "prism" | "outcry" | "anvil" | "ballast" | "kernel";
export type RunStatus = "ok" | "fail" | "timeout" | "skipped" | "budget";
export type LoopStatus = "ok" | "failed" | "killed" | "running" | "stale" | "never" | "deferred" | "pending" | "idle";
export type Lane = "cold-email" | "autoreply-email" | "autoreply-teams" | "linkedin-exec";
export type Category = "class" | "work" | "call" | "personal" | "other";

export type Section<T> = { source_ts: string; data: T } | { source_ts: null; data: null };

export type Fleet = {
  window_start: string;
  by_os: {
    os: OsId;
    runs: number;
    fails: number;
    cost_usd: number;
    hours: { ok: number; fail: number }[];
    agents: { agent: string; runs: number; fails: number; last_ts: string; last_status: RunStatus }[];
  }[];
};

export type Loops = {
  summary: Record<"total" | "ok" | "failed" | "killed" | "stale" | "running" | "never" | "deferred" | "pending" | "idle", number>;
  unlisted: { total: number; failing: number };
  items: { loop_id: string; os: OsId; last_status: LoopStatus; last_run: string | null; next_run: string | null; stale: boolean }[];
};

export type NorthStar = {
  items: { os: OsId; metric_id: string; value: number | null; target: number | null; source_ts: string | null }[];
};

export type Kpis = {
  instagram: { source_ts: string; reach: number | null; reels_posted: number | null } | null;
  pipeline: { source_ts: string; stages: { stage: string; count: number }[] } | null;
};

export type Brief = {
  generated_at: string;
  sections: number;
  stale_sections: number;
  missing_sections: number;
  needs_kenneth: number;
  sent_as_you: number;
};

export type Approvals = {
  queue: { lane: Lane; pending: number; oldest_pending_age_min: number | null }[] | null;
  escalations: { severity: "P0" | "P1" | "P2" | "P3"; count: number }[];
  questions: number;
};

export type Calendar = {
  window_start: string;
  window_end: string;
  conflicts_24h: number;
  blocks: { start: string; end: string; category: Category; conflict: boolean }[];
};

export type Markets = {
  fomc: {
    meeting: string;
    days_away: number;
    p_cut: number;
    p_hold: number;
    p_hike: number;
    expected_bp: number;
    market: { p_cut: number; p_hold: number; p_hike: number; expected_bp: number } | null;
    engine_generated_at: string;
  };
};

export type Lanes = {
  items: {
    lane: Lane;
    mode: "live" | "drafts-only" | "manual-only" | "off";
    kill_switch: "up" | "down" | "permanent";
    executed_today: number | null;
    cap: number | null;
    denied_today: number | null;
    last_action_ts: string | null;
    kill_condition_tripped: boolean | null;
  }[];
};

export type Snapshot = {
  v: 1;
  seq: number;
  generated_at: string;
  exporter_version: string;
  sections: {
    fleet: Section<Fleet>;
    loops: Section<Loops>;
    north_star: Section<NorthStar>;
    kpis: Section<Kpis>;
    brief: Section<Brief>;
    approvals: Section<Approvals>;
    calendar: Section<Calendar>;
    markets: Section<Markets>;
    lanes: Section<Lanes>;
  };
};

export type Heartbeat = {
  v: 1;
  seq: number;
  generated_at: string;
  export_ok: boolean;
  error_code: string;
};
