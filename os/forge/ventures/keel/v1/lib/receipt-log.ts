import { type Db, withService, withUser } from "./db/client";
import { localClock } from "./push/notify";
import { RECEIPT_FROM } from "./push/schedule";
import { weeklyModelCostTx, weeklyReceiptTx } from "./receipt";

// The weekly receipt LOG (keel.weekly_receipts): from Sunday 18:00 local, the 15-minute cron writes
// one row per user per Sunday with the receipt's counts and the week's model cost. Every user, not
// only those with a device, so the per-user cost reads off one table (musk's <= $10/user/mo
// falsifier on 3 non-Kenneth inboxes). Internal: no page or push reads it.

/** One DB round trip per user; stop early rather than run past the function deadline. */
const PER_USER_BUDGET_MS = 2_000;

export interface ReceiptLogResult {
  users: number;
  written: number;
  stoppedAtDeadline: boolean;
}

export async function recordWeeklyReceipts(
  db: Db,
  now: Date,
  opts: { deadlineAt?: number; clock?: () => number } = {},
): Promise<ReceiptLogResult> {
  const wall = opts.clock ?? Date.now;
  const result: ReceiptLogResult = { users: 0, written: 0, stoppedAtDeadline: false };
  // Owner-level read of ids and zones only; each user's row is read and written as that user under RLS.
  const users = await withService(db, (tx) => tx.query<{ id: string; timezone: string }>("select id, timezone from keel.users order by id"));
  for (const u of users.rows) {
    if (opts.deadlineAt !== undefined && wall() + PER_USER_BUDGET_MS > opts.deadlineAt) {
      result.stoppedAtDeadline = true;
      break;
    }
    const clock = localClock(now, u.timezone);
    if (clock.weekday !== 0 || clock.minutes < RECEIPT_FROM) continue;
    result.users++;
    const wrote = await withUser(db, u.id, async (tx) => {
      const r = await weeklyReceiptTx(tx, u.id, now);
      const c = await weeklyModelCostTx(tx, u.id, now);
      const ins = await tx.query(
        `insert into keel.weekly_receipts
           (user_id, week_key, window_from, window_to, drafted, handed_off, held, killed, sent_by_keel, loops_closed, quiet_loops,
            cost_from_day, cost_to_day, model_calls, model_cost_usd)
         values ($1, $2, $3::timestamptz, $4::timestamptz, $5, $6, $7, $8, $9, $10, $11, $12::date, $13::date, $14, $15)
         on conflict (user_id, week_key) do nothing
         returning week_key`,
        [
          u.id,
          clock.date,
          r.from,
          r.to,
          r.drafted,
          r.handedOff,
          r.held,
          r.killed,
          r.sentByKeel,
          r.loopsClosed,
          r.quietLoops,
          c.fromDay,
          c.toDay,
          c.calls,
          c.costUsd.toFixed(6),
        ],
      );
      return ins.rows.length > 0;
    });
    if (wrote) result.written++;
  }
  return result;
}
