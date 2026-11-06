import { describe, expect, it } from "vitest";
import { DEFAULT_MONTHLY_BUDGET_USD, monthlyBudgetUsd } from "@/lib/config";
import { passCostSummary } from "@/lib/budget/guard";
import { withService, withUser } from "@/lib/db/client";
import { anthropicPrice, costUsd, estimateMaxCostUsd } from "@/lib/model/pricing";
import { triageRequest } from "@/lib/model/prompts";
import { StubProvider } from "@/lib/model/stub";
import { runUserPass } from "@/lib/worker/pass";
import { T0, count, freshDb, makeUser, workerDeps } from "./helpers";

// (d) The budget guard pauses the worker at the cap, logs tokens and cost per user per day, and
// never lets month-to-date spend pass the cap (it checks a worst-case estimate before each call).

// A deliberately expensive stub: $1,000 per million tokens, i.e. $0.001 per token. With it, the
// first queued item (the Contoso nudge) has a worst-case estimate of about $6.6 and really costs
// about $0.4; every email item after it reserves about $10.9 (triage + draft, worst case). A cap of
// $8.50 therefore admits exactly one call, with roughly 2,000 bytes of slack on either side.
const pricey = () => new StubProvider({ pricePerMTok: 1_000 });
const CAP = 8.5;

async function ledgerTotal(db: Awaited<ReturnType<typeof freshDb>>, userId: string): Promise<number> {
  const r = await withService(db, (tx) =>
    tx.query<{ total: number }>("select coalesce(sum(cost_usd), 0)::float8 as total from keel.usage_ledger where user_id = $1", [userId]),
  );
  return Number(r.rows[0]!.total);
}

describe("budget guard", () => {
  it("defaults to $25/month and only accepts a sane override", () => {
    expect(DEFAULT_MONTHLY_BUDGET_USD).toBe(25);
    const env = (o: Record<string, string>) => o as unknown as NodeJS.ProcessEnv;
    expect(monthlyBudgetUsd(env({}))).toBe(25);
    expect(monthlyBudgetUsd(env({ KEEL_MONTHLY_BUDGET_USD: "40" }))).toBe(40);
    expect(monthlyBudgetUsd(env({ KEEL_MONTHLY_BUDGET_USD: "abc" }))).toBe(25);
    expect(monthlyBudgetUsd(env({ KEEL_MONTHLY_BUDGET_USD: "-5" }))).toBe(25);
  });

  it("pauses at the cap, without ever spending past it", async () => {
    const db = await freshDb();
    const u = await makeUser(db, "rae@example.com");
    const cap = CAP;
    const stub = pricey();
    const r = await runUserPass(workerDeps(db, { provider: stub, budgetUsd: cap }), u.userId, "test");
    expect(r.status).toBe("paused_budget");
    expect(r.modelCalls).toBe(1); // a full pass needs 11 calls; the cap admits one
    expect(r.decisionsDrafted).toBe(1);
    const spent = await ledgerTotal(db, u.userId);
    expect(spent).toBeGreaterThan(0);
    expect(spent).toBeLessThanOrEqual(cap);
    // Unfinished items were released for a later pass, not left claimed.
    expect(await count(db, "select count(*)::int as n from keel.inbox_items where processed_at is null and claimed_at is null")).toBeGreaterThan(0);
    expect(await count(db, "select count(*)::int as n from keel.inbox_items where processed_at is null and claimed_at is not null")).toBe(0);

    // The next pass at the same cap stays paused and makes no call.
    const callsBefore = stub.calls.length;
    const again = await runUserPass(workerDeps(db, { provider: stub, budgetUsd: cap }), u.userId, "test");
    expect(again.status).toBe("paused_budget");
    expect(again.modelCalls).toBe(0);
    expect(stub.calls.length).toBe(callsBefore);

    const run = await withService(db, (tx) =>
      tx.query<{ status: string }>("select status from keel.worker_runs where id = $1", [again.runId]),
    );
    expect(run.rows[0]!.status).toBe("paused_budget");
    await db.close();
  });

  it("a user already at the cap is paused before the connector is even read", async () => {
    const db = await freshDb();
    const u = await makeUser(db, "rae@example.com");
    await withService(db, (tx) =>
      tx.query(
        "insert into keel.usage_ledger (user_id, day, provider, model, calls, cost_usd) values ($1, $2::date, 'anthropic', 'claude-sonnet-5-5', 100, 25)",
        [u.userId, T0.toISOString().slice(0, 10)],
      ),
    );
    let fetched = false;
    const r = await runUserPass(
      workerDeps(db, {
        snapshot: () => {
          fetched = true;
          return { inbound: [], awaiting: [], events: [] };
        },
      }),
      u.userId,
      "test",
    );
    expect(r).toMatchObject({ status: "paused_budget", modelCalls: 0 });
    expect(fetched).toBe(false);
    await db.close();
  });

  it("is per user, honours a per-user override, and resumes when the cap is raised", async () => {
    const db = await freshDb();
    const a = await makeUser(db, "rae@example.com");
    const b = await makeUser(db, "other@example.com", "Other Person");
    const cap = CAP;
    const ra = await runUserPass(workerDeps(db, { provider: pricey(), budgetUsd: cap }), a.userId, "test");
    expect(ra.status).toBe("paused_budget");
    // B has its own (larger) budget and is unaffected by A.
    await withService(db, (tx) => tx.query("update keel.users set monthly_budget_usd = 100 where id = $1", [b.userId]));
    const rb = await runUserPass(workerDeps(db, { provider: pricey(), budgetUsd: cap }), b.userId, "test");
    expect(rb).toMatchObject({ status: "ok", decisionsDrafted: 6 });
    // Raise A's cap: the next pass finishes what was left.
    await withService(db, (tx) => tx.query("update keel.users set monthly_budget_usd = 100 where id = $1", [a.userId]));
    const ra2 = await runUserPass(workerDeps(db, { provider: pricey(), budgetUsd: cap }), a.userId, "test");
    expect(ra2.status).toBe("ok");
    expect(await count(db, "select count(*)::int as n from keel.decisions where user_id = $1", [a.userId])).toBe(6);
    expect(await ledgerTotal(db, a.userId)).toBeLessThanOrEqual(100);
    await db.close();
  });

  it("logs tokens and cost per user, per UTC day, per model", async () => {
    const db = await freshDb();
    const u = await makeUser(db, "rae@example.com");
    await runUserPass(workerDeps(db, { provider: new StubProvider({ pricePerMTok: 2 }) }), u.userId, "test");
    const rows = await withService(db, (tx) =>
      tx.query<{ day: string; provider: string; model: string; calls: number; input_tokens: string; output_tokens: string; cost: number }>(
        "select day::text as day, provider, model, calls, input_tokens::text, output_tokens::text, cost_usd::float8 as cost from keel.usage_ledger where user_id = $1 order by model",
        [u.userId],
      ),
    );
    expect(rows.rows.map((r) => [r.day, r.provider, r.model, r.calls])).toEqual([
      ["2026-10-29", "stub", "stub-draft-1", 6],
      ["2026-10-29", "stub", "stub-triage-1", 5],
    ]);
    for (const r of rows.rows) {
      expect(Number(r.input_tokens)).toBeGreaterThan(0);
      expect(Number(r.output_tokens)).toBeGreaterThan(0);
      expect(r.cost).toBeGreaterThan(0);
    }
    await db.close();
  });

  it("prices the pinned Anthropic ids, and the pre-call estimate bounds the real cost", () => {
    const haiku = anthropicPrice("claude-haiku-5-5");
    const sonnet = anthropicPrice("claude-sonnet-5-5");
    expect(haiku.input * 1e6).toBeCloseTo(0.1);
    expect(sonnet.output * 1e6).toBeCloseTo(10);
    // An unknown served id is priced at the most expensive known rate, never at zero.
    expect(anthropicPrice("claude-unknown").output).toBe(sonnet.output);
    const req = triageRequest({ fromName: "A", fromAddr: "a@example.com", subject: "s", body: "b".repeat(2000) }, { userName: "Rae", today: "Thursday" });
    const worst = estimateMaxCostUsd(haiku, req);
    const actual = costUsd(haiku, { inputTokens: 900, outputTokens: req.maxOutputTokens, cacheReadTokens: 0, cacheWriteTokens: 0 });
    expect(worst).toBeGreaterThanOrEqual(actual);
  });

  // Cost pass: the system prefix may be billed as a cache WRITE (1.25x input). The pre-call bound
  // must still hold when the whole prefix (system + structured-output overhead) is a write.
  it("the pre-call estimate still bounds a call whose cached prefix is billed as a cache write", () => {
    for (const model of ["claude-haiku-5-5", "claude-sonnet-5-5"]) {
      const p = anthropicPrice(model);
      expect(p.cacheWrite).toBeCloseTo(p.input * 1.25);
      expect(p.cacheRead).toBeCloseTo(p.input * 0.1);
      const req = triageRequest({ fromName: "A", fromAddr: "a@example.com", subject: "s", body: "b".repeat(2000) }, { userName: "Rae", today: "Thursday" });
      const prefixTokens = Buffer.byteLength(req.system, "utf8") + 1_000;
      const userTokens = Buffer.byteLength(`${req.instructions}\n\n${req.untrusted.text}`, "utf8");
      const allWrite = costUsd(p, { inputTokens: userTokens, outputTokens: req.maxOutputTokens, cacheReadTokens: 0, cacheWriteTokens: prefixTokens });
      // The bound is exactly tight here (same terms, summed in another order), so compare with a
      // 1e-12 relative float tolerance; pricing the prefix at plain input (mutant y5) is 20% lower.
      expect(estimateMaxCostUsd(p, req), model).toBeGreaterThanOrEqual(allWrite * (1 - 1e-12));
    }
  });

  // Cost pass: each pass's model cost and tokens land on its worker_runs row, and they reconcile
  // with the per-day ledger, so the weekly receipt can read cost per user per pass.
  it("logs model cost and tokens per user per pass, reconciling with the per-day ledger", async () => {
    const db = await freshDb();
    const a = await makeUser(db, "rae@example.com");
    const b = await makeUser(db, "sam@example.com");
    const stub = new StubProvider({ pricePerMTok: 1 });
    const ra = await runUserPass(workerDeps(db, { provider: stub }), a.userId, "test");
    expect(ra.modelCalls).toBeGreaterThan(0);
    expect(ra.usage.inputTokens).toBeGreaterThan(0);
    const runs = await withService(db, (tx) =>
      tx.query<{ user_id: string; cost: number; calls: number; input_tokens: string; output_tokens: string }>(
        "select user_id, cost_usd::float8 as cost, model_calls as calls, input_tokens::text, output_tokens::text from keel.worker_runs",
      ),
    );
    // Only user A ran: B has no pass row and no cost.
    expect(runs.rows.map((r) => r.user_id)).toEqual([a.userId]);
    const run = runs.rows[0]!;
    expect(run.calls).toBe(ra.modelCalls);
    expect(run.cost).toBeCloseTo(ra.costUsd, 6);
    expect(Number(run.input_tokens)).toBe(ra.usage.inputTokens);
    expect(Number(run.output_tokens)).toBe(ra.usage.outputTokens);
    const ledger = await withService(db, (tx) =>
      tx.query<{ cost: number; input: string; output: string }>(
        "select coalesce(sum(cost_usd),0)::float8 as cost, coalesce(sum(input_tokens),0)::text as input, coalesce(sum(output_tokens),0)::text as output from keel.usage_ledger where user_id = $1",
        [a.userId],
      ),
    );
    expect(ledger.rows[0]!.cost).toBeCloseTo(run.cost, 6);
    expect(Number(ledger.rows[0]!.input)).toBe(ra.usage.inputTokens);
    expect(Number(ledger.rows[0]!.output)).toBe(ra.usage.outputTokens);

    // The receipt's read: A's week sums A's passes; B's week is empty; a window that excludes the pass is empty.
    const week = { from: new Date(T0.getTime() - 7 * 86_400_000), to: new Date(T0.getTime() + 86_400_000) };
    const sa = await withUser(db, a.userId, (tx) => passCostSummary(tx, a.userId, week.from, week.to));
    expect(sa).toMatchObject({ passes: 1, modelCalls: ra.modelCalls, inputTokens: ra.usage.inputTokens, outputTokens: ra.usage.outputTokens });
    expect(sa.costUsd).toBeCloseTo(ra.costUsd, 6);
    expect(await withUser(db, b.userId, (tx) => passCostSummary(tx, b.userId, week.from, week.to))).toMatchObject({ passes: 0, costUsd: 0 });
    // RLS: B asking for A's rows sees none.
    expect(await withUser(db, b.userId, (tx) => passCostSummary(tx, a.userId, week.from, week.to))).toMatchObject({ passes: 0, costUsd: 0 });
    const later = { from: new Date(T0.getTime() + 86_400_000), to: new Date(T0.getTime() + 2 * 86_400_000) };
    expect(await withUser(db, a.userId, (tx) => passCostSummary(tx, a.userId, later.from, later.to))).toMatchObject({ passes: 0 });
    await db.close();
  });
});
