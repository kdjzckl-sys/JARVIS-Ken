import { afterAll, beforeAll, describe, expect, it } from "vitest";
import { type Db, withService, withUser } from "@/lib/db/client";
import { type TestUser, freshDb, makeUser, seedDecision } from "./helpers";

// The DB half of the boundary: RLS, column grants and the invariant triggers, exercised on the
// real migration file running in PGlite.

let db: Db;
let a: TestUser;
let b: TestUser;
let decA: string;
let decB: string;

beforeAll(async () => {
  db = await freshDb();
  a = await makeUser(db, "rae@example.com");
  b = await makeUser(db, "other@example.com", "Other Person");
  decA = await seedDecision(db, a.userId);
  decB = await seedDecision(db, b.userId);
});

afterAll(async () => {
  await db.close();
});

describe("row level security", () => {
  it("a user sees only their own decisions, even with no WHERE clause", async () => {
    const rows = await withUser(db, a.userId, (tx) => tx.query<{ id: string }>("select id from keel.decisions"));
    expect(rows.rows.map((r) => r.id)).toEqual([decA]);
  });

  it("cannot update another user's decision (0 rows)", async () => {
    const r = await withUser(db, a.userId, (tx) =>
      tx.query("update keel.decisions set status = 'killed' where id = $1 returning id", [decB]),
    );
    expect(r.rows).toHaveLength(0);
    const still = await withService(db, (tx) => tx.query<{ status: string }>("select status from keel.decisions where id = $1", [decB]));
    expect(still.rows[0]?.status).toBe("pending");
  });

  it("cannot insert a row owned by another user", async () => {
    await expect(
      withUser(db, a.userId, (tx) =>
        tx.query(
          "insert into keel.worker_runs (user_id, trigger) values ($1, 'test')",
          [b.userId],
        ),
      ),
    ).rejects.toThrow(/row-level security/i);
  });

  it("with no user set, keel_user sees nothing", async () => {
    const rows = await db.transaction(async (tx) => {
      await tx.query("set local role keel_user");
      return tx.query("select id from keel.decisions");
    });
    expect(rows.rows).toHaveLength(0);
  });

  it("keel_user cannot read sessions at all", async () => {
    await expect(withUser(db, a.userId, (tx) => tx.query("select * from keel.sessions"))).rejects.toThrow(/permission denied/i);
  });

  it("keel_user can only update approvals.consumed_at (column grant)", async () => {
    await expect(
      withUser(db, a.userId, (tx) => tx.query("update keel.approvals set user_id = $1", [b.userId])),
    ).rejects.toThrow(/permission denied/i);
  });

  it("cannot write an approval for another user's session", async () => {
    await expect(
      withUser(db, a.userId, (tx) =>
        tx.query(
          "insert into keel.approvals (user_id, decision_id, session_id, draft_version, expires_at) values ($1, $2, $3, 1, now() + interval '1 minute')",
          [a.userId, decA, b.sessionId],
        ),
      ),
    ).rejects.toThrow();
  });

  it("an approval cannot live longer than 15 minutes", async () => {
    await expect(
      withUser(db, a.userId, (tx) =>
        tx.query(
          "insert into keel.approvals (user_id, decision_id, session_id, draft_version, expires_at) values ($1, $2, $3, 1, now() + interval '1 hour')",
          [a.userId, decA, a.sessionId],
        ),
      ),
    ).rejects.toThrow(/check constraint/i);
  });
});

describe("invariant triggers", () => {
  it("an execution without an approval is refused by the database", async () => {
    const fakeApproval = "00000000-0000-4000-8000-000000000000";
    await expect(
      withUser(db, a.userId, (tx) =>
        tx.query(
          "insert into keel.executions (user_id, decision_id, approval_id, status, executor, effect) values ($1, $2, $3, 'pending', 'fake', '{}'::jsonb)",
          [a.userId, decA, fakeApproval],
        ),
      ),
    ).rejects.toThrow(/requires an approval|violates foreign key/i);
  });

  it("an execution against an unconsumed approval is refused by the database", async () => {
    await expect(
      withUser(db, a.userId, async (tx) => {
        const ap = await tx.query<{ id: string }>(
          "insert into keel.approvals (user_id, decision_id, session_id, draft_version, expires_at) values ($1, $2, $3, 1, now() + interval '1 minute') returning id",
          [a.userId, decA, a.sessionId],
        );
        await tx.query(
          "insert into keel.executions (user_id, decision_id, approval_id, status, executor, effect) values ($1, $2, $3, 'pending', 'fake', '{}'::jsonb)",
          [a.userId, decA, ap.rows[0]!.id],
        );
      }),
    ).rejects.toThrow(/has not been consumed/i);
  });

  it("only the fake executor exists in phase 1", async () => {
    await expect(
      withUser(db, a.userId, async (tx) => {
        const ap = await tx.query<{ id: string }>(
          "insert into keel.approvals (user_id, decision_id, session_id, draft_version, expires_at, consumed_at) values ($1, $2, $3, 1, now() + interval '1 minute', now()) returning id",
          [a.userId, decA, a.sessionId],
        );
        await tx.query(
          "insert into keel.executions (user_id, decision_id, approval_id, status, executor, effect) values ($1, $2, $3, 'pending', 'gmail', '{}'::jsonb)",
          [a.userId, decA, ap.rows[0]!.id],
        );
      }),
    ).rejects.toThrow(/check constraint/i);
  });

  it("a decision cannot be marked executed without a completed execution", async () => {
    await expect(
      withUser(db, a.userId, (tx) => tx.query("update keel.decisions set status = 'executed' where id = $1", [decA])),
    ).rejects.toThrow(/without a completed execution/i);
  });

  it("editing a draft bumps its version; terminal states stay terminal", async () => {
    const v = await withUser(db, a.userId, (tx) =>
      tx.query<{ draft_version: number }>(
        "update keel.decisions set draft = jsonb_set(draft, '{body}', '\"edited\"') where id = $1 returning draft_version",
        [decA],
      ),
    );
    expect(v.rows[0]?.draft_version).toBe(2);
    await withUser(db, a.userId, (tx) => tx.query("update keel.decisions set status = 'killed' where id = $1", [decA]));
    await expect(
      withUser(db, a.userId, (tx) => tx.query("update keel.decisions set status = 'pending' where id = $1", [decA])),
    ).rejects.toThrow(/cannot change/i);
  });
});
