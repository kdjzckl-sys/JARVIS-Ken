import { googleTestingMode } from "../config";
import { type Db, type Queryable, withService, withUser } from "../db/client";
import { accessClock } from "../google-access";
import { weeklyReceiptTx } from "../receipt";
import {
  type LocalClock,
  type NotificationPrefs,
  awaitingPayload,
  localClock,
  mayNotify,
  morningBriefPayload,
  readPrefsTx,
  reconsentPayload,
  weeklyReceiptPayload,
} from "./notify";
import type { PushPayload, PushSender } from "./sender";

// Scheduled pushes, run by the 15-minute cron after the worker pass. Each one goes out at most once
// per period: the row in keel.notification_log is CLAIMED (insert ... on conflict do nothing) before
// the push is sent, so two overlapping crons can't both send it.
//
//   morning_brief   local 07:00-11:59, once a day, if any decision is waiting
//   awaiting_reply  local 16:00-19:59, once a day, if any follow-up (nudge) is waiting
//   weekly_receipt  Sunday from local 18:00, once a week, if Keel drafted anything that week
//   reconsent       Testing-mode Google client only: on days 5 and 6 of the refresh token's 7-day
//                   life (4 to 6 days after consent), once a day. No off switch: without it Keel
//                   silently stops reading on day 7. Quiet hours still apply.
// A push held back by quiet hours or a switch is not queued. Inside its window it goes out on the
// first cron after quiet hours end; past the window it is skipped for that period.

export const BRIEF_WINDOW = { from: 7 * 60, to: 12 * 60 } as const;
export const AWAITING_WINDOW = { from: 16 * 60, to: 20 * 60 } as const;
export const RECEIPT_FROM = 18 * 60;
/** Each push may take up to the transport's 10 s timeout. */
const SEND_BUDGET_MS = 10_000;

export type ScheduledKind = "morning_brief" | "awaiting_reply" | "weekly_receipt" | "reconsent";

export interface ScheduleInput {
  clock: LocalClock;
  now: Date;
  timeZone: string;
  prefs: NotificationPrefs;
  waiting: number;
  followUps: number;
  /** Only read on a Sunday evening (it costs a query). */
  week: { drafted: number; handedOff: number; held: number; killed: number; sentByKeel: number } | null;
  connection: { status: string; consentedAt: Date } | null;
  testingMode: boolean;
  /** Kinds already logged for their current period. */
  alreadySent: ReadonlySet<ScheduledKind>;
}

export interface PlannedPush {
  kind: ScheduledKind;
  periodKey: string;
  payload: PushPayload;
}

/** Pure: which scheduled pushes are due right now. */
export function planScheduled(i: ScheduleInput): PlannedPush[] {
  const out: PlannedPush[] = [];
  const m = i.clock.minutes;
  const due = (kind: ScheduledKind) => !i.alreadySent.has(kind) && mayNotify(kind, i.prefs, i.clock);
  const day = i.clock.date;

  if (m >= BRIEF_WINDOW.from && m < BRIEF_WINDOW.to && i.waiting > 0 && due("morning_brief")) {
    out.push({ kind: "morning_brief", periodKey: day, payload: morningBriefPayload(i.waiting, i.followUps) });
  }
  if (m >= AWAITING_WINDOW.from && m < AWAITING_WINDOW.to && i.followUps > 0 && due("awaiting_reply")) {
    out.push({ kind: "awaiting_reply", periodKey: day, payload: awaitingPayload(i.followUps) });
  }
  if (i.clock.weekday === 0 && m >= RECEIPT_FROM && i.week && i.week.drafted > 0 && due("weekly_receipt")) {
    out.push({ kind: "weekly_receipt", periodKey: day, payload: weeklyReceiptPayload(i.week) });
  }
  const rc = accessClock(i.connection, i.testingMode, i.now);
  if (rc?.pushDue && due("reconsent")) {
    out.push({ kind: "reconsent", periodKey: day, payload: reconsentPayload(rc.endsAt, i.timeZone) });
  }
  return out;
}

async function scheduleInputTx(tx: Queryable, userId: string, now: Date, testingMode: boolean): Promise<ScheduleInput | null> {
  const u = (await tx.query<{ timezone: string }>("select timezone from keel.users where id = $1", [userId])).rows[0];
  if (!u) return null;
  const clock = localClock(now, u.timezone);
  const prefs = await readPrefsTx(tx, userId);
  const counts = (
    await tx.query<{ waiting: number; follow_ups: number }>(
      `select count(*)::int as waiting, count(*) filter (where kind = 'nudge')::int as follow_ups
         from keel.decisions
        where user_id = $1 and (status in ('pending', 'failed') or (status = 'held' and held_until <= $2::timestamptz))`,
      [userId, now.toISOString()],
    )
  ).rows[0];
  const c = (
    await tx.query<{ status: string; consented_at: Date | string }>(
      "select status, consented_at from keel.google_connections where user_id = $1",
      [userId],
    )
  ).rows[0];
  const sent = await tx.query<{ kind: ScheduledKind }>(
    "select kind from keel.notification_log where user_id = $1 and period_key = $2",
    [userId, clock.date],
  );
  const sundayEvening = clock.weekday === 0 && clock.minutes >= RECEIPT_FROM;
  return {
    clock,
    now,
    timeZone: u.timezone,
    prefs,
    waiting: Number(counts?.waiting ?? 0),
    followUps: Number(counts?.follow_ups ?? 0),
    week: sundayEvening ? await weeklyReceiptTx(tx, userId, now) : null,
    connection: c ? { status: c.status, consentedAt: new Date(c.consented_at) } : null,
    testingMode,
    alreadySent: new Set(sent.rows.map((r) => r.kind)),
  };
}

export interface ScheduledResult {
  users: number;
  sent: Array<{ userId: string; kind: ScheduledKind; delivered: number }>;
  stoppedAtDeadline: boolean;
}

export async function runScheduledNotifications(
  db: Db,
  sender: PushSender,
  now: Date,
  opts: { deadlineAt?: number; env?: NodeJS.ProcessEnv; clock?: () => number } = {},
): Promise<ScheduledResult> {
  const result: ScheduledResult = { users: 0, sent: [], stoppedAtDeadline: false };
  if (!sender.enabled) return result;
  const wall = opts.clock ?? Date.now;
  const testingMode = googleTestingMode(opts.env ?? process.env);
  // Only users with a device to push to. Owner-level read of ids only; every per-user read and
  // write below runs as that user under RLS.
  const users = await withService(db, (tx) =>
    tx.query<{ user_id: string }>("select distinct user_id from keel.push_subscriptions order by user_id"),
  );
  for (const { user_id: userId } of users.rows) {
    if (opts.deadlineAt !== undefined && wall() + SEND_BUDGET_MS > opts.deadlineAt) {
      result.stoppedAtDeadline = true;
      break;
    }
    result.users++;
    const input = await withUser(db, userId, (tx) => scheduleInputTx(tx, userId, now, testingMode));
    if (!input) continue;
    for (const p of planScheduled(input)) {
      if (opts.deadlineAt !== undefined && wall() + SEND_BUDGET_MS > opts.deadlineAt) {
        result.stoppedAtDeadline = true;
        return result;
      }
      const claimed = await withUser(db, userId, (tx) =>
        tx.query(
          `insert into keel.notification_log (user_id, kind, period_key, sent_at) values ($1, $2, $3, $4::timestamptz)
           on conflict do nothing returning kind`,
          [userId, p.kind, p.periodKey, now.toISOString()],
        ),
      );
      if (claimed.rows.length === 0) continue;
      let delivered = 0;
      try {
        delivered = await sender.notifyUser(db, userId, p.payload, now);
      } catch {
        delivered = 0;
      }
      await withUser(db, userId, (tx) =>
        tx.query("update keel.notification_log set delivered = $4 where user_id = $1 and kind = $2 and period_key = $3", [
          userId,
          p.kind,
          p.periodKey,
          delivered,
        ]),
      );
      result.sent.push({ userId, kind: p.kind, delivered });
    }
  }
  return result;
}
