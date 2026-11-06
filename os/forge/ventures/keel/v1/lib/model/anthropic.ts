import Anthropic from "@anthropic-ai/sdk";
import { ANTHROPIC_DRAFT_MODEL, ANTHROPIC_TRIAGE_MODEL, anthropicPrice } from "./pricing";
import {
  type ModelProvider,
  type ModelRequest,
  type ModelTask,
  type Price,
  type RawCompletion,
  ProviderConfigError,
  TransientModelError,
  ZERO_USAGE,
  userContent,
} from "./types";

// Claude through the Anthropic API: the only hosted model Keel may use (Class A: mail and
// calendar are personal data). Triage on Haiku, drafting on Sonnet, both pinned full ids.
//
// Request shape: frozen system prompt in `system` (one text block, cache breakpoint on it); one user message (instructions + fence);
// structured JSON output via output_config.format; effort low for triage, medium for drafting.
// No temperature (a non-default value is a 400 on these models), no thinking override (adaptive
// is the default), no assistant prefill.
//
// Server-side refusal `fallbacks` are deliberately NOT enabled: a fallback re-runs the request
// on a different model, which this repo's routing law treats as a silent re-route. A refusal is
// recorded and the item gets no draft.

export interface AnthropicOptions {
  apiKey: string;
  /** Injected in tests to capture the exact wire request; never set in production. */
  fetch?: typeof fetch;
  maxRetries?: number;
}

// Sized to the cron function's maxDuration (60 s, app/api/cron/worker/route.ts): one call,
// worst case, is ANTHROPIC_TIMEOUT_MS. No SDK retries: a retry honours the server's retry-after
// (which can run to a minute) and would blow the bound. A rate limit, 5xx or timeout is a
// TransientModelError instead, and the worker retries that item on its next pass (ultron P3-4).
export const ANTHROPIC_TIMEOUT_MS = 25_000;
export const ANTHROPIC_MAX_RETRIES = 0;

export class AnthropicProvider implements ModelProvider {
  readonly name = "anthropic" as const;
  readonly worstCaseMs: number;
  private readonly client: Anthropic;

  constructor(opts: AnthropicOptions) {
    if (!opts.apiKey) throw new ProviderConfigError("ANTHROPIC_API_KEY is not set");
    const maxRetries = opts.maxRetries ?? ANTHROPIC_MAX_RETRIES;
    this.worstCaseMs = ANTHROPIC_TIMEOUT_MS * (maxRetries + 1);
    this.client = new Anthropic({
      apiKey: opts.apiKey,
      maxRetries,
      timeout: ANTHROPIC_TIMEOUT_MS,
      ...(opts.fetch ? { fetch: opts.fetch } : {}),
    });
  }

  modelFor(task: ModelTask): string {
    return task === "triage" ? ANTHROPIC_TRIAGE_MODEL : ANTHROPIC_DRAFT_MODEL;
  }

  price(model: string): Price {
    return anthropicPrice(model);
  }

  async complete(req: ModelRequest): Promise<RawCompletion> {
    const model = this.modelFor(req.task);
    try {
      const msg = await this.client.messages.create({
        model,
        max_tokens: req.maxOutputTokens,
        // One cache breakpoint, on the frozen system prompt: the stable prefix shared by every call
        // of a task in a pass. The user message (instructions + fence) varies per item and sits
        // after it, uncached. Never top-level auto-caching: that would mark the per-item message and
        // pay a 1.25x write on every call with no read. Below the model's minimum cacheable prefix
        // the marker silently caches nothing and costs nothing (usage shows both counts).
        system: [{ type: "text", text: req.system, cache_control: { type: "ephemeral" } }],
        messages: [{ role: "user", content: userContent(req) }],
        output_config: {
          effort: req.task === "triage" ? "low" : "medium",
          format: { type: "json_schema", schema: req.schema },
        },
      });
      const text = msg.content
        .filter((b): b is Anthropic.TextBlock => b.type === "text")
        .map((b) => b.text)
        .join("");
      const stop =
        msg.stop_reason === "end_turn"
          ? "end"
          : msg.stop_reason === "refusal"
            ? "refusal"
            : msg.stop_reason === "max_tokens"
              ? "truncated"
              : "other";
      return {
        model: msg.model,
        text: text || null,
        stop,
        detail: stop === "other" ? `stop_reason_${msg.stop_reason}` : undefined,
        usage: {
          inputTokens: msg.usage.input_tokens,
          outputTokens: msg.usage.output_tokens,
          cacheReadTokens: msg.usage.cache_read_input_tokens ?? 0,
          cacheWriteTokens: msg.usage.cache_creation_input_tokens ?? 0,
        },
      };
    } catch (err) {
      if (
        err instanceof Anthropic.RateLimitError ||
        err instanceof Anthropic.InternalServerError ||
        err instanceof Anthropic.APIConnectionError
      ) {
        throw new TransientModelError(`anthropic: ${err.name}`);
      }
      if (err instanceof Anthropic.APIError) {
        return { model, text: null, stop: "other", usage: ZERO_USAGE, detail: `api_error_${err.status ?? "unknown"}` };
      }
      throw err;
    }
  }
}
