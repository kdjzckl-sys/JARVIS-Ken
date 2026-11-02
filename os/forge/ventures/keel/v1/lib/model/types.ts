import type { FencedContent } from "../sanitize/untrusted";

// The pluggable model layer: one interface, three providers (stub / anthropic / ollama).
//
// Prompt-injection structure, enforced by types:
//   * `system` is a FrozenSystemPrompt. The brand can only be minted inside prompts.ts, from
//     string constants. No function anywhere takes inbound text and returns a system prompt.
//   * `untrusted` is a FencedContent from the sanitizer: always user-role, nonce-fenced.
//   * `instructions` is app-written text built only from trusted values (enums, code-computed
//     dates and times, the user's own name). Inbound text never goes in here.
// Every provider sends `system` in its system slot and instructions + fence as ONE user message.

declare const frozenBrand: unique symbol;
export type FrozenSystemPrompt = string & { readonly [frozenBrand]: true };

export type ModelTask = "triage" | "draft";
export type ProviderName = "stub" | "anthropic" | "ollama";

export interface ModelRequest {
  readonly task: ModelTask;
  readonly schemaName: "triage" | "reply_draft" | "nudge_draft" | "calendar_note" | "profile_extract";
  readonly system: FrozenSystemPrompt;
  readonly instructions: string;
  readonly untrusted: FencedContent;
  readonly schema: Record<string, unknown>;
  readonly maxOutputTokens: number;
}

/** The single user-role message every provider sends. */
export function userContent(req: ModelRequest): string {
  return `${req.instructions}\n\n${req.untrusted.text}`;
}

export interface ModelUsage {
  inputTokens: number;
  outputTokens: number;
  cacheReadTokens: number;
  cacheWriteTokens: number;
}

export const ZERO_USAGE: ModelUsage = { inputTokens: 0, outputTokens: 0, cacheReadTokens: 0, cacheWriteTokens: 0 };

export interface RawCompletion {
  /** The model that actually served the request (priced from this). */
  model: string;
  text: string | null;
  stop: "end" | "refusal" | "truncated" | "other";
  usage: ModelUsage;
  detail?: string;
}

/** USD per token. */
export interface Price {
  input: number;
  output: number;
  cacheRead: number;
  cacheWrite: number;
}

export interface ModelProvider {
  readonly name: ProviderName;
  /**
   * The longest one complete() can take, retries included. The worker won't START a call whose
   * worst case would outlive its deadline (WorkerDeps.deadlineAt). Unset = 0 (no network).
   */
  readonly worstCaseMs?: number;
  modelFor(task: ModelTask): string;
  price(model: string): Price;
  complete(req: ModelRequest): Promise<RawCompletion>;
}

/** Retry on a later pass (rate limit, 5xx, network). The item stays unprocessed. */
export class TransientModelError extends Error {
  constructor(message: string) {
    super(message);
    this.name = "TransientModelError";
  }
}

export class ProviderConfigError extends Error {
  constructor(message: string) {
    super(message);
    this.name = "ProviderConfigError";
  }
}
