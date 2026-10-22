// Every human label on the board lives here, keyed by a schema enum. Nothing a
// snapshot carries is ever displayed as text except through these maps
// (ruling: labels are hardcoded in the app, never taken from data).
// Imported by server components only; client components receive finished
// strings as props, so these maps stay out of the public JS bundle.

import type { Category, Lane, LoopStatus, OsId, RunStatus } from "./types";

export const OS_ORDER: OsId[] = ["torque", "prism", "outcry", "anvil", "ballast", "kernel"];

export const OS_LABEL: Record<OsId, { name: string; accent: string }> = {
  torque: { name: "TORQUE", accent: "#e0913f" },
  prism: { name: "PRISM", accent: "#9d7bff" },
  outcry: { name: "OUTCRY", accent: "#4ea4ff" },
  anvil: { name: "ANVIL", accent: "#ff6a3d" },
  ballast: { name: "BALLAST", accent: "#6fd1a6" },
  kernel: { name: "KERNEL", accent: "#c9c4b6" },
};

export const METRIC_LABEL: Record<string, string> = {
  torque_qualified_calls_7d: "qualified calls in the last 7 days",
  prism_ig_reach: "Instagram reach",
  outcry_live_conversations_7d: "live recruiting conversations in the last 7 days",
  anvil_verified_increments_7d: "verified increments in the last 7 days",
  ballast_nonneg_held: "non-negotiables held this week",
};

export const RUN_STATUS_LABEL: Record<RunStatus, string> = {
  ok: "ok", fail: "failed", timeout: "timed out", skipped: "skipped", budget: "budget stop",
};

export const LOOP_STATUS_LABEL: Record<LoopStatus, string> = {
  ok: "ok", failed: "failed", killed: "killed", running: "running", stale: "stale", never: "never ran",
  deferred: "deferred", pending: "pending", idle: "idle",
};

export const AGENT_LABEL: Record<string, string> = {
  torque: "torque", rolls: "rolls", mercedes: "mercedes", bmw: "bmw", bosch: "bosch", dyno: "dyno", cruise: "cruise",
  apex: "apex", paddock: "paddock", spark: "spark", lambo: "lambo", aston: "aston", spotter: "spotter",
  maverick: "maverick", prism: "prism", maybach: "maybach", bugatti: "bugatti", ferrari: "ferrari", midas: "midas",
  pagani: "pagani", outcry: "outcry", hunter: "hunter", extro: "extro", pirate: "pirate", belfort: "belfort",
  kenny: "kenny", gordon: "gordon", anvil: "anvil", stark: "stark", ultron: "ultron", vision: "vision",
  "pitch-seat": "pitch seat", ballast: "ballast", bolt: "bolt", structuro: "structuro", ford: "ford",
  berkshire: "berkshire", chairman: "chairman", nissan: "nissan", clipper: "clipper",
  "inbox-processor": "inbox processor", "hermes-mail": "hermes mail", claude: "claude",
  "general-purpose": "general purpose", other: "loops and lanes",
};

export const LOOP_LABEL: Record<string, string> = {
  "agent-bmw": "bmw", "agent-bmw-nightly": "bmw nightly", "agent-dyno": "dyno", "agent-lambo": "lambo",
  "agent-mercedes": "mercedes", "agent-aston": "aston", "agent-rolls": "rolls", "agent-spotter": "spotter",
  "boutique-filter": "boutique filter", "agent-maybach": "maybach", "agent-bugatti": "bugatti",
  "agent-ferrari": "ferrari", "agent-hunter": "hunter", "agent-extro": "extro", "agent-pirate": "pirate",
  "agent-kenny": "kenny", "agent-kenny-open": "kenny open", "agent-kenny-midday": "kenny midday",
  "agent-kenny-preclose": "kenny pre-close", "agent-kenny-close": "kenny close",
  "agent-kenny-postclose": "kenny post-close", "agent-kenny-podcast": "kenny podcast",
  "connect-queue": "connect queue", "connect-sheet": "connect sheet", "agent-reaper": "reaper",
  "agent-vision": "vision", "agent-structuro": "structuro", "agent-ford": "ford", "agent-berkshire": "berkshire",
  "agent-chairman": "chairman", "agent-chairman-digest": "chairman digest", "daily-brief": "daily brief",
  "agent-inbox": "inbox", watchdog: "watchdog",
};

export const LANE_LABEL: Record<Lane, string> = {
  "cold-email": "Cold email",
  "autoreply-email": "Email auto-reply",
  "autoreply-teams": "Teams auto-reply",
  "linkedin-exec": "LinkedIn",
};

export const MODE_LABEL: Record<string, string> = {
  live: "Live", "drafts-only": "Drafts only", "manual-only": "Manual only", off: "Off",
};

export const KILL_LABEL: Record<string, string> = {
  up: "Switch up", down: "Killed", permanent: "Killed for good",
};

export const CATEGORY_LABEL: Record<Category, string> = {
  class: "Class", work: "Work", call: "Call", personal: "Personal", other: "Other",
};

export const STAGE_LABEL: Record<string, string> = {
  sourced: "sourced", contacted: "contacted", replied: "replied", meeting: "meeting", proposal: "proposal",
  won: "won", lost: "lost", other: "other",
};

export const ERROR_LABEL: Record<string, string> = {
  none: "none",
  schema_invalid: "the snapshot failed its own schema",
  backstop_hit: "the leak backstop found Class A text",
  guard_unavailable: "the egress guard could not run",
  size_exceeded: "the snapshot was over 64 KB",
  size_jump: "the snapshot tripled in size",
  source_error: "a source could not be read",
  sink_error: "the store write failed",
  internal: "the exporter crashed",
};

export const PROBLEM_LABEL: Record<string, string> = {
  not_configured: "This deployment has no store configured.",
  unreachable: "The store did not answer.",
  no_snapshot: "The box has not pushed a snapshot yet.",
  invalid: "The latest snapshot failed validation, so none of it is shown.",
  future: "The latest snapshot is dated in the future, so none of it is shown.",
  seq_mismatch: "The latest snapshot does not match its sequence number, so none of it is shown.",
};
