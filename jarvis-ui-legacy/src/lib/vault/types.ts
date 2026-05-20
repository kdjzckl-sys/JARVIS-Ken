// Typed shape of everything the UI reads from the vault.
// The parsers in ./parse map raw markdown files into these.

export type AreaSlug = string; // dynamic — read from filesystem, not hardcoded.

export interface Area {
  slug: AreaSlug;
  displayName: string;
  lastTouchedAt: string | null;
}

export interface AreaDetail extends Area {
  state: {
    currentStateMd: string;
    openThreadsMd: string;
    recentContextMd: string;
  };
  parked: {
    lastParkedAt: string | null;
    bodyMd: string;
  } | null;
}

export interface Compass {
  quarter: string | null;
  refreshedAt: string | null;
  nextRefreshDueAt: string | null;
  theBet: string;
  thisWorked: string;
  walkingToward: string;
  walkingAway: string;
  refuseToTrade: string;
  threeThings90d: string[];
  daysUntilRefresh: number | null;
}

export interface FocusContractRow {
  area: string;
  outcome?: string;
  returnsAt?: string;
}

export interface FocusContract {
  date: string | null;
  on: FocusContractRow[];
  off: FocusContractRow[];
}

export interface CadenceAnchor {
  label: string;
  when: string;
}

export interface CadenceBlock {
  name: string;
  when: string;
  hoursPerWeek: number | null;
  shape: string;
  belongs: string;
  doesNotBelong: string;
}

export interface Cadence {
  lastEditedAt: string | null;
  anchors: CadenceAnchor[];
  blocks: CadenceBlock[];
  bufferWhen: string;
  offHours: string;
}

// Blocks planned for today, derived by mapping today's weekday onto cadence.
// Per spec: timeline of today's blocks + intent/outcome status per block.
export interface TodayBlock {
  name: string;
  when: string;
  status: "planned" | "in-progress" | "hit" | "missed" | "partial" | "skipped";
  outcome?: string;
  worthIt?: string;
  notDoing?: string;
}

export interface DailyNote {
  date: string;
  top3: string[];
  blocksMd: string;
  logMd: string;
  winsMd: string;
  openLoopsMd: string;
  compassServe: "yes" | "no" | "partial" | null;
  bodyMd: string;
}

export interface DriftSignals {
  daysWithoutCompassWork: number; // top3 didn't include compass work
  intentOutputDivergence: number; // block intent and outcome diverged
  nonNegotiableViolations: number;
  windowDays: number; // how many days we counted across
}

export interface InboxItem {
  raw: string;
  timestamp: string | null;
  text: string;
  tag: "DECISION" | null;
}

export interface VaultSyncStatus {
  vaultPath: string;
  readableNow: boolean;
  newestFileMtime: string | null;
}

export interface VaultSnapshot {
  syncStatus: VaultSyncStatus;
  compass: Compass | null;
  today: FocusContract | null;
  cadence: Cadence | null;
  todayBlocks: TodayBlock[];
  areas: Area[];
  drift: DriftSignals;
  inboxCount: number;
}
