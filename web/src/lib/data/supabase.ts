// Supabase data adapter — real implementations.
//
// Camel-case in the response is achieved via select aliases (`alias:column`),
// so we don't need a per-call mapping layer in TS.
//
// One PG view is required for the areas list because it aggregates
// open_thread_count and last_touched_at across three tables — see
// web/supabase/views.sql.

import { getSupabaseAdmin } from "@/lib/supabase/admin";
import type {
  Area,
  AreaDetail,
  AreaSlug,
  AreaThread,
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

// NOTE: keep as a single string literal. supabase-js infers the row type from
// the literal select string; a concatenated (`+`) expression widens to `string`
// and forces the client's error-fallback type, which breaks the result casts.
const DECISION_COLS =
  "slug, date, status, topic, theCall:the_call, options, costsBuys:costs_buys, gutKenneth:gut_kenneth, gutJarvis:gut_jarvis, theChoice:the_choice, whatWouldChangeOurMind:what_would_change_our_mind, supersedesSlug:supersedes_slug";

const COMPASS_COLS =
  "id, quarter, refreshedAt:refreshed_at, " +
  "nextRefreshDueAt:next_refresh_due_at, " +
  "theBet:the_bet, thisWorked:this_worked, " +
  "walkingToward:walking_toward, walkingAway:walking_away, " +
  "refuseToTrade:refuse_to_trade, threeThings90d:three_things_90d";

// ────────────────────────────────────────────────────────────────────────────
// Areas
// ────────────────────────────────────────────────────────────────────────────

export async function listAreas(): Promise<Area[]> {
  const db = getSupabaseAdmin();
  const { data, error } = await db
    .from("v_areas_with_meta")
    .select("slug, displayName, position, openThreadCount, lastTouchedAt")
    .order("position");
  if (error) throw error;
  return (data ?? []) as Area[];
}

export async function getArea(slug: AreaSlug): Promise<AreaDetail | null> {
  const db = getSupabaseAdmin();

  const [areaRes, stateRes, threadsRes, parkedRes, metaRes] = await Promise.all([
    db
      .from("areas")
      .select("slug, displayName:display_name, position")
      .eq("slug", slug)
      .maybeSingle(),
    db
      .from("area_state")
      .select(
        "currentStateMd:current_state_md, recentContextMd:recent_context_md",
      )
      .eq("area_slug", slug)
      .maybeSingle(),
    db
      .from("area_threads")
      .select("id, text, createdAt:created_at, status")
      .eq("area_slug", slug)
      .eq("status", "open")
      .order("created_at", { ascending: false }),
    db
      .from("area_parked")
      .select("lastParkedAt:last_parked_at, bodyMd:body_md")
      .eq("area_slug", slug)
      .maybeSingle(),
    db
      .from("v_areas_with_meta")
      .select("openThreadCount, lastTouchedAt")
      .eq("slug", slug)
      .maybeSingle(),
  ]);

  if (areaRes.error) throw areaRes.error;
  if (!areaRes.data) return null;

  const base = areaRes.data as Pick<Area, "slug" | "displayName" | "position">;
  const meta = (metaRes.data ?? {
    openThreadCount: 0,
    lastTouchedAt: null,
  }) as Pick<Area, "openThreadCount" | "lastTouchedAt">;

  return {
    ...base,
    ...meta,
    state: {
      currentStateMd: stateRes.data?.currentStateMd ?? "",
      recentContextMd: stateRes.data?.recentContextMd ?? "",
      openThreads: (threadsRes.data ?? []) as AreaThread[],
    },
    parked: parkedRes.data
      ? {
          lastParkedAt: parkedRes.data.lastParkedAt as string,
          bodyMd: parkedRes.data.bodyMd as string,
        }
      : null,
  };
}

// ────────────────────────────────────────────────────────────────────────────
// Compass / Cadence / Focus contract
// ────────────────────────────────────────────────────────────────────────────

export async function getCompass(): Promise<Compass | null> {
  const db = getSupabaseAdmin();
  const { data, error } = await db
    .from("compass")
    .select(COMPASS_COLS)
    .order("refreshed_at", { ascending: false })
    .limit(1)
    .maybeSingle();
  if (error) throw error;
  return data as Compass | null;
}

export async function getCadence(): Promise<Cadence | null> {
  const db = getSupabaseAdmin();
  const { data, error } = await db
    .from("cadence")
    .select(
      "id, lastEditedAt:last_edited_at, anchors, blocks, " +
        "bufferWhen:buffer_when, offHours:off_hours",
    )
    .order("last_edited_at", { ascending: false })
    .limit(1)
    .maybeSingle();
  if (error) throw error;
  return data as Cadence | null;
}

export async function getTodayFocusContract(): Promise<FocusContract | null> {
  const today = new Date().toISOString().slice(0, 10);
  const db = getSupabaseAdmin();
  const { data, error } = await db
    .from("focus_contracts")
    .select("id, date, on:on_areas, off:off_areas, archivedAt:archived_at")
    .eq("date", today)
    .maybeSingle();
  if (error) throw error;
  return data as FocusContract | null;
}

// ────────────────────────────────────────────────────────────────────────────
// Inbox
// ────────────────────────────────────────────────────────────────────────────

export async function listInbox(): Promise<InboxItem[]> {
  const db = getSupabaseAdmin();
  const { data, error } = await db
    .from("inbox_items")
    .select(
      "id, text, createdAt:created_at, classification, status, routedTo:routed_to",
    )
    .eq("status", "open")
    .order("created_at", { ascending: false });
  if (error) throw error;
  return (data ?? []) as InboxItem[];
}

export async function captureToInbox(text: string): Promise<InboxItem> {
  const db = getSupabaseAdmin();
  const { data, error } = await db
    .from("inbox_items")
    .insert({ text })
    .select(
      "id, text, createdAt:created_at, classification, status, routedTo:routed_to",
    )
    .single();
  if (error) throw error;
  return data as InboxItem;
}

// ────────────────────────────────────────────────────────────────────────────
// Decisions
// ────────────────────────────────────────────────────────────────────────────

export async function listDecisions(): Promise<Decision[]> {
  const db = getSupabaseAdmin();
  const { data, error } = await db
    .from("decisions")
    .select(DECISION_COLS)
    .order("date", { ascending: false });
  if (error) throw error;
  return (data ?? []) as Decision[];
}

export async function getDecision(slug: string): Promise<Decision | null> {
  const db = getSupabaseAdmin();
  const { data, error } = await db
    .from("decisions")
    .select(DECISION_COLS)
    .eq("slug", slug)
    .maybeSingle();
  if (error) throw error;
  return data as Decision | null;
}

// ────────────────────────────────────────────────────────────────────────────
// Journal
// ────────────────────────────────────────────────────────────────────────────

export async function listDailyNotes(): Promise<
  Pick<DailyNote, "date" | "top3" | "compassServe">[]
> {
  const db = getSupabaseAdmin();
  const { data, error } = await db
    .from("daily_notes")
    .select("date, top3, compassServe:compass_serve")
    .order("date", { ascending: false })
    .limit(60);
  if (error) throw error;
  return (data ?? []) as Pick<DailyNote, "date" | "top3" | "compassServe">[];
}

export async function getDailyNote(date: string): Promise<DailyNote | null> {
  const db = getSupabaseAdmin();
  const { data, error } = await db
    .from("daily_notes")
    .select(
      "date, bodyMd:body_md, top3, compassServe:compass_serve",
    )
    .eq("date", date)
    .maybeSingle();
  if (error) throw error;
  return data as DailyNote | null;
}

export async function listWeeklyReviews(): Promise<
  Pick<WeeklyReview, "isoWeek" | "createdAt">[]
> {
  const db = getSupabaseAdmin();
  const { data, error } = await db
    .from("weekly_reviews")
    .select("isoWeek:iso_week, createdAt:created_at")
    .order("iso_week", { ascending: false });
  if (error) throw error;
  return (data ?? []) as Pick<WeeklyReview, "isoWeek" | "createdAt">[];
}

export async function getWeeklyReview(
  isoWeek: string,
): Promise<WeeklyReview | null> {
  const db = getSupabaseAdmin();
  const { data, error } = await db
    .from("weekly_reviews")
    .select("isoWeek:iso_week, bodyMd:body_md, createdAt:created_at")
    .eq("iso_week", isoWeek)
    .maybeSingle();
  if (error) throw error;
  return data as WeeklyReview | null;
}

// ────────────────────────────────────────────────────────────────────────────
// Memory
// ────────────────────────────────────────────────────────────────────────────

export async function getMemory(): Promise<Memory | null> {
  const db = getSupabaseAdmin();
  const { data, error } = await db
    .from("memory")
    .select("bodyMd:body_md, updatedAt:updated_at")
    .eq("id", 1)
    .maybeSingle();
  if (error) throw error;
  return data as Memory | null;
}

// ────────────────────────────────────────────────────────────────────────────
// Dashboard snapshot — composite query
// ────────────────────────────────────────────────────────────────────────────

export async function getDashboardSnapshot(): Promise<DashboardSnapshot> {
  const db = getSupabaseAdmin();

  const [today, compass, cadence, inboxCountRes, openLoopsRes, recentDecRes] =
    await Promise.all([
      getTodayFocusContract(),
      getCompass(),
      getCadence(),
      db
        .from("inbox_items")
        .select("*", { count: "exact", head: true })
        .eq("status", "open"),
      db
        .from("v_areas_with_meta")
        .select("slug, openThreadCount")
        .gt("openThreadCount", 0)
        .order("openThreadCount", { ascending: false })
        .limit(5),
      db
        .from("decisions")
        .select("slug, date, topic, status")
        .order("date", { ascending: false })
        .limit(5),
    ]);

  const daysSinceCompassRefresh = compass
    ? Math.floor(
        (Date.now() - new Date(compass.refreshedAt).getTime()) /
          (1000 * 60 * 60 * 24),
      )
    : null;

  return {
    today,
    compass,
    cadence,
    daysSinceCompassRefresh,
    inboxCount: inboxCountRes.count ?? 0,
    openLoops: ((openLoopsRes.data ?? []) as {
      slug: string;
      openThreadCount: number;
    }[]).map((row) => ({
      areaSlug: row.slug as AreaSlug,
      text: `${row.openThreadCount} open threads`,
    })),
    recentDecisions: (recentDecRes.data ?? []) as Pick<
      Decision,
      "slug" | "date" | "topic" | "status"
    >[],
  };
}
