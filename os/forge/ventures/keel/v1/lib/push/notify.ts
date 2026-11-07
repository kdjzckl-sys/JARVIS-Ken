import { z } from "zod";
import { type Db, type Queryable, withUser } from "../db/client";
import { type NotifyOptions, type PushPayload, type PushSender, draftedPayload } from "./sender";

// Notification types, the user's switches for them, quiet hours, and the copy of every push.
//
// Copy rules (brand/BRAND.md section 3): a push shows on a lock screen and goes through a third-party
// push service, so it carries COUNTS ONLY: never a name, subject, address or quoted text. Title 32
// chars or fewer, body 90 or fewer. Where drafts are involved it says "nothing sent".
//
// Deep links are same-origin paths only (the service worker refuses anything else):
//   decisions, morning_brief  -> /                (the queue)
//   awaiting_reply            -> /?focus=nudge    (the queue, opened on the first follow-up)
//   weekly_receipt            -> /receipt
//   reconsent                 -> /connections
//   test                      -> /settings

export const SWITCHABLE_KINDS = ["morning_brief", "decisions", "awaiting_reply", "weekly_receipt"] as const;
export type SwitchableKind = (typeof SWITCHABLE_KINDS)[number];
/** reconsent is account health (Keel stops reading without it): quiet hours apply, no off switch. */
export type NotificationKind = SwitchableKind | "reconsent" | "test";

export interface NotificationPrefs {
  morning_brief: boolean;
  decisions: boolean;
  awaiting_reply: boolean;
  weekly_receipt: boolean;
  /** Minutes after local midnight; both null = no quiet hours. start > end wraps past midnight. */
  quiet_start_min: number | null;
  quiet_end_min: number | null;
}

export const DEFAULT_PREFS: NotificationPrefs = {
  morning_brief: true,
  decisions: true,
  awaiting_reply: true,
  weekly_receipt: true,
  quiet_start_min: null,
  quiet_end_min: null,
};

const Minute = z.number().int().min(0).max(1439);

export const PrefsInput = z
  .strictObject({
    morning_brief: z.boolean(),
    decisions: z.boolean(),
    awaiting_reply: z.boolean(),
    weekly_receipt: z.boolean(),
    quiet_start_min: Minute.nullable(),
    quiet_end_min: Minute.nullable(),
  })
  .refine((p) => (p.quiet_start_min === null) === (p.quiet_end_min === null), "Set both ends of quiet hours, or neither.")
  .refine((p) => p.quiet_start_min === null || p.quiet_start_min !== p.quiet_end_min, "Quiet hours can't start and end at the same time.");

export async function readPrefsTx(tx: Queryable, userId: string): Promise<NotificationPrefs> {
  const r = await tx.query<NotificationPrefs>(
    `select morning_brief, decisions, awaiting_reply, weekly_receipt, quiet_start_min, quiet_end_min
       from keel.notification_prefs where user_id = $1`,
    [userId],
  );
  const row = r.rows[0];
  if (!row) return { ...DEFAULT_PREFS };
  return {
    morning_brief: row.morning_brief,
    decisions: row.decisions,
    awaiting_reply: row.awaiting_reply,
    weekly_receipt: row.weekly_receipt,
    quiet_start_min: row.quiet_start_min === null ? null : Number(row.quiet_start_min),
    quiet_end_min: row.quiet_end_min === null ? null : Number(row.quiet_end_min),
  };
}

export async function readPrefs(db: Db, userId: string): Promise<NotificationPrefs> {
  return withUser(db, userId, (tx) => readPrefsTx(tx, userId));
}

export async function writePrefs(db: Db, userId: string, p: NotificationPrefs): Promise<void> {
  await withUser(db, userId, (tx) =>
    tx.query(
      `insert into keel.notification_prefs
         (user_id, morning_brief, decisions, awaiting_reply, weekly_receipt, quiet_start_min, quiet_end_min, updated_at)
       values ($1, $2, $3, $4, $5, $6, $7, now())
       on conflict (user_id) do update set
         morning_brief = excluded.morning_brief, decisions = excluded.decisions,
         awaiting_reply = excluded.awaiting_reply, weekly_receipt = excluded.weekly_receipt,
         quiet_start_min = excluded.quiet_start_min, quiet_end_min = excluded.quiet_end_min, updated_at = now()`,
      [userId, p.morning_brief, p.decisions, p.awaiting_reply, p.weekly_receipt, p.quiet_start_min, p.quiet_end_min],
    ),
  );
}

// ---------------------------------------------------------------------------- the local clock

export interface LocalClock {
  /** YYYY-MM-DD in the user's zone. */
  date: string;
  /** Minutes after local midnight. */
  minutes: number;
  /** 0 = Sunday. */
  weekday: number;
}

const WEEKDAYS = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];

/** The wall clock in `timeZone`. An unknown zone falls back to America/New_York (the column default). */
export function localClock(now: Date, timeZone: string): LocalClock {
  let fmt: Intl.DateTimeFormat;
  try {
    fmt = new Intl.DateTimeFormat("en-US", {
      timeZone,
      year: "numeric",
      month: "2-digit",
      day: "2-digit",
      hour: "2-digit",
      minute: "2-digit",
      weekday: "short",
      hourCycle: "h23",
    });
  } catch {
    return localClock(now, "America/New_York");
  }
  const parts = Object.fromEntries(fmt.formatToParts(now).map((p) => [p.type, p.value]));
  const hour = Number(parts.hour) % 24;
  return {
    date: `${parts.year}-${parts.month}-${parts.day}`,
    minutes: hour * 60 + Number(parts.minute),
    weekday: WEEKDAYS.indexOf(String(parts.weekday)),
  };
}

export function inQuietHours(p: Pick<NotificationPrefs, "quiet_start_min" | "quiet_end_min">, minutes: number): boolean {
  const s = p.quiet_start_min;
  const e = p.quiet_end_min;
  if (s === null || e === null || s === e) return false;
  return s < e ? minutes >= s && minutes < e : minutes >= s || minutes < e;
}

/** May a push of this kind go out now? The test push bypasses switches and quiet hours: the user asked for it. */
export function mayNotify(kind: NotificationKind, prefs: NotificationPrefs, clock: LocalClock): boolean {
  if (kind === "test") return true;
  if (kind !== "reconsent" && !prefs[kind]) return false;
  return !inQuietHours(prefs, clock.minutes);
}

// ---------------------------------------------------------------------------- copy

function plural(n: number, one: string, many: string): string {
  return `${n} ${n === 1 ? one : many}`;
}

/** "3 decisions drafted, nothing sent." (the copy predates this file and stays in sender.ts). */
export const decisionsPayload = draftedPayload;

export function morningBriefPayload(waiting: number, followUps: number): PushPayload {
  const parts = [`${plural(waiting, "decision", "decisions")} waiting`];
  if (followUps > 0) parts.push(`${plural(followUps, "follow-up", "follow-ups")} among them`);
  return { title: "Your morning with Keel", body: `${parts.join(", ")}. Nothing sent.`, tag: "keel-brief", url: "/" };
}

export function awaitingPayload(followUps: number): PushPayload {
  return {
    title: "Keel",
    body: `${plural(followUps, "thread", "threads")} you sent still ${followUps === 1 ? "has" : "have"} no reply. Follow-ups drafted, nothing sent.`,
    tag: "keel-awaiting",
    url: "/?focus=nudge",
  };
}

export interface WeeklyCounts {
  drafted: number;
  handedOff: number;
  held: number;
  killed: number;
  sentByKeel: number;
  loopsClosed: number;
  quietLoops: number;
}

/** brand/BRAND.md: a push body fits a lock screen. */
const PUSH_BODY_MAX = 90;

export function weeklyReceiptPayload(c: WeeklyCounts): PushPayload {
  const head = `${plural(c.drafted, "draft", "drafts")}: ${c.handedOff} to Gmail, ${c.held} held, ${c.killed} killed.`;
  const loops = ` ${plural(c.loopsClosed, "loop", "loops")} closed, ${c.quietLoops} quiet.`;
  const proof = ` Sent by Keel: ${c.sentByKeel}.`;
  // "Sent by Keel" always stays; the loop line goes first if the counts are too long for a lock screen.
  const full = `${head}${loops}${proof}`;
  return {
    title: "Your week with Keel",
    body: full.length <= PUSH_BODY_MAX ? full : `${head}${proof}`,
    tag: "keel-week",
    url: "/receipt",
  };
}

export function reconsentPayload(endsAt: Date, timeZone: string): PushPayload {
  let when: string;
  try {
    when = new Intl.DateTimeFormat("en-US", { timeZone, weekday: "long", hour: "numeric", minute: "2-digit" }).format(endsAt);
  } catch {
    when = new Intl.DateTimeFormat("en-US", { weekday: "long", hour: "numeric", minute: "2-digit" }).format(endsAt);
  }
  return {
    title: "Reconnect Google soon",
    body: `Keel's Google access ends ${when}. Reconnect to keep Keel reading.`,
    tag: "keel-reconsent",
    url: "/connections",
  };
}

export const TEST_PAYLOAD: PushPayload = {
  title: "Keel",
  body: "Pushes reach this device. Nothing was sent on your behalf.",
  tag: "keel-test",
  url: "/settings",
};

/**
 * Event-driven pushes (a pass drafted something): send only if the user's switch and quiet hours
 * allow it. A push held back by quiet hours is not queued: the morning brief carries the count.
 * Returns how many devices accepted it.
 */
export async function notifyIfAllowed(
  sender: PushSender,
  db: Db,
  userId: string,
  kind: NotificationKind,
  payload: PushPayload,
  now: Date,
  opts: NotifyOptions = {},
): Promise<number> {
  if (!sender.enabled) return 0;
  const { prefs, tz } = await withUser(db, userId, async (tx) => {
    const u = await tx.query<{ timezone: string }>("select timezone from keel.users where id = $1", [userId]);
    return { prefs: await readPrefsTx(tx, userId), tz: u.rows[0]?.timezone ?? "America/New_York" };
  });
  if (!mayNotify(kind, prefs, localClock(now, tz))) return 0;
  return sender.notifyUser(db, userId, payload, now, opts);
}
