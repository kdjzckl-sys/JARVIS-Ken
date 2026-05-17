// Domain types for JARVIS Life OS.
// Structured records live in Supabase tables; markdown bodies are TEXT columns
// (or Supabase storage). The TS shape below is the source of truth for the UI —
// keep your Supabase schema in sync with this file.

export type AreaSlug =
  | "alt-ego"
  | "auctus"
  | "school"
  | "training"
  | "nutrition"
  | "finances"
  | "network"
  | "clubs"
  | "internships"
  | "family"
  | "learning";

export interface Area {
  slug: AreaSlug;
  displayName: string;
  position: number;
  openThreadCount: number;
  lastTouchedAt: string | null;
}

export interface AreaDetail extends Area {
  state: {
    currentStateMd: string;
    openThreads: AreaThread[];
    recentContextMd: string;
  };
  parked: {
    lastParkedAt: string | null;
    bodyMd: string;
  } | null;
}

export interface AreaThread {
  id: string;
  text: string;
  createdAt: string;
  status: "open" | "done" | "dropped";
}

export interface Compass {
  id: string;
  quarter: string;
  refreshedAt: string;
  nextRefreshDueAt: string;
  theBet: string;
  thisWorked: string;
  walkingToward: string;
  walkingAway: string;
  refuseToTrade: string;
  threeThings90d: [string, string, string];
}

export interface CadenceAnchor {
  label: string;
  when: string;
}

export interface CadenceBlock {
  id: string;
  name: string;
  when: string;
  hoursPerWeek: number;
  shape: string;
  belongs: string;
  doesNotBelong: string;
}

export interface Cadence {
  id: string;
  lastEditedAt: string;
  anchors: CadenceAnchor[];
  blocks: CadenceBlock[];
  bufferWhen: string;
  offHours: string;
}

export type FocusAreaState = {
  areaSlug: AreaSlug;
  outcome: string;
};

export type ParkedAreaState = {
  areaSlug: AreaSlug;
  returnsAt: string; // ISO datetime
};

export interface FocusContract {
  id: string;
  date: string; // YYYY-MM-DD
  on: FocusAreaState[];
  off: ParkedAreaState[];
  archivedAt: string | null;
}

export interface InboxItem {
  id: string;
  text: string;
  createdAt: string;
  classification:
    | "task"
    | "idea"
    | "person"
    | "decision"
    | "link"
    | "unknown";
  status: "open" | "routed" | "dismissed";
  routedTo: string | null;
}

export interface Decision {
  slug: string;
  date: string;
  status: "decided" | "provisional";
  topic: string;
  theCall: string;
  options: string;
  costsBuys: string;
  gutKenneth: string;
  gutJarvis: string;
  theChoice: string;
  whatWouldChangeOurMind: string;
  supersedesSlug: string | null;
}

export interface DailyNote {
  date: string; // YYYY-MM-DD
  bodyMd: string;
  top3: string[];
  compassServe: "yes" | "no" | "partial" | null;
}

export interface WeeklyReview {
  isoWeek: string; // YYYY-Www
  bodyMd: string;
  createdAt: string;
}

export interface Memory {
  bodyMd: string;
  updatedAt: string;
}

export interface DashboardSnapshot {
  today: FocusContract | null;
  compass: Compass | null;
  cadence: Cadence | null;
  daysSinceCompassRefresh: number | null;
  inboxCount: number;
  openLoops: { areaSlug: AreaSlug; text: string }[];
  recentDecisions: Pick<Decision, "slug" | "date" | "topic" | "status">[];
}
