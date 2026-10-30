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

// The challenger: a LOCAL open model through Ollama's OpenAI-compatible endpoint, kept in the
// interface to be benched later. Class A rule: mail and calendar may reach a local model, never a
// hosted open-model API and never the revolver. So the base URL must be loopback, redirects are
// refused (a local proxy cannot bounce the request off-box), and there is no override.
// Ollama is not installed on this box; nothing here installs it.

const LOOPBACK_HOSTS = new Set(["127.0.0.1", "localhost", "[::1]", "::1"]);

export interface OllamaOptions {
  baseUrl: string;
  model: string;
  fetch?: typeof fetch;
}

export function assertLoopback(baseUrl: string): URL {
  let url: URL;
  try {
    url = new URL(baseUrl);
  } catch {
    throw new ProviderConfigError(`KEEL_OLLAMA_BASE_URL is not a URL: ${baseUrl}`);
  }
  if (url.protocol !== "http:" && url.protocol !== "https:") {
    throw new ProviderConfigError("KEEL_OLLAMA_BASE_URL must be http(s)");
  }
  if (!LOOPBACK_HOSTS.has(url.hostname) || url.username || url.password) {
    throw new ProviderConfigError(
      "Ollama must run on this machine (127.0.0.1 / localhost / ::1). Class A mail never goes to a hosted open-model endpoint.",
    );
  }
  return url;
}

/** One local generation, worst case. Local and free, so this only matters under a deadline. */
const OLLAMA_TIMEOUT_MS = 120_000;

export class OllamaProvider implements ModelProvider {
  readonly name = "ollama" as const;
  readonly worstCaseMs = OLLAMA_TIMEOUT_MS;
  private readonly endpoint: string;
  private readonly model: string;
  private readonly fetchImpl: typeof fetch;

  constructor(opts: OllamaOptions) {
    const base = assertLoopback(opts.baseUrl);
    if (!opts.model || !/^[\w.:/-]{1,120}$/.test(opts.model)) {
      throw new ProviderConfigError("KEEL_OLLAMA_MODEL must name the pulled model, e.g. qwen2.5:7b-instruct-q4_K_M");
    }
    this.endpoint = new URL("/v1/chat/completions", base).toString();
    this.model = opts.model;
    this.fetchImpl = opts.fetch ?? fetch;
  }

  modelFor(_task: ModelTask): string {
    return this.model;
  }

  price(): Price {
    return { input: 0, output: 0, cacheRead: 0, cacheWrite: 0 };
  }

  async complete(req: ModelRequest): Promise<RawCompletion> {
    let res: Response;
    try {
      res = await this.fetchImpl(this.endpoint, {
        method: "POST",
        redirect: "error",
        headers: { "content-type": "application/json" },
        signal: AbortSignal.timeout(OLLAMA_TIMEOUT_MS),
        body: JSON.stringify({
          model: this.model,
          stream: false,
          max_tokens: req.maxOutputTokens,
          messages: [
            { role: "system", content: req.system },
            { role: "user", content: userContent(req) },
          ],
          response_format: {
            type: "json_schema",
            json_schema: { name: req.schemaName, schema: req.schema, strict: true },
          },
        }),
      });
    } catch (err) {
      throw new TransientModelError(`ollama unreachable: ${(err as Error).message}`);
    }
    if (res.status === 429 || res.status >= 500) throw new TransientModelError(`ollama: HTTP ${res.status}`);
    if (!res.ok) return { model: this.model, text: null, stop: "other", usage: ZERO_USAGE, detail: `http_${res.status}` };
    const j = (await res.json()) as {
      model?: string;
      choices?: Array<{ message?: { content?: string }; finish_reason?: string }>;
      usage?: { prompt_tokens?: number; completion_tokens?: number };
    };
    const choice = j.choices?.[0];
    return {
      model: this.model,
      text: choice?.message?.content ?? null,
      stop: choice?.finish_reason === "length" ? "truncated" : choice?.finish_reason === "stop" ? "end" : "other",
      usage: {
        inputTokens: j.usage?.prompt_tokens ?? 0,
        outputTokens: j.usage?.completion_tokens ?? 0,
        cacheReadTokens: 0,
        cacheWriteTokens: 0,
      },
    };
  }
}
