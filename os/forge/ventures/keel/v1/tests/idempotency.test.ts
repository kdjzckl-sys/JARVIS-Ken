import fs from "node:fs";
import path from "node:path";
import { describe, expect, it } from "vitest";
import { withService } from "@/lib/db/client";
import { StubProvider } from "@/lib/model/stub";
import { type ModelProvider, type ModelRequest, type RawCompletion, TransientModelError } from "@/lib/model/types";
import { killDecision } from "@/lib/queue/repo";
import { runUserPass } from "@/lib/worker/pass";
import { RecordingTransport, T0, count, freshDb, makeUser, subscribePush, workerDeps } from "./helpers";

// (b) Rerunning the worker on the same fixture drafts nothing twice, spends nothing twice, and
// pushes once. The demo fixture yields 6 decisions: 4 replies (Ines, Sam, Theo, and the injection
// attempt from billing-desk), 1 nudge (Contoso invoice), 1 calendar move (design review).
// The newsletter is triaged "none". Model calls on a first pass: 5 triage + 6 drafts = 11.

const EXPECTED_DECISIONS = 6;
const EXPECTED_CALLS = 11;

describe("worker idempotency", () => {
  it("a rerun on the same fixture drafts nothing, calls no model and pushes nothing", async () => {
    const db = await freshDb();
    const u = await makeUser(db, "rae@example.com");
    await subscribePush(db, u.userId);
    const stub = new StubProvider();
    const transport = new RecordingTransport();

    const first = await runUserPass(workerDeps(db, { provider: stub, transport }), u.userId, "test");
    expect(first).toMatchObject({ status: "ok", decisionsDrafted: EXPECTED_DECISIONS, modelCalls: EXPECTED_CALLS, pushSent: true });
    expect(stub.calls).toHaveLength(EXPECTED_CALLS);
    expect(transport.sent).toHaveLength(1);
    expect(JSON.parse(transport.sent[0]!.payload)).toEqual({
      title: "Keel",
      body: "6 decisions drafted, nothing sent.",
      tag: "keel-drafts",
      url: "/",
    });

    const second = await runUserPass(workerDeps(db, { provider: stub, transport }), u.userId, "test");
    expect(second).toMatchObject({ status: "ok", decisionsDrafted: 0, itemsNew: 0, modelCalls: 0, pushSent: false });

    const later = new Date(T0.getTime() + 15 * 60_000);
    const third = await runUserPass(workerDeps(db, { provider: stub, transport, now: () => later }), u.userId, "test");
    expect(third).toMatchObject({ decisionsDrafted: 0, itemsNew: 0, modelCalls: 0 });

    expect(stub.calls).toHaveLength(EXPECTED_CALLS);
    expect(transport.sent).toHaveLength(1);
    expect(await count(db, "select count(*)::int as n from keel.decisions")).toBe(EXPECTED_DECISIONS);
    expect(await count(db, "select count(*)::int as n from keel.inbox_items")).toBe(7);
    expect(await count(db, "select count(*)::int as n from keel.usage_ledger")).toBeGreaterThan(0);
    await db.close();
  });

  it("two overlapping passes draft each item once", async () => {
    const db = await freshDb();
    const u = await makeUser(db, "rae@example.com");
    const stub = new StubProvider();
    const [r1, r2] = await Promise.all([
      runUserPass(workerDeps(db, { provider: stub }), u.userId, "test"),
      runUserPass(workerDeps(db, { provider: stub }), u.userId, "test"),
    ]);
    // P3-4: the second finds the user's running slot taken and does nothing at all.
    expect([r1.status, r2.status].sort()).toEqual(["busy", "ok"]);
    expect(r1.decisionsDrafted + r2.decisionsDrafted).toBe(EXPECTED_DECISIONS);
    expect(stub.calls).toHaveLength(EXPECTED_CALLS);
    expect(await count(db, "select count(*)::int as n from keel.decisions")).toBe(EXPECTED_DECISIONS);
    await db.close();
  });

  // P3-4: one running pass per user, whatever triggered it.
  it("a pass for a user who already has one running does nothing", async () => {
    const db = await freshDb();
    const u = await makeUser(db, "rae@example.com");
    await withService(db, (tx) =>
      tx.query("insert into keel.worker_runs (user_id, trigger, started_at) values ($1, 'cron', $2::timestamptz)", [
        u.userId,
        new Date(T0.getTime() - 60_000).toISOString(),
      ]),
    );
    const stub = new StubProvider();
    const r = await runUserPass(workerDeps(db, { provider: stub }), u.userId, "dev");
    expect(r).toMatchObject({ status: "busy", runId: null, decisionsDrafted: 0, modelCalls: 0 });
    expect(stub.calls).toHaveLength(0);
    expect(await count(db, "select count(*)::int as n from keel.inbox_items")).toBe(0);
    expect(await count(db, "select count(*)::int as n from keel.worker_runs where user_id = $1", [u.userId])).toBe(1);
    await db.close();
  });

  it("a pass that died while running is reaped after 10 minutes, then the user runs again", async () => {
    const db = await freshDb();
    const u = await makeUser(db, "rae@example.com");
    const dead = await withService(db, (tx) =>
      tx.query<{ id: string }>("insert into keel.worker_runs (user_id, trigger, started_at) values ($1, 'cron', $2::timestamptz) returning id", [
        u.userId,
        new Date(T0.getTime() - 11 * 60_000).toISOString(),
      ]),
    );
    const r = await runUserPass(workerDeps(db), u.userId, "test");
    expect(r).toMatchObject({ status: "ok", decisionsDrafted: EXPECTED_DECISIONS });
    const old = await withService(db, (tx) =>
      tx.query<{ status: string; error: string | null }>("select status, error from keel.worker_runs where id = $1", [dead.rows[0]!.id]),
    );
    expect(old.rows[0]).toMatchObject({ status: "error", error: expect.stringMatching(/abandoned/) });
    await db.close();
  });

  it("near its deadline a pass starts no model call and leaves every item for the next pass", async () => {
    const db = await freshDb();
    const u = await makeUser(db, "rae@example.com");
    const stub = new StubProvider();
    const slow: ModelProvider = {
      name: "stub",
      worstCaseMs: 25_000,
      modelFor: (t) => stub.modelFor(t),
      price: () => stub.price(),
      complete: (req) => stub.complete(req),
    };
    // 20 s left, but one call can take 25 s: nothing may start.
    const tight = await runUserPass({ ...workerDeps(db, { provider: slow }), deadlineAt: Date.now() + 20_000 }, u.userId, "test");
    expect(tight).toMatchObject({ status: "ok", deadlineHit: true, modelCalls: 0, decisionsDrafted: 0 });
    expect(stub.calls).toHaveLength(0);
    expect(await count(db, "select count(*)::int as n from keel.inbox_items where processed_at is not null or claimed_at is not null")).toBe(0);
    // With room, the next pass does the work.
    const roomy = await runUserPass({ ...workerDeps(db, { provider: slow }), deadlineAt: Date.now() + 3_600_000 }, u.userId, "test");
    expect(roomy).toMatchObject({ status: "ok", modelCalls: EXPECTED_CALLS, decisionsDrafted: EXPECTED_DECISIONS });
    expect(roomy.deadlineHit).toBeUndefined();
    await db.close();
  });

  it("a killed draft is never raised again", async () => {
    const db = await freshDb();
    const u = await makeUser(db, "rae@example.com");
    await runUserPass(workerDeps(db), u.userId, "test");
    const ines = await withService(db, (tx) =>
      tx.query<{ id: string }>("select id from keel.decisions where title = 'Reply to Ines Halvorsen'"),
    );
    await killDecision(db, u.userId, ines.rows[0]!.id, T0);
    await runUserPass(workerDeps(db), u.userId, "test");
    const rows = await withService(db, (tx) =>
      tx.query<{ status: string }>("select status from keel.decisions where title = 'Reply to Ines Halvorsen'"),
    );
    expect(rows.rows.map((r) => r.status)).toEqual(["killed"]);
    await db.close();
  });

  it("a transient model failure retries only that item on the next pass", async () => {
    const db = await freshDb();
    const u = await makeUser(db, "rae@example.com");
    const stub = new StubProvider();
    let failSam = true;
    const flaky: ModelProvider = {
      name: "stub",
      modelFor: (t) => stub.modelFor(t),
      price: () => stub.price(),
      async complete(req: ModelRequest): Promise<RawCompletion> {
        if (failSam && req.schemaName === "reply_draft" && req.untrusted.text.includes("SENDER_NAME: Sam Ortiz-Wren")) {
          throw new TransientModelError("simulated 529");
        }
        return stub.complete(req);
      },
    };
    const first = await runUserPass(workerDeps(db, { provider: flaky }), u.userId, "test");
    expect(first.decisionsDrafted).toBe(EXPECTED_DECISIONS - 1);
    failSam = false;
    const callsBefore = stub.calls.length;
    const second = await runUserPass(workerDeps(db, { provider: flaky }), u.userId, "test");
    expect(second.decisionsDrafted).toBe(1);
    // Only Sam's item is retried: one triage + one draft.
    expect(stub.calls.length - callsBefore).toBe(2);
    expect(await count(db, "select count(*)::int as n from keel.decisions")).toBe(EXPECTED_DECISIONS);
    await db.close();
  });
});

describe("every pass trigger has a deadline (ultron N-2)", () => {
  // The list of trigger files is found by walking app/ and scripts/, not written down here, so a
  // new trigger without a deadline fails this test instead of slipping past it.
  const root = process.cwd();
  function walk(dir: string): string[] {
    return fs.readdirSync(dir, { withFileTypes: true }).flatMap((e) => {
      const p = path.join(dir, e.name);
      if (e.isDirectory()) return e.name === "node_modules" || e.name.startsWith(".") ? [] : walk(p);
      // .ts/.tsx only: the triggers are TypeScript, and scripts/mutation-check.mjs carries mutant
      // strings that would otherwise be read as triggers.
      return /\.tsx?$/.test(e.name) ? [p] : [];
    });
  }
  const calls = ["app", "scripts"].flatMap((d) =>
    walk(path.join(root, d)).flatMap((file) => {
      const src = fs.readFileSync(file, "utf8");
      return [...src.matchAll(/workerDepsFromEnv\(([^)]*)\)/g)].map((m) => ({ file: path.relative(root, file), args: m[1]! }));
    }),
  );

  it("finds the triggers it is checking (cron, onboarding, dev run-pass, the CLI)", () => {
    const files = new Set(calls.map((c) => c.file.split(path.sep).join("/")));
    for (const f of ["app/api/cron/worker/route.ts", "app/api/onboarding/start/route.ts", "app/api/dev/run-pass/route.ts", "scripts/worker-once.ts"]) {
      expect(files).toContain(f);
    }
  });

  it("each one passes deadlineAt", () => {
    for (const c of calls) expect({ file: c.file, hasDeadline: /deadlineAt/.test(c.args) }).toEqual({ file: c.file, hasDeadline: true });
  });
});
