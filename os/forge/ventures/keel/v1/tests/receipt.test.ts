import fs from "node:fs";
import path from "node:path";
import { afterAll, afterEach, describe, expect, it } from "vitest";
import { recordUsage } from "@/lib/budget/guard";
import { type Db, withService, withUser } from "@/lib/db/client";
import { weeklyReceiptPayload } from "@/lib/push/notify";
import { recordWeeklyReceipts } from "@/lib/receipt-log";
import { QUIET_LOOP_DAYS, weeklyModelCostTx, weeklyReceiptTx } from "@/lib/receipt";
import { ZERO_USAGE } from "@/lib/model/types";
import { count, freshDb, makeUser } from "./helpers";

// ANGLE-2026-11-06 change 3: the weekly receipt. Counts reconcile with the decisions and executions
// tables; the week's model cost equals the sum of the per-day ledger; the cost is logged, never shown.

const dbs: Db[] = [];
async function db0(): Promise<Db> {
  const d = await freshDb();
  dbs.push(d);
  return d;
}
afterEach(async () => {
  for (const d of dbs.splice(0)) await d.close();
});
afterAll(async () => {
  for (const d of dbs.splice(0)) await d.close();
});

/** Sunday 2026-11-08, 18:30 in New York (EST, UTC-5). */
const SUNDAY_EVENING = new Date("2026-11-08T18:30:00-05:00");
const DAY = 86_400_000;
const at = (daysAgo: number) => new Date(SUNDAY_EVENING.getTime() - daysAgo * DAY).toISOString();

let seq = 0;
/**
 * One decision INSERTED in its final state, with explicit kind, status and times (owner write: the
 * test sets the clock). The status guard runs on UPDATE (a hand-off needs an approval and a hand-off
 * row), and this tests the counting, not that path.
 */
async function decisionAt(
  db: Db,
  userId: string,
  o: { kind?: "reply" | "nudge" | "calendar_move"; status: string; created: string; decided?: string; occurred?: string; heldUntil?: string },
): Promise<string> {
  seq++;
  return withService(db, async (tx) => {
    const item = await tx.query<{ id: string }>(
      `insert into keel.inbox_items (user_id, source, external_id, kind, occurred_at, counterpart_addr, subject, body_text)
       values ($1, 'gmail', $2, 'email_in', $3::timestamptz, 'ines.halvorsen@example.com', 'Next steps', null) returning id`,
      [userId, `rcpt-${seq}`, o.occurred ?? o.created],
    );
    const d = await tx.query<{ id: string }>(
      `insert into keel.decisions (user_id, inbox_item_id, kind, status, title, who, why, context, draft, model, created_at, decided_at, held_until)
       values ($1, $2, $3, $4, 't', 'w', 'y', $5::jsonb, $6::jsonb, 'stub', $7::timestamptz, $8::timestamptz, $9::timestamptz) returning id`,
      [
        userId,
        item.rows[0]!.id,
        o.kind ?? "reply",
        o.status,
        JSON.stringify({ excerpt: null, occurredAt: o.occurred ?? o.created, suspicious: false }),
        JSON.stringify({ kind: "reply", to: [{ email: "ines.halvorsen@example.com", name: null }], subject: "Re: x", body: "b", inReplyTo: "t" }),
        o.created,
        o.decided ?? null,
        o.heldUntil ?? null,
      ],
    );
    return d.rows[0]!.id;
  });
}

async function seedWeek(db: Db, userId: string) {
  // In the window: 6 drafted.
  await decisionAt(db, userId, { status: "handed_off", created: at(3), decided: at(2) }); // loop closed
  await decisionAt(db, userId, { kind: "nudge", status: "killed", created: at(4), decided: at(1), occurred: at(10) }); // loop closed
  await decisionAt(db, userId, { kind: "calendar_move", status: "handed_off", created: at(2), decided: at(2) }); // not a loop
  await decisionAt(db, userId, { status: "held", created: at(1), decided: at(1), heldUntil: at(-1) }); // held, open later
  await decisionAt(db, userId, { kind: "nudge", status: "pending", created: at(2), occurred: at(9) }); // quiet: mail 9 days old
  await decisionAt(db, userId, { status: "pending", created: at(1), occurred: at(1) }); // open, not quiet
  // Before the window: not drafted this week, but still open and quiet.
  await decisionAt(db, userId, { status: "pending", created: at(8), occurred: at(8) });
  // Closed before the window: doesn't count.
  await decisionAt(db, userId, { status: "killed", created: at(12), decided: at(9) });
}

describe("the receipt reconciles with the decisions and executions tables", () => {
  it("drafted, handed to Gmail, killed, held; loops closed vs still quiet past 5 days; sent by Keel 0", async () => {
    const db = await db0();
    const a = await makeUser(db, "rae@example.com");
    await seedWeek(db, a.userId);
    const r = await withUser(db, a.userId, (tx) => weeklyReceiptTx(tx, a.userId, SUNDAY_EVENING));
    expect(r).toMatchObject({
      drafted: 6,
      handedOff: 2,
      killed: 1,
      held: 1,
      sentByKeel: 0,
      stillWaiting: 3,
      loopsClosed: 2,
      quietLoops: 2,
    });
    expect(QUIET_LOOP_DAYS).toBe(5);
    // Recount straight from the table, independently of the receipt's SQL.
    const from = at(7);
    expect(r.drafted).toBe(await count(db, "select count(*)::int as n from keel.decisions where user_id = $1 and created_at > $2::timestamptz", [a.userId, from]));
    expect(r.handedOff).toBe(
      await count(db, "select count(*)::int as n from keel.decisions where user_id = $1 and status = 'handed_off' and decided_at > $2::timestamptz", [a.userId, from]),
    );
    expect(r.sentByKeel).toBe(await count(db, "select count(*)::int as n from keel.executions where user_id = $1 and executor <> 'fake'", [a.userId]));
  });

  it("another user's decisions never reach the receipt", async () => {
    const db = await db0();
    const a = await makeUser(db, "rae@example.com");
    const b = await makeUser(db, "other@example.com");
    await seedWeek(db, b.userId);
    const r = await withUser(db, a.userId, (tx) => weeklyReceiptTx(tx, a.userId, SUNDAY_EVENING));
    expect(r).toMatchObject({ drafted: 0, loopsClosed: 0, quietLoops: 0, stillWaiting: 0 });
  });

  it("the receipt object carries no cost: the page and the push can't show it", async () => {
    const db = await db0();
    const a = await makeUser(db, "rae@example.com");
    const r = await withUser(db, a.userId, (tx) => weeklyReceiptTx(tx, a.userId, SUNDAY_EVENING));
    expect(Object.keys(r).filter((k) => /cost|usd|calls|token/i.test(k))).toEqual([]);
    const page = fs.readFileSync(path.join(process.cwd(), "app", "receipt", "page.tsx"), "utf8");
    expect(page).not.toMatch(/weekly_receipts|weeklyModelCost|cost_usd|costUsd/);
  });
});

describe("the Sunday push", () => {
  it("drafts, to Gmail, held, killed, loops closed vs quiet, sent by Keel; lock-screen length", () => {
    const p = weeklyReceiptPayload({ drafted: 18, handedOff: 11, held: 4, killed: 3, sentByKeel: 0, loopsClosed: 9, quietLoops: 2 });
    expect(p.body).toBe("18 drafts: 11 to Gmail, 4 held, 3 killed. 9 loops closed, 2 quiet. Sent by Keel: 0.");
    expect(p.url).toBe("/receipt");
    // Huge counts drop the loop clause, never the proof.
    const big = weeklyReceiptPayload({ drafted: 1880, handedOff: 1110, held: 400, killed: 370, sentByKeel: 0, loopsClosed: 999, quietLoops: 99 });
    expect(big.body.length).toBeLessThanOrEqual(90);
    expect(big.body).toMatch(/Sent by Keel: 0\.$/);
  });
});

async function usage(db: Db, userId: string, day: string, costUsd: number) {
  await withUser(db, userId, (tx) =>
    recordUsage(tx, { userId, now: new Date(`${day}T12:00:00Z`), provider: "stub", model: "stub-draft-1", usage: { ...ZERO_USAGE, inputTokens: 10 }, costUsd }),
  );
}

describe("the week's model cost: logged, internal, equal to the per-day ledger", () => {
  it("sums the 7 UTC days ending today, and nothing outside them", async () => {
    const db = await db0();
    const a = await makeUser(db, "rae@example.com");
    // SUNDAY_EVENING is 2026-11-08 23:30 UTC: the week is 11-02..11-08.
    await usage(db, a.userId, "2026-11-01", 5); // the day before: excluded
    await usage(db, a.userId, "2026-11-02", 0.125);
    await usage(db, a.userId, "2026-11-05", 0.25);
    await usage(db, a.userId, "2026-11-05", 0.0625); // same day, same model: one ledger row, two calls
    await usage(db, a.userId, "2026-11-08", 0.5);
    await usage(db, a.userId, "2026-11-09", 7); // later: excluded
    const c = await withUser(db, a.userId, (tx) => weeklyModelCostTx(tx, a.userId, SUNDAY_EVENING));
    expect(c).toMatchObject({ fromDay: "2026-11-02", toDay: "2026-11-08", calls: 4 });
    const ledger = await count(
      db,
      "select (sum(cost_usd) * 1000000)::int as n from keel.usage_ledger where user_id = $1 and day between '2026-11-02' and '2026-11-08'",
      [a.userId],
    );
    expect(Math.round(c.costUsd * 1e6)).toBe(ledger);
    expect(c.costUsd).toBeCloseTo(0.9375, 9);
  });

  it("Sunday 18:00 local writes one row per user with the counts and the cost; once; never on other days", async () => {
    const db = await db0();
    const a = await makeUser(db, "rae@example.com");
    const b = await makeUser(db, "other@example.com");
    await seedWeek(db, a.userId);
    await usage(db, a.userId, "2026-11-06", 0.3125);
    await usage(db, b.userId, "2026-11-07", 0.5);

    // Saturday evening and Sunday 17:59: nothing.
    expect((await recordWeeklyReceipts(db, new Date("2026-11-07T19:00:00-05:00"))).written).toBe(0);
    expect((await recordWeeklyReceipts(db, new Date("2026-11-08T17:59:00-05:00"))).written).toBe(0);

    expect(await recordWeeklyReceipts(db, SUNDAY_EVENING)).toEqual({ users: 2, written: 2, stoppedAtDeadline: false });
    // A later cron the same Sunday doesn't write again (and doesn't overwrite).
    expect((await recordWeeklyReceipts(db, new Date(SUNDAY_EVENING.getTime() + 15 * 60_000))).written).toBe(0);

    const row = (
      await withUser(db, a.userId, (tx) =>
        tx.query<Record<string, unknown>>(
          "select week_key, drafted, handed_off, held, killed, sent_by_keel, loops_closed, quiet_loops, model_calls, model_cost_usd::float8 as cost from keel.weekly_receipts",
        ),
      )
    ).rows;
    // RLS: a sees only its own row.
    expect(row).toHaveLength(1);
    const receipt = await withUser(db, a.userId, (tx) => weeklyReceiptTx(tx, a.userId, SUNDAY_EVENING));
    expect(row[0]).toMatchObject({
      week_key: "2026-11-08",
      drafted: receipt.drafted,
      handed_off: receipt.handedOff,
      held: receipt.held,
      killed: receipt.killed,
      sent_by_keel: 0,
      loops_closed: receipt.loopsClosed,
      quiet_loops: receipt.quietLoops,
      model_calls: 1,
    });
    expect(row[0]!.cost).toBeCloseTo(0.3125, 9);
    expect(await count(db, "select count(*)::int as n from keel.weekly_receipts")).toBe(2);
  });

  it("stops before the deadline instead of running past it", async () => {
    const db = await db0();
    await makeUser(db, "rae@example.com");
    expect(await recordWeeklyReceipts(db, SUNDAY_EVENING, { deadlineAt: 1_000, clock: () => 0 })).toEqual({ users: 0, written: 0, stoppedAtDeadline: true });
  });

  it("the row can't be rewritten by the user's own role (insert-once)", async () => {
    const db = await db0();
    const a = await makeUser(db, "rae@example.com");
    await recordWeeklyReceipts(db, SUNDAY_EVENING);
    await expect(withUser(db, a.userId, (tx) => tx.query("update keel.weekly_receipts set model_cost_usd = 0"))).rejects.toThrow(/permission denied/i);
  });
});
