import type { Queryable } from "./db/client";

// The weekly receipt: what Keel did for the user in the last 7 days, read from the decisions and
// executions tables (counts only). The Sunday push and the /receipt page read the same function,
// so the push can never say something the page doesn't.

export const RECEIPT_WINDOW_DAYS = 7;
/** A follow-up still pending this long counts as a loop still quiet (ANGLE-2026-11-06 change 3). */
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
  /** Pending decisions right now, and follow-ups pending longer than QUIET_LOOP_DAYS. */
  stillWaiting: number;
  quietLoops: number;
}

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
    quiet_loops: number;
  }>(
    `select
       count(*) filter (where created_at > $2::timestamptz and created_at <= $3::timestamptz)::int as drafted,
       count(*) filter (where status = 'handed_off' and decided_at > $2::timestamptz and decided_at <= $3::timestamptz)::int as handed_off,
       count(*) filter (where status = 'held' and decided_at > $2::timestamptz and decided_at <= $3::timestamptz)::int as held,
       count(*) filter (where status = 'killed' and decided_at > $2::timestamptz and decided_at <= $3::timestamptz)::int as killed,
       count(*) filter (where status in ('approved', 'executed') and decided_at > $2::timestamptz and decided_at <= $3::timestamptz)::int as approved_fixture,
       count(*) filter (where status in ('pending', 'failed') or (status = 'held' and held_until <= $3::timestamptz))::int as still_waiting,
       count(*) filter (where kind = 'nudge' and status = 'pending' and created_at <= $3::timestamptz - make_interval(days => $4))::int as quiet_loops
     from keel.decisions where user_id = $1`,
    [userId, from, to, QUIET_LOOP_DAYS],
  );
  const sent = await tx.query<{ n: number }>(
    "select count(*)::int as n from keel.executions where user_id = $1 and status = 'done' and executor <> 'fake'",
    [userId],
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
    sentByKeel: Number(sent.rows[0]?.n ?? 0),
    stillWaiting: Number(row?.still_waiting ?? 0),
    quietLoops: Number(row?.quiet_loops ?? 0),
  };
}
