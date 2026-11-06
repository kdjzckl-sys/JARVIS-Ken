import type { Queryable } from "./db/client";
import { utcDay } from "./time";

// The weekly receipt: what Keel did for the user in the last 7 days, read from the decisions and
// executions tables (counts only). The Sunday push and the /receipt page read the same function,
// so the push can never say something the page doesn't.
//
// The model cost of the same week is read by weeklyModelCostTx and written to keel.weekly_receipts
// by lib/receipt-log.ts. It is INTERNAL (musk's <= $10/user/mo falsifier reads off it): it is not a
// field of WeeklyReceipt, so neither the page nor the push can show it.

export const RECEIPT_WINDOW_DAYS = 7;
/** A loop (a reply owed, or a follow-up on your own mail) open this long counts as still quiet (ANGLE-2026-11-06 change 3). */
export const QUIET_LOOP_DAYS = 5;

export interface WeeklyReceipt {
  from: string;
  to: string;
  /** Decisions Keel drafted in the window. */
  drafted: number;
  /** Replies (and calendar notes) the user opened in Gmail. */
  handedOff: number;
  held: number;
  killed: number;
  /** Fixture-only: the dev user's fake executor. Never a real send. */
  approvedFixture: number;
  /** Executions by a real executor. The schema allows only 'fake' (executions.executor check), so this reads 0. */
  sentByKeel: number;
  /** Pending decisions right now. */
  stillWaiting: number;
  /** Loops (replies and follow-ups) the user closed in the window: opened in Gmail, killed, or approved. */
  loopsClosed: number;
  /** Loops still open whose mail is older than QUIET_LOOP_DAYS. */
  quietLoops: number;
}

/** Real-executor executions, all time. 0 by schema; counted, not asserted, so a regression shows. */
export async function sentByKeelTx(tx: Queryable, userId: string): Promise<number> {
  const r = await tx.query<{ n: number }>(
    "select count(*)::int as n from keel.executions where user_id = $1 and status = 'done' and executor <> 'fake'",
    [userId],
  );
  return Number(r.rows[0]?.n ?? 0);
}

/** When a loop started: the mail's own time (context.occurredAt), else when Keel drafted it. */
const LOOP_START = `coalesce((context->>'occurredAt')::timestamptz, created_at)`;
const OPEN = `(status in ('pending', 'failed') or (status = 'held' and held_until <= $3::timestamptz))`;

export async function weeklyReceiptTx(tx: Queryable, userId: string, now: Date): Promise<WeeklyReceipt> {
  const to = now.toISOString();
  const from = new Date(now.getTime() - RECEIPT_WINDOW_DAYS * 86_400_000).toISOString();
  const r = await tx.query<{
    drafted: number;
    handed_off: number;
    held: number;
    killed: number;
    approved_fixture: number;
    still_waiting: number;
    loops_closed: number;
    quiet_loops: number;
  }>(
    `select
       count(*) filter (where created_at > $2::timestamptz and created_at <= $3::timestamptz)::int as drafted,
       count(*) filter (where status = 'handed_off' and decided_at > $2::timestamptz and decided_at <= $3::timestamptz)::int as handed_off,
       count(*) filter (where status = 'held' and decided_at > $2::timestamptz and decided_at <= $3::timestamptz)::int as held,
       count(*) filter (where status = 'killed' and decided_at > $2::timestamptz and decided_at <= $3::timestamptz)::int as killed,
       count(*) filter (where status in ('approved', 'executed') and decided_at > $2::timestamptz and decided_at <= $3::timestamptz)::int as approved_fixture,
       count(*) filter (where ${OPEN})::int as still_waiting,
       count(*) filter (where kind in ('reply', 'nudge') and status in ('handed_off', 'killed', 'approved', 'executed')
                          and decided_at > $2::timestamptz and decided_at <= $3::timestamptz)::int as loops_closed,
       count(*) filter (where kind in ('reply', 'nudge') and ${OPEN}
                          and ${LOOP_START} <= $3::timestamptz - make_interval(days => $4))::int as quiet_loops
     from keel.decisions where user_id = $1`,
    [userId, from, to, QUIET_LOOP_DAYS],
  );
  const row = r.rows[0];
  return {
    from,
    to,
    drafted: Number(row?.drafted ?? 0),
    handedOff: Number(row?.handed_off ?? 0),
    held: Number(row?.held ?? 0),
    killed: Number(row?.killed ?? 0),
    approvedFixture: Number(row?.approved_fixture ?? 0),
    sentByKeel: await sentByKeelTx(tx, userId),
    stillWaiting: Number(row?.still_waiting ?? 0),
    loopsClosed: Number(row?.loops_closed ?? 0),
    quietLoops: Number(row?.quiet_loops ?? 0),
  };
}

export interface WeeklyModelCost {
  /** The 7 UTC days the cost covers, inclusive: [fromDay, toDay]. */
  fromDay: string;
  toDay: string;
  calls: number;
  costUsd: number;
}

/**
 * The user's model cost for the receipt week, summed from the per-day ledger (keel.usage_ledger,
 * one row per user, UTC day and model) over the 7 UTC days ending on now's UTC day. Runs under withUser.
 */
export async function weeklyModelCostTx(tx: Queryable, userId: string, now: Date): Promise<WeeklyModelCost> {
  const toDay = utcDay(now);
  const fromDay = utcDay(new Date(now.getTime() - (RECEIPT_WINDOW_DAYS - 1) * 86_400_000));
  const r = await tx.query<{ calls: number; cost: number | null }>(
    `select coalesce(sum(calls), 0)::int as calls, coalesce(sum(cost_usd), 0)::float8 as cost
       from keel.usage_ledger where user_id = $1 and day >= $2::date and day <= $3::date`,
    [userId, fromDay, toDay],
  );
  return { fromDay, toDay, calls: Number(r.rows[0]?.calls ?? 0), costUsd: Number(r.rows[0]?.cost ?? 0) };
}
