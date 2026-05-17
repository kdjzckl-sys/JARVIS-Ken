import type {
  Area,
  AreaDetail,
  AreaSlug,
  Cadence,
  Compass,
  DailyNote,
  DashboardSnapshot,
  Decision,
  FocusContract,
  InboxItem,
  Memory,
  WeeklyReview,
} from "./types";

const AREAS: { slug: AreaSlug; displayName: string }[] = [
  { slug: "alt-ego", displayName: "Alt. Ego" },
  { slug: "auctus", displayName: "Auctus Systems & Ops" },
  { slug: "school", displayName: "School" },
  { slug: "training", displayName: "Training" },
  { slug: "nutrition", displayName: "Nutrition" },
  { slug: "finances", displayName: "Finances" },
  { slug: "network", displayName: "Network" },
  { slug: "clubs", displayName: "Clubs" },
  { slug: "internships", displayName: "Internships" },
  { slug: "family", displayName: "Family" },
  { slug: "learning", displayName: "Learning" },
];

const NOW = "2026-05-13T08:00:00.000Z";

export async function listAreas(): Promise<Area[]> {
  return AREAS.map((a, i) => ({
    slug: a.slug,
    displayName: a.displayName,
    position: i,
    openThreadCount: i === 0 ? 3 : i === 1 ? 2 : 0,
    lastTouchedAt: i < 3 ? NOW : null,
  }));
}

export async function getArea(slug: AreaSlug): Promise<AreaDetail | null> {
  const a = AREAS.find((x) => x.slug === slug);
  if (!a) return null;
  return {
    slug: a.slug,
    displayName: a.displayName,
    position: AREAS.indexOf(a),
    openThreadCount: 0,
    lastTouchedAt: null,
    state: {
      currentStateMd: "TBD — Kenneth fills this in.",
      openThreads: [],
      recentContextMd: "",
    },
    parked: null,
  };
}

export async function getCompass(): Promise<Compass | null> {
  return null;
}

export async function getCadence(): Promise<Cadence | null> {
  return null;
}

export async function getTodayFocusContract(): Promise<FocusContract | null> {
  return null;
}

export async function listInbox(): Promise<InboxItem[]> {
  return [];
}

export async function listDecisions(): Promise<Decision[]> {
  return [];
}

export async function getDecision(_slug: string): Promise<Decision | null> {
  return null;
}

export async function listDailyNotes(): Promise<
  Pick<DailyNote, "date" | "top3" | "compassServe">[]
> {
  return [];
}

export async function getDailyNote(_date: string): Promise<DailyNote | null> {
  return null;
}

export async function listWeeklyReviews(): Promise<
  Pick<WeeklyReview, "isoWeek" | "createdAt">[]
> {
  return [];
}

export async function getWeeklyReview(
  _isoWeek: string,
): Promise<WeeklyReview | null> {
  return null;
}

export async function getMemory(): Promise<Memory | null> {
  return {
    bodyMd: `# Memory

Long-term continuity. \`/wrap\` appends here when something is worth remembering long-term.

_No entries yet — the markdown starter lives in \`memory.md\` until you wire Supabase._`,
    updatedAt: NOW,
  };
}

export async function getDashboardSnapshot(): Promise<DashboardSnapshot> {
  const areas = await listAreas();
  return {
    today: null,
    compass: null,
    cadence: null,
    daysSinceCompassRefresh: null,
    inboxCount: 0,
    openLoops: areas
      .filter((a) => a.openThreadCount > 0)
      .slice(0, 3)
      .map((a) => ({ areaSlug: a.slug, text: `${a.openThreadCount} open threads` })),
    recentDecisions: [],
  };
}

// ---- mutations (stubs) ----

export async function captureToInbox(text: string): Promise<InboxItem> {
  return {
    id: crypto.randomUUID(),
    text,
    createdAt: new Date().toISOString(),
    classification: "unknown",
    status: "open",
    routedTo: null,
  };
}
