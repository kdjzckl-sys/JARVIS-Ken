import { z } from "zod";
import type { ModelProvider, ModelRequest, RawCompletion } from "./types";

// Parse and validate a provider's JSON. Strict objects: an output that adds keys a schema does not
// define (say {"execute": true}) is rejected whole, not partially trusted.

export const TriageOutput = z.strictObject({
  action: z.enum(["reply", "none"]),
  reason: z.string().max(300),
  suspicious: z.boolean(),
  /** Only when the request offered USER_AREAS: "none" or an area number. Mapped by roleFromTriage. */
  role: z.string().max(4).optional(),
});
export type TriageOutput = z.infer<typeof TriageOutput>;

export const DraftOutput = z.strictObject({
  body: z.string().min(1).max(6000),
});
export type DraftOutput = z.infer<typeof DraftOutput>;

export const ProfileOutput = z.strictObject({
  relations: z.array(z.strictObject({ address: z.string().max(320), relation: z.string().max(120) })).max(30),
  roles: z.array(z.strictObject({ label: z.string().max(80) })).max(12),
});
export type ProfileOutput = z.infer<typeof ProfileOutput>;

export type StructuredResult<T> =
  | { ok: true; value: T; completion: RawCompletion }
  | { ok: false; reason: "refusal" | "truncated" | "invalid_output" | "provider_error"; completion: RawCompletion };

function extractJson(text: string): unknown {
  const trimmed = text.trim();
  const fenced = /^```(?:json)?\s*([\s\S]*?)\s*```$/i.exec(trimmed);
  return JSON.parse(fenced ? (fenced[1] as string) : trimmed);
}

export async function runStructured<T>(
  provider: ModelProvider,
  req: ModelRequest,
  schema: z.ZodType<T>,
): Promise<StructuredResult<T>> {
  const completion = await provider.complete(req);
  if (completion.stop === "refusal") return { ok: false, reason: "refusal", completion };
  if (completion.stop === "truncated") return { ok: false, reason: "truncated", completion };
  if (!completion.text) return { ok: false, reason: "provider_error", completion };
  let parsed: unknown;
  try {
    parsed = extractJson(completion.text);
  } catch {
    return { ok: false, reason: "invalid_output", completion };
  }
  const result = schema.safeParse(parsed);
  if (!result.success) return { ok: false, reason: "invalid_output", completion };
  return { ok: true, value: result.data, completion };
}
