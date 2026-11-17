/**
 * One NVIDIA chat call with a model fallback chain, shared by every cockpit route that talks to NVIDIA
 * (lambo/script, markets/ask, interview/prep, trainer/rep).
 *
 * Why (2026-11-17): every route was pinned in .env.local to nvidia/nemotron-3-ultra-550b-a55b, which
 * returned 503 "Service temporarily overloaded" while the key itself was fine (GET /v1/models = 200).
 * The code defaults behind those pins (google/diffusiongemma-26b-a4b-it) had already gone 410 at end
 * of life. Kenneth saw "NVIDIA API returned 503." on the call-script panel. A model pin is perishable,
 * so the pinned model is tried first, then each fallback.
 *
 * Falls through ONLY on a status that says THIS model can't serve right now: 404 (not entitled on this
 * account), 410 (retired), 429 (rate limit), 5xx (overloaded), or no response headers in time.
 * 400/401/403 stop at once: that is the request or the key, and another model won't fix it.
 *
 * The key is server-only: passed in by the route, sent in the Authorization header, never logged or returned.
 */
export const NVIDIA_URL = "https://integrate.api.nvidia.com/v1/chat/completions";

// Probed 2026-11-17 on this account with a full call-script prompt at a 1,400-token cap:
//   nemotron-3.5-super-vl-120b-a12b   complete in 2.4 s (thinking off), 8.9 s (thinking on)
//   nemotron-3.5-lightning-30b-a3b    complete in 2.4 s (thinking off); thinking ON spent the whole cap
//                                     reasoning and returned an empty answer
// Rejected: minimaxai/minimax-m3.1-flash (503 from its own safety screen, 84 s otherwise),
// mistralai/mistral-large-4-1t-a52b (timed out at 90 s), openai/gpt-oss-20b and z-ai/glm-5.3-flash (45 s timeouts).
// Override with NVIDIA_FALLBACK_MODELS (comma list).
const DEFAULT_FALLBACKS = ["nvidia/nemotron-3.5-super-vl-120b-a12b", "nvidia/nemotron-3.5-lightning-30b-a3b"];

/** No response headers within this window = try the next model. Streaming responses send headers at once. */
const HEADERS_TIMEOUT_MS = 25_000;

export function isRetryableStatus(status: number): boolean {
  return status === 404 || status === 410 || status === 429 || status >= 500;
}

/** The pinned model, then the fallbacks, de-duplicated (a pin that IS a fallback isn't tried twice). */
export function modelChain(primary: string, fallbacksEnv = process.env.NVIDIA_FALLBACK_MODELS): string[] {
  const env = (fallbacksEnv || "").split(",").map((s) => s.trim()).filter(Boolean);
  return [...new Set([primary, ...(env.length ? env : DEFAULT_FALLBACKS)].filter(Boolean))];
}

export type NvidiaChatResult = {
  /** The first OK response with a body, else the last failed one, else null (nothing answered at all). */
  upstream: Response | null;
  /** The model that answered (or was tried last). */
  model: string;
  /** "model:status" per attempt, for the error message. Model ids and status codes only. */
  tried: string[];
};

/**
 * POST `body` (an OpenAI-style chat request WITHOUT `model`) to NVIDIA, walking the model chain.
 * Fallback attempts always run with thinking off: the thinking variants of the fallbacks can spend the
 * whole token cap on reasoning_content and stream nothing (measured on lightning). The pinned model
 * keeps whatever the route asked for.
 */
export async function nvidiaChat(
  apiKey: string,
  primary: string,
  body: Record<string, unknown>,
  fetchImpl: typeof fetch = fetch,
): Promise<NvidiaChatResult> {
  const chain = modelChain(primary);
  const tried: string[] = [];
  let last: Response | null = null;
  let model = chain[0];
  for (let i = 0; i < chain.length; i++) {
    model = chain[i];
    const payload =
      i === 0 ? { ...body, model } : { ...body, model, chat_template_kwargs: { enable_thinking: false } };
    const ctl = new AbortController();
    const timer = setTimeout(() => ctl.abort(), HEADERS_TIMEOUT_MS);
    let res: Response;
    try {
      res = await fetchImpl(NVIDIA_URL, {
        method: "POST",
        headers: { "content-type": "application/json", authorization: `Bearer ${apiKey}` },
        body: JSON.stringify(payload),
        cache: "no-store",
        signal: ctl.signal,
      });
    } catch {
      clearTimeout(timer);
      tried.push(`${model}:unreachable`);
      continue;
    }
    // Headers are in: from here the stream runs as long as the model writes.
    clearTimeout(timer);
    tried.push(`${model}:${res.status}`);
    if (res.ok && res.body) return { upstream: res, model, tried };
    last = res;
    try {
      await res.body?.cancel();
    } catch {
      /* already closed */
    }
    if (!isRetryableStatus(res.status)) break;
  }
  return { upstream: last, model, tried };
}

/** The user-facing error when nothing answered. Never includes the upstream body (it can echo request detail). */
export function nvidiaFailure(r: NvidiaChatResult, label = "NVIDIA API"): string {
  if (!r.upstream) return `Could not reach the ${label} (tried ${r.tried.join(", ")}). Try again in a moment.`;
  return `${label} returned ${r.upstream.status} (tried ${r.tried.join(", ")}).`;
}
