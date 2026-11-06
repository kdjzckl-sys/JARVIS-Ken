import { type Db, type Queryable, withService } from "../db/client";
import type { ModelUsage, ProviderName } from "../model/types";
import { utcDay, utcMonthStart } from "../time";

// Two monthly model budgets, both checked before every call:
//   * per user: default $5/mo (KEEL_USER_MONTHLY_BUDGET_USD, or users.monthly_budget_usd), so
//     musk's <= $10/user/mo falsifier is held by the code, not just measured;
//   * global, all users together: default $25/mo (KEEL_MONTHLY_BUDGET_USD).
// The guard checks the WORST-CASE cost of a call before making it, so an allowed call cannot push
// month-to-date spend past either cap. At a cap the worker pauses (that user, or everyone) for the
// rest of the UTC month. The project kill line is $150/user/mo.

export class BudgetGuard {
  private globalSpentUsd: number;

  constructor(
    readonly capUsd: number,
    private spentUsd: number,
    private readonly global?: { capUsd: number; spentUsd: number },
  ) {
    this.globalSpentUsd = global?.spentUsd ?? 0;
  }

  get spent(): number {
    return this.spentUsd;
  }

  exhausted(): boolean {
    if (this.global && this.globalSpentUsd >= this.global.capUsd) return true;
    return this.spentUsd >= this.capUsd;
  }

  private globalAllows(estimateUsd: number): boolean {
    return !this.global || this.globalSpentUsd + estimateUsd <= this.global.capUsd;
  }

  allows(estimateUsd: number): boolean {
    if (!this.globalAllows(estimateUsd)) return false;
    return this.spentUsd + estimateUsd <= this.capUsd;
  }

  record(costUsd: number): void {
    this.spentUsd += costUsd;
    this.globalSpentUsd += costUsd;
  }
}

/** Month-to-date spend across every user (UTC month). Service read: no single user's RLS covers it. */
export async function globalMonthToDateSpendUsd(db: Db, now: Date): Promise<number> {
  const r = await withService(db, (tx) =>
    tx.query<{ spent: number | null }>("select coalesce(sum(cost_usd), 0)::float8 as spent from keel.usage_ledger where day >= $1::date", [
      utcMonthStart(now),
    ]),
  );
  return Number(r.rows[0]?.spent ?? 0);
}

/** Month-to-date spend for the user, from the ledger (UTC month). Runs under withUser. */
export async function monthToDateSpendUsd(tx: Queryable, userId: string, now: Date): Promise<number> {
  const r = await tx.query<{ spent: number | null }>(
    "select coalesce(sum(cost_usd), 0)::float8 as spent from keel.usage_ledger where user_id = $1 and day >= $2::date",
    [userId, utcMonthStart(now)],
  );
  return Number(r.rows[0]?.spent ?? 0);
}

export interface PassCostSummary {
  passes: number;
  modelCalls: number;
  costUsd: number;
  inputTokens: number;
  outputTokens: number;
  cacheReadTokens: number;
  cacheWriteTokens: number;
}

/**
 * The user's model cost over [from, to), summed from the per-pass worker_runs rows: what the weekly
 * receipt reports (ANGLE 11-06 item 3, musk's <= $10/user/mo falsifier). Finished passes only, so a
 * pass still running is not half-counted. Runs under withUser.
 */
export async function passCostSummary(tx: Queryable, userId: string, from: Date, to: Date): Promise<PassCostSummary> {
  const r = await tx.query<Record<keyof PassCostSummary, number | string | null>>(
    `select count(*)::int as passes,
            coalesce(sum(model_calls), 0)::int as "modelCalls",
            coalesce(sum(cost_usd), 0)::float8 as "costUsd",
            coalesce(sum(input_tokens), 0)::float8 as "inputTokens",
            coalesce(sum(output_tokens), 0)::float8 as "outputTokens",
            coalesce(sum(cache_read_tokens), 0)::float8 as "cacheReadTokens",
            coalesce(sum(cache_write_tokens), 0)::float8 as "cacheWriteTokens"
       from keel.worker_runs
      where user_id = $1 and status <> 'running' and started_at >= $2::timestamptz and started_at < $3::timestamptz`,
    [userId, from.toISOString(), to.toISOString()],
  );
  const row = r.rows[0];
  const n = (k: keyof PassCostSummary) => Number(row?.[k] ?? 0);
  return {
    passes: n("passes"),
    modelCalls: n("modelCalls"),
    costUsd: n("costUsd"),
    inputTokens: n("inputTokens"),
    outputTokens: n("outputTokens"),
    cacheReadTokens: n("cacheReadTokens"),
    cacheWriteTokens: n("cacheWriteTokens"),
  };
}

export interface UsageEntry {
  userId: string;
  now: Date;
  provider: ProviderName;
  model: string;
  usage: ModelUsage;
  costUsd: number;
}

/** Add one call to the per-user, per-day, per-model ledger row. Runs under withUser. */
export async function recordUsage(tx: Queryable, e: UsageEntry): Promise<void> {
  await tx.query(
    `insert into keel.usage_ledger
       (user_id, day, provider, model, calls, input_tokens, output_tokens, cache_read_tokens, cache_write_tokens, cost_usd)
     values ($1, $2::date, $3, $4, 1, $5, $6, $7, $8, $9)
     on conflict (user_id, day, provider, model) do update set
       calls              = keel.usage_ledger.calls + 1,
       input_tokens       = keel.usage_ledger.input_tokens + excluded.input_tokens,
       output_tokens      = keel.usage_ledger.output_tokens + excluded.output_tokens,
       cache_read_tokens  = keel.usage_ledger.cache_read_tokens + excluded.cache_read_tokens,
       cache_write_tokens = keel.usage_ledger.cache_write_tokens + excluded.cache_write_tokens,
       cost_usd           = keel.usage_ledger.cost_usd + excluded.cost_usd`,
    [
      e.userId,
      utcDay(e.now),
      e.provider,
      e.model.slice(0, 120),
      e.usage.inputTokens,
      e.usage.outputTokens,
      e.usage.cacheReadTokens,
      e.usage.cacheWriteTokens,
      e.costUsd.toFixed(6),
    ],
  );
}
