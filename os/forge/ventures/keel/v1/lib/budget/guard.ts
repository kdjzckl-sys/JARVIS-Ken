import type { Queryable } from "../db/client";
import type { ModelUsage, ProviderName } from "../model/types";
import { utcDay, utcMonthStart } from "../time";

// Per-user monthly model budget. Default $25/mo (KEEL_MONTHLY_BUDGET_USD, or a per-user
// users.monthly_budget_usd override). The guard checks the WORST-CASE cost of a call before making
// it, so an allowed call cannot push month-to-date spend past the cap. At the cap the worker
// pauses that user for the rest of the UTC month. The project kill line is $150/user/mo.

export class BudgetGuard {
  constructor(
    readonly capUsd: number,
    private spentUsd: number,
  ) {}

  get spent(): number {
    return this.spentUsd;
  }

  exhausted(): boolean {
    return this.spentUsd >= this.capUsd;
  }

  allows(estimateUsd: number): boolean {
    return this.spentUsd + estimateUsd <= this.capUsd;
  }

  record(costUsd: number): void {
    this.spentUsd += costUsd;
  }
}

/** Month-to-date spend for the user, from the ledger (UTC month). Runs under withUser. */
export async function monthToDateSpendUsd(tx: Queryable, userId: string, now: Date): Promise<number> {
  const r = await tx.query<{ spent: number | null }>(
    "select coalesce(sum(cost_usd), 0)::float8 as spent from keel.usage_ledger where user_id = $1 and day >= $2::date",
    [userId, utcMonthStart(now)],
  );
  return Number(r.rows[0]?.spent ?? 0);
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
