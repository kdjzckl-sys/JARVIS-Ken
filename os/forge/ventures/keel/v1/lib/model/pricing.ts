import type { ModelRequest, ModelUsage, Price } from "./types";
import { userContent } from "./types";

// Pinned full model ids (never aliases), from the claude-api skill's model table, cached
// 2026-10-06 and re-checked 2026-11-06 (both are the current generation; routing law in
// docs/token-optimization.md: classify on Haiku, production drafting on Sonnet). An alias that
// shifts under a Class A workload would be a silent re-route.
export const ANTHROPIC_TRIAGE_MODEL = "claude-haiku-5-5";
export const ANTHROPIC_DRAFT_MODEL = "claude-sonnet-5-5";

const PER_MTOK: Record<string, Price> = {
  // Haiku 5.5: $0.10 in / $0.50 out for prompts up to 100K tokens. Keel prompts are bounded far
  // below that by the sanitizer's field limits. Cache rates use the standard 0.1x / 1.25x.
  [ANTHROPIC_TRIAGE_MODEL]: { input: 0.1, output: 0.5, cacheRead: 0.01, cacheWrite: 0.125 },
  // Sonnet 5.5: $2 in / $10 out, cache reads $0.20.
  [ANTHROPIC_DRAFT_MODEL]: { input: 2.0, output: 10.0, cacheRead: 0.2, cacheWrite: 2.5 },
};

const MOST_EXPENSIVE: Price = PER_MTOK[ANTHROPIC_DRAFT_MODEL] as Price;

/** USD per token for a served model. An unknown id is priced at the most expensive known rate. */
export function anthropicPrice(model: string): Price {
  const p = PER_MTOK[model] ?? MOST_EXPENSIVE;
  return { input: p.input / 1e6, output: p.output / 1e6, cacheRead: p.cacheRead / 1e6, cacheWrite: p.cacheWrite / 1e6 };
}

export function costUsd(price: Price, usage: ModelUsage): number {
  return (
    usage.inputTokens * price.input +
    usage.outputTokens * price.output +
    usage.cacheReadTokens * price.cacheRead +
    usage.cacheWriteTokens * price.cacheWrite
  );
}

// Structured outputs inject the schema and a short preamble; allow for it in the estimate.
const STRUCTURED_OUTPUT_OVERHEAD_TOKENS = 1_000;

/**
 * Worst-case cost of one call, used BEFORE the call by the budget guard. Input tokens are bounded
 * above by UTF-8 bytes; output by max_tokens (adaptive thinking counts toward it). So a call the
 * guard allows cannot push month-to-date spend past the cap, given a correct price table.
 */
export function estimateMaxCostUsd(price: Price, req: ModelRequest): number {
  // The cache breakpoint sits on the system prompt (lib/model/anthropic.ts), so the prefix up to it
  // (system text plus the injected schema) may be billed as a cache WRITE, which costs more than
  // plain input (1.25x). Price that part at the dearer rate so the bound still holds; the per-item
  // user message comes after the breakpoint and is never written to the cache.
  const prefixUpper = Buffer.byteLength(req.system, "utf8") + STRUCTURED_OUTPUT_OVERHEAD_TOKENS;
  const userUpper = Buffer.byteLength(userContent(req), "utf8");
  return prefixUpper * Math.max(price.input, price.cacheWrite) + userUpper * price.input + req.maxOutputTokens * price.output;
}
