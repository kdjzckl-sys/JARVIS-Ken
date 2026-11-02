import fs from "node:fs";
import path from "node:path";
import { afterAll, beforeAll, beforeEach, describe, expect, it } from "vitest";
import { revokeSession } from "@/lib/auth/session";
import { sendEnabled } from "@/lib/config";
import { type Db, withService, withUser } from "@/lib/db/client";
import { editDraftBody, killDecision } from "@/lib/queue/repo";
import { type SendDeps, type SessionCtx, approveDecision, createApproval, executeApproval } from "@/lib/send/executor";
import { FakeExecutor } from "@/lib/send/fake";
import { T0, type TestUser, count, freshDb, makeUser, newSession, seedDecision } from "./helpers";

// (a) Nothing is sent or moved without a valid approval row tied to the acting user's session,
// and only when KEEL_SEND_ENABLED is exactly "true". The happy path executes exactly once.

let db: Db;
let a: TestUser;
let b: TestUser;
let exec: FakeExecutor;
const ctx = (u: TestUser, sessionId = u.sessionId): SessionCtx => ({ userId: u.userId, sessionId });
const deps = (enabled: boolean): SendDeps => ({ db, executor: exec, sendEnabled: () => enabled });

async function executions(decisionId: string, status?: string): Promise<number> {
  return status
    ? count(db, "select count(*)::int as n from keel.executions where decision_id = $1 and status = $2", [decisionId, status])
    : count(db, "select count(*)::int as n from keel.executions where decision_id = $1", [decisionId]);
}

async function statusOf(decisionId: string): Promise<string> {
  const r = await withService(db, (tx) => tx.query<{ status: string }>("select status from keel.decisions where id = $1", [decisionId]));
  return r.rows[0]!.status;
}

beforeAll(async () => {
  db = await freshDb();
  a = await makeUser(db, "rae@example.com");
  b = await makeUser(db, "other@example.com", "Other Person");
});

afterAll(async () => {
  await db.close();
});

beforeEach(() => {
  exec = new FakeExecutor();
});

describe("blocked paths", () => {
  it("missing approval: nothing executes", async () => {
    const dec = await seedDecision(db, a.userId);
    for (const missing of [undefined, null, ""]) {
      const r = await executeApproval(deps(true), ctx(a), dec, missing);
      expect(r).toMatchObject({ ok: false, code: "approval_invalid" });
    }
    expect(exec.outbox).toHaveLength(0);
    expect(await executions(dec)).toBe(0);
    expect(await statusOf(dec)).toBe("pending");
  });

  it("forged approval id (a random uuid, and an injection-shaped string): nothing executes", async () => {
    const dec = await seedDecision(db, a.userId);
    const forged = await executeApproval(deps(true), ctx(a), dec, "5f0c6b8e-3d1a-4c2b-9e7f-0a1b2c3d4e5f");
    const shaped = await executeApproval(deps(true), ctx(a), dec, "1' or '1'='1");
    expect(forged).toMatchObject({ ok: false, code: "approval_invalid" });
    expect(shaped).toMatchObject({ ok: false, code: "approval_invalid" });
    expect(exec.outbox).toHaveLength(0);
    expect(await executions(dec)).toBe(0);
  });

  it("an approval belonging to another user: nothing executes, and theirs stays unspent", async () => {
    const decA = await seedDecision(db, a.userId);
    const decB = await seedDecision(db, b.userId);
    const apB = await createApproval(db, ctx(b), decB, 1);
    expect(apB.ok).toBe(true);
    if (!apB.ok) return;

    expect(await executeApproval(deps(true), ctx(a), decB, apB.approvalId)).toMatchObject({ ok: false, code: "approval_invalid" });
    expect(await executeApproval(deps(true), ctx(a), decA, apB.approvalId)).toMatchObject({ ok: false, code: "approval_invalid" });
    // A cannot even create an approval on B's decision.
    expect(await createApproval(db, ctx(a), decB, 1)).toMatchObject({ ok: false, code: "decision_invalid" });

    expect(exec.outbox).toHaveLength(0);
    expect(await count(db, "select count(*)::int as n from keel.approvals where id = $1 and consumed_at is null", [apB.approvalId])).toBe(1);
  });

  it("an approval made by one session cannot be spent by another session of the same user", async () => {
    const dec = await seedDecision(db, a.userId);
    const otherSession = await newSession(db, a.userId);
    const ap = await createApproval(db, ctx(a), dec, 1);
    if (!ap.ok) throw new Error("setup");
    const r = await executeApproval(deps(true), ctx(a, otherSession), dec, ap.approvalId);
    expect(r).toMatchObject({ ok: false, code: "approval_invalid" });
    expect(exec.outbox).toHaveLength(0);
  });

  it("a revoked session can neither approve nor spend an approval", async () => {
    const dec = await seedDecision(db, a.userId);
    const sid = await newSession(db, a.userId);
    const ap = await createApproval(db, ctx(a, sid), dec, 1);
    if (!ap.ok) throw new Error("setup");
    await revokeSession(db, sid);
    expect(await executeApproval(deps(true), ctx(a, sid), dec, ap.approvalId)).toMatchObject({ ok: false, code: "no_session" });
    expect(await createApproval(db, ctx(a, sid), dec, 1)).toMatchObject({ ok: false, code: "no_session" });
    expect(await executeApproval(deps(true), null, dec, ap.approvalId)).toMatchObject({ ok: false, code: "no_session" });
    expect(exec.outbox).toHaveLength(0);
  });

  it("a replayed (consumed) approval executes nothing the second time", async () => {
    const dec = await seedDecision(db, a.userId);
    const ap = await createApproval(db, ctx(a), dec, 1);
    if (!ap.ok) throw new Error("setup");
    expect(await executeApproval(deps(true), ctx(a), dec, ap.approvalId)).toMatchObject({ ok: true });
    expect(await executeApproval(deps(true), ctx(a), dec, ap.approvalId)).toMatchObject({ ok: false, code: "approval_invalid" });
    expect(exec.outbox).toHaveLength(1);
    expect(await executions(dec, "done")).toBe(1);
  });

  it("an expired approval executes nothing", async () => {
    const dec = await seedDecision(db, a.userId);
    const ap = await createApproval(db, ctx(a), dec, 1);
    if (!ap.ok) throw new Error("setup");
    await withService(db, (tx) =>
      tx.query(
        "update keel.approvals set created_at = now() - interval '1 hour', expires_at = now() - interval '58 minutes' where id = $1",
        [ap.approvalId],
      ),
    );
    expect(await executeApproval(deps(true), ctx(a), dec, ap.approvalId)).toMatchObject({ ok: false, code: "approval_invalid" });
    expect(exec.outbox).toHaveLength(0);
  });

  it("an approval for one decision cannot execute a different decision", async () => {
    const dec1 = await seedDecision(db, a.userId);
    const dec2 = await seedDecision(db, a.userId);
    const ap = await createApproval(db, ctx(a), dec1, 1);
    if (!ap.ok) throw new Error("setup");
    expect(await executeApproval(deps(true), ctx(a), dec2, ap.approvalId)).toMatchObject({ ok: false, code: "approval_invalid" });
    expect(exec.outbox).toHaveLength(0);
  });

  it("a draft edited after approval is not sent", async () => {
    const dec = await seedDecision(db, a.userId);
    const ap = await createApproval(db, ctx(a), dec, 1);
    if (!ap.ok) throw new Error("setup");
    expect(await editDraftBody(db, a.userId, dec, 1, "Hi Ines,\n\nDifferent text.\n\nRae")).toMatchObject({ ok: true, draftVersion: 2 });
    expect(await executeApproval(deps(true), ctx(a), dec, ap.approvalId)).toMatchObject({ ok: false, code: "draft_changed" });
    expect(exec.outbox).toHaveLength(0);
  });

  it("a draft with an unfilled [[fill: ...]] is not sent", async () => {
    const dec = await seedDecision(db, a.userId, "Hi Ines,\n\nThursday at [[fill: a time]] works.\n\nRae");
    expect(await approveDecision(deps(true), ctx(a), dec, 1)).toMatchObject({ ok: false, code: "needs_fill_in" });
    expect(exec.outbox).toHaveLength(0);
  });

  // P3-1: malformed markers used to slip past the server guard.
  it("a malformed fill-in marker still blocks the send", async () => {
    for (const body of [
      "Hi Ines,\n\nThe total is [[ fill: the amount ]].\n\nRae",
      "Hi Ines,\n\nThe total is [[fill: the ] amount]].\n\nRae",
      "Hi Ines,\n\nThe total is [[fill: the amount\n\nRae",
      `Hi Ines,\n\nThe total is [[fill: ${"x".repeat(250)}]].\n\nRae`,
      "Hi Ines,\n\nThe total is [[FILL]].\n\nRae",
      "Hi Ines,\n\nThe total is [[\tfill - amount]].\n\nRae",
    ]) {
      const dec = await seedDecision(db, a.userId, body);
      expect(await approveDecision(deps(true), ctx(a), dec, 1)).toMatchObject({ ok: false, code: "needs_fill_in" });
      expect(await executions(dec)).toBe(0);
    }
    expect(exec.outbox).toHaveLength(0);
  });

  // P3-5: provenance. A non-fixture decision can't be run by the fake executor, so a fixture
  // decision on a real account can never become a real send after the executor swap either.
  // v1.1: approveDecision() hands real-source decisions to Gmail (tests/handoff.test.ts), so this
  // drives the executor layer itself: even an approval that reaches executeApproval() for a gmail
  // or gcal decision is refused there.
  it("an effect from a source the executor may not act on is refused, with the flag on", async () => {
    for (const source of ["gmail", "gcal"] as const) {
      const dec = await seedDecision(db, a.userId, undefined, { source });
      const ap = await createApproval(db, ctx(a), dec, 1);
      if (!ap.ok) throw new Error("setup");
      const r = await executeApproval(deps(true), ctx(a), dec, ap.approvalId);
      expect(r).toMatchObject({ ok: false, code: "wrong_source", executor: "fake" });
      expect(await executions(dec)).toBe(0);
      expect(await statusOf(dec)).toBe("pending");
    }
    expect(exec.outbox).toHaveLength(0);
  });

  it("the database refuses an execution whose inbox-item source doesn't match the executor", async () => {
    const dec = await seedDecision(db, a.userId, undefined, { source: "gmail" });
    await expect(
      withUser(db, a.userId, async (tx) => {
        const ap = await tx.query<{ id: string }>(
          "insert into keel.approvals (user_id, decision_id, session_id, draft_version, expires_at, consumed_at) values ($1, $2, $3, 1, now() + interval '1 minute', now()) returning id",
          [a.userId, dec, a.sessionId],
        );
        await tx.query(
          "insert into keel.executions (user_id, decision_id, approval_id, status, executor, effect) values ($1, $2, $3, 'pending', 'fake', '{}'::jsonb)",
          [a.userId, dec, ap.rows[0]!.id],
        );
      }),
    ).rejects.toThrow(/may not run an effect that came from source gmail/);
    expect(await executions(dec)).toBe(0);
  });

  it("a killed decision cannot be executed", async () => {
    const dec = await seedDecision(db, a.userId);
    await killDecision(db, a.userId, dec, T0);
    expect(await approveDecision(deps(true), ctx(a), dec, 1)).toMatchObject({ ok: false, code: "decision_invalid" });
    expect(exec.outbox).toHaveLength(0);
  });

  it("flag off: a perfect approval is recorded as blocked and nothing executes", async () => {
    const dec = await seedDecision(db, a.userId);
    const r = await approveDecision(deps(false), ctx(a), dec, 1);
    expect(r).toMatchObject({ ok: false, code: "send_disabled", status: "blocked" });
    expect(exec.outbox).toHaveLength(0);
    expect(await executions(dec, "blocked")).toBe(1);
    expect(await executions(dec, "done")).toBe(0);
    expect(await statusOf(dec)).toBe("blocked");
  });

  it("the flag is on only for the exact string \"true\"", () => {
    for (const v of [undefined, "", "TRUE", "True", "1", "yes", "on", " true", "true "]) {
      expect(sendEnabled({ KEEL_SEND_ENABLED: v } as unknown as NodeJS.ProcessEnv)).toBe(false);
    }
    expect(sendEnabled({ KEEL_SEND_ENABLED: "true" } as unknown as NodeJS.ProcessEnv)).toBe(true);
  });
});

describe("happy path", () => {
  it("a valid approval from the acting session, with the flag on, executes exactly once", async () => {
    const dec = await seedDecision(db, a.userId);
    const r = await approveDecision(deps(true), ctx(a), dec, 1);
    expect(r).toMatchObject({ ok: true, status: "executed" });
    expect(exec.outbox).toHaveLength(1);
    expect(exec.outbox[0]!.effect).toMatchObject({
      type: "send_email",
      to: [{ email: "ines.halvorsen@example.com", name: "Ines Halvorsen" }],
      subject: "Re: Next steps",
    });
    expect(await executions(dec, "done")).toBe(1);
    expect(await statusOf(dec)).toBe("executed");
    // A second tap on an executed decision does nothing.
    expect(await approveDecision(deps(true), ctx(a), dec, 1)).toMatchObject({ ok: false, code: "decision_invalid" });
    expect(exec.outbox).toHaveLength(1);
  });

  it("two concurrent spends of one approval execute once", async () => {
    const dec = await seedDecision(db, a.userId);
    const ap = await createApproval(db, ctx(a), dec, 1);
    if (!ap.ok) throw new Error("setup");
    const [r1, r2] = await Promise.all([
      executeApproval(deps(true), ctx(a), dec, ap.approvalId),
      executeApproval(deps(true), ctx(a), dec, ap.approvalId),
    ]);
    expect([r1.ok, r2.ok].filter(Boolean)).toHaveLength(1);
    expect(exec.outbox).toHaveLength(1);
    expect(await executions(dec, "done")).toBe(1);
  });

  // ultron's test 3: two DIFFERENT approvals of one decision, from two live sessions (say a phone
  // and a laptop), spent at once.
  it("two approvals of one decision from two live sessions, spent concurrently, execute once", async () => {
    const dec = await seedDecision(db, a.userId);
    const phone = await newSession(db, a.userId);
    const laptop = await newSession(db, a.userId);
    const ap1 = await createApproval(db, ctx(a, phone), dec, 1);
    const ap2 = await createApproval(db, ctx(a, laptop), dec, 1);
    if (!ap1.ok || !ap2.ok) throw new Error("setup");
    const results = await Promise.all([
      executeApproval(deps(true), ctx(a, phone), dec, ap1.approvalId),
      executeApproval(deps(true), ctx(a, laptop), dec, ap2.approvalId),
    ]);
    expect(results.filter((r) => r.ok)).toHaveLength(1);
    expect(results.filter((r) => !r.ok).map((r) => (r.ok ? null : r.code))).toEqual(["decision_invalid"]);
    expect(exec.outbox).toHaveLength(1);
    expect(await executions(dec)).toBe(1);
    expect(await executions(dec, "done")).toBe(1);
    expect(await statusOf(dec)).toBe("executed");
  });

  it("the database allows one live execution per decision, whichever approval it came from", async () => {
    const dec = await seedDecision(db, a.userId);
    expect(await approveDecision(deps(true), ctx(a), dec, 1)).toMatchObject({ ok: true });
    // A second consumed approval, written straight to the DB past every app check.
    await expect(
      withUser(db, a.userId, async (tx) => {
        const ap = await tx.query<{ id: string }>(
          "insert into keel.approvals (user_id, decision_id, session_id, draft_version, expires_at, consumed_at) values ($1, $2, $3, 1, now() + interval '1 minute', now()) returning id",
          [a.userId, dec, a.sessionId],
        );
        await tx.query(
          "insert into keel.executions (user_id, decision_id, approval_id, status, executor, effect) values ($1, $2, $3, 'pending', 'fake', '{}'::jsonb)",
          [a.userId, dec, ap.rows[0]!.id],
        );
      }),
    ).rejects.toThrow(/executions_one_live_per_decision|duplicate key/);
    expect(await executions(dec)).toBe(1);
  });

  it("every result names the executor that was wired", async () => {
    const dec = await seedDecision(db, a.userId);
    expect(await approveDecision(deps(true), ctx(a), dec, 1)).toMatchObject({
      ok: true,
      executor: "fake",
      message: "Approved. The phase-1 fake executor recorded it; nothing actually left Keel.",
    });
    expect(await executeApproval(deps(true), null, dec, "x")).toMatchObject({ ok: false, code: "no_session", executor: "fake" });
  });
});

describe("structure", () => {
  it("the worker has no path to the executor", () => {
    const src = fs.readFileSync(path.join(process.cwd(), "lib", "worker", "pass.ts"), "utf8");
    expect(src).not.toMatch(/from\s+["'][^"']*send\//);
    expect(src).not.toMatch(/keel\.approvals|keel\.executions/);
  });

  it("Executor.perform() has exactly one call site, inside the executor module", () => {
    const sites: string[] = [];
    const walk = (dir: string) => {
      for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
        const p = path.join(dir, e.name);
        if (e.isDirectory()) walk(p);
        else if (/\.tsx?$/.test(e.name)) {
          const n = (fs.readFileSync(p, "utf8").match(/\.perform\(/g) ?? []).length;
          for (let i = 0; i < n; i++) sites.push(path.relative(process.cwd(), p).split(path.sep).join("/"));
        }
      }
    };
    for (const d of ["lib", "app", "components"]) walk(path.join(process.cwd(), d));
    expect(sites).toEqual(["lib/send/executor.ts"]);
  });

  it("only the approve route reaches approveDecision", () => {
    const routes: string[] = [];
    const walk = (dir: string) => {
      for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
        const p = path.join(dir, e.name);
        if (e.isDirectory()) walk(p);
        else if (e.name === "route.ts" && /approveDecision|executeApproval/.test(fs.readFileSync(p, "utf8"))) routes.push(p);
      }
    };
    walk(path.join(process.cwd(), "app"));
    expect(routes.map((p) => path.relative(process.cwd(), p).split(path.sep).join("/"))).toEqual([
      "app/api/decisions/[id]/decide/route.ts",
    ]);
  });
});
