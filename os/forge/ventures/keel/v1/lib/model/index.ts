import { AnthropicProvider } from "./anthropic";
import { OllamaProvider } from "./ollama";
import { StubProvider } from "./stub";
import { type ModelProvider, ProviderConfigError } from "./types";

export { StubProvider } from "./stub";
export { AnthropicProvider } from "./anthropic";
export { OllamaProvider, assertLoopback } from "./ollama";
export * from "./types";

/**
 * KEEL_MODEL_PROVIDER = stub | anthropic | ollama. Unset means stub everywhere except production,
 * where it must be chosen explicitly (a production worker silently drafting with the stub would
 * look like it works). There is no open-model or revolver route: the only hosted provider is
 * Anthropic, and Ollama is loopback-only.
 */
export function providerFromEnv(env: NodeJS.ProcessEnv = process.env): ModelProvider {
  const choice = env.KEEL_MODEL_PROVIDER || (env.NODE_ENV === "production" ? "" : "stub");
  switch (choice) {
    case "stub":
      return new StubProvider({ pricePerMTok: env.KEEL_STUB_PRICE_PER_MTOK ? Number(env.KEEL_STUB_PRICE_PER_MTOK) : 0 });
    case "anthropic":
      return new AnthropicProvider({ apiKey: env.ANTHROPIC_API_KEY ?? "" });
    case "ollama":
      return new OllamaProvider({
        baseUrl: env.KEEL_OLLAMA_BASE_URL ?? "http://127.0.0.1:11434",
        model: env.KEEL_OLLAMA_MODEL ?? "",
      });
    default:
      throw new ProviderConfigError("Set KEEL_MODEL_PROVIDER to stub, anthropic or ollama.");
  }
}
