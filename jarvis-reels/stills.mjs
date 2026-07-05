/**
 * stills.mjs — turn a card's `imagePrompt` into a baked-in background still.
 *
 * Uses Pollinations (free, no key) to generate a vertical image, then inlines
 * it as a data: URI on `card.image`. Baking it in BEFORE render means the
 * Remotion pass does zero network IO — no mid-render timeouts, fully
 * reproducible, works offline once cached.
 *
 * Fail-soft: if generation fails (offline, rate limit, bad prompt), the card
 * simply renders on the brand gradient instead. A reel never fails to render
 * because a still didn't come back.
 */
import crypto from "node:crypto";

const POLLINATIONS = "https://image.pollinations.ai/prompt/";

/** Deterministic seed from the prompt so the same spec renders the same image. */
function seedFor(prompt) {
  const h = crypto.createHash("sha256").update(prompt).digest();
  return h.readUInt32BE(0);
}

function pollinationsUrl(prompt) {
  const styled = `${prompt}, cinematic, dark, minimal, high contrast, premium, vertical 9:16`;
  const qs = new URLSearchParams({
    width: "1080",
    height: "1920",
    nologo: "true",
    model: "flux",
    seed: String(seedFor(prompt)),
  });
  return `${POLLINATIONS}${encodeURIComponent(styled)}?${qs.toString()}`;
}

async function fetchAsDataUri(url, timeoutMs = 45000) {
  const ctrl = new AbortController();
  const t = setTimeout(() => ctrl.abort(), timeoutMs);
  try {
    const res = await fetch(url, { signal: ctrl.signal });
    if (!res.ok) return null;
    const type = res.headers.get("content-type") || "image/jpeg";
    if (!type.startsWith("image/")) return null;
    const buf = Buffer.from(await res.arrayBuffer());
    if (buf.length < 1000) return null; // guard against an error placeholder
    return `data:${type};base64,${buf.toString("base64")}`;
  } catch {
    return null;
  } finally {
    clearTimeout(t);
  }
}

/** Populate `.image` on any object carrying an `.imagePrompt` (and no image). */
async function resolveOne(obj, tag, log) {
  if (!obj || obj.image || !obj.imagePrompt) return;
  log(`[stills] ${tag}: generating "${obj.imagePrompt.slice(0, 48)}…"`);
  const uri = await fetchAsDataUri(pollinationsUrl(obj.imagePrompt));
  if (uri) {
    obj.image = uri;
    log(`[stills] ${tag}: ok (${Math.round(uri.length / 1024)} KB)`);
  } else {
    log(`[stills] ${tag}: failed — falling back to gradient`);
  }
}

/**
 * Returns a deep-ish copy of the spec with `image` populated for any card /
 * stat / quote that has an `imagePrompt` and no explicit image. Never throws.
 */
export async function resolveStills(spec, log = () => {}) {
  const out = {
    ...spec,
    cards: (spec.cards ?? []).map((c) => ({ ...c })),
    stat: spec.stat ? { ...spec.stat } : spec.stat,
    quote: spec.quote ? { ...spec.quote } : spec.quote,
  };
  for (let i = 0; i < out.cards.length; i++) {
    await resolveOne(out.cards[i], `card ${i + 1}`, log);
  }
  await resolveOne(out.stat, "stat", log);
  await resolveOne(out.quote, "quote", log);
  return out;
}
