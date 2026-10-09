/**
 * stills.mjs — turn a card's `imagePrompt` into a baked-in background still.
 *
 * Generator: Cloudflare Workers AI, @cf/black-forest-labs/flux-1-schnell.
 * FLUX.1-schnell is Apache-2.0, so the output is commercial-safe for published
 * reels. Pollinations was the default until 2026-10-09 and was rejected on
 * licence grounds on 2026-08-22; it is deliberately NOT kept as a fallback,
 * because a fallback that only fires on failure is exactly the path nobody
 * audits. No Cloudflare still means the brand gradient, never another source.
 *
 * Cloudflare's binding accepts `prompt` ONLY (verified live 2026-08-23 in
 * areas/learning/altego-ui/generate-portraits-cf.py): `seed`, `width` and
 * `height` all 400. Output is a 1024x1024 square, which the Remotion layer
 * centre-crops to 9:16 via objectFit:cover, so the prompt asks for a centred
 * subject. With no seed there is no reproducibility from the API, so every
 * still is cached on disk by prompt hash: a re-render of the same spec reuses
 * the same image and spends nothing (JARVIS-Reels-Rerender re-renders specs).
 *
 * Credentials, first hit wins, NEVER logged or echoed:
 *   account id: CF_ACCOUNT_ID, CLOUDFLARE_ACCOUNT_ID, or ~/.cf_account
 *   api token : CF_API_TOKEN,  CLOUDFLARE_API_TOKEN,  or ~/.cf_token
 * Cache: %LOCALAPPDATA%\jarvis\reels-stills\<sha>.<ext> (outside the repo, so
 * the auto-commit hook never commits image churn; survives a repo restore).
 *
 * Baking it in BEFORE render means the Remotion pass does zero network IO — no
 * mid-render timeouts. Fail-soft: no creds, offline, quota, a refused prompt:
 * the card renders on the brand gradient. A reel never fails to render because
 * a still didn't come back.
 */
import crypto from "node:crypto";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";

const MODEL = "@cf/black-forest-labs/flux-1-schnell";
const PROMPT_MAX = 2048; // Workers AI limit for this model

function readFirst(envNames, file) {
  for (const n of envNames) {
    const v = (process.env[n] || "").trim();
    if (v) return v;
  }
  try {
    const v = fs.readFileSync(path.join(os.homedir(), file), "utf8").trim();
    if (v) return v;
  } catch {
    /* absent is fine: caller falls back to the gradient */
  }
  return "";
}

function creds() {
  const acct = readFirst(["CF_ACCOUNT_ID", "CLOUDFLARE_ACCOUNT_ID"], ".cf_account");
  const token = readFirst(["CF_API_TOKEN", "CLOUDFLARE_API_TOKEN"], ".cf_token");
  return acct && token ? { acct, token } : null;
}

function cacheDir() {
  const base = process.env.LOCALAPPDATA || path.join(os.homedir(), "AppData", "Local");
  return path.join(base, "jarvis", "reels-stills");
}

function styled(prompt) {
  const s = `${prompt}, cinematic, dark, minimal, high contrast, premium, single centred subject with empty space around it, no text, no lettering, no watermark`;
  return s.length > PROMPT_MAX ? s.slice(0, PROMPT_MAX) : s;
}

function sniffType(buf) {
  if (buf.length > 3 && buf[0] === 0xff && buf[1] === 0xd8) return { type: "image/jpeg", ext: "jpg" };
  if (buf.length > 8 && buf[0] === 0x89 && buf[1] === 0x50 && buf[2] === 0x4e && buf[3] === 0x47) return { type: "image/png", ext: "png" };
  if (buf.length > 12 && buf.toString("ascii", 0, 4) === "RIFF" && buf.toString("ascii", 8, 12) === "WEBP") return { type: "image/webp", ext: "webp" };
  return null;
}

function cached(key) {
  for (const ext of ["jpg", "png", "webp"]) {
    const f = path.join(cacheDir(), `${key}.${ext}`);
    try {
      const buf = fs.readFileSync(f);
      const t = sniffType(buf);
      if (t && buf.length >= 1000) return `data:${t.type};base64,${buf.toString("base64")}`;
    } catch {
      /* miss */
    }
  }
  return null;
}

async function callCloudflare(c, prompt, timeoutMs) {
  const ctrl = new AbortController();
  const t = setTimeout(() => ctrl.abort(), timeoutMs);
  try {
    const res = await fetch(`https://api.cloudflare.com/client/v4/accounts/${c.acct}/ai/run/${MODEL}`, {
      method: "POST",
      headers: { Authorization: `Bearer ${c.token}`, "Content-Type": "application/json" },
      body: JSON.stringify({ prompt }), // prompt ONLY: seed/width/height are rejected
      signal: ctrl.signal,
    });
    let body = null;
    try {
      body = await res.json();
    } catch {
      /* non-JSON error body */
    }
    if (!res.ok || !body || body.success === false || !body.result?.image) {
      // Status + Cloudflare's own error text only. Never the URL (it carries the
      // account id) and never a header.
      const msg = body?.errors?.map((e) => e?.message).filter(Boolean).join("; ") || "";
      return { ok: false, status: res.status, msg: msg.slice(0, 160) };
    }
    return { ok: true, buf: Buffer.from(body.result.image, "base64") };
  } catch (e) {
    return { ok: false, status: 0, msg: e?.name === "AbortError" ? "timeout" : "network error" };
  } finally {
    clearTimeout(t);
  }
}

/** One still, as a data: URI, or null (caller renders the gradient). */
async function generate(rawPrompt, log, tag) {
  const prompt = styled(rawPrompt);
  const key = crypto.createHash("sha256").update(`${MODEL}\n${prompt}`).digest("hex").slice(0, 32);
  const hit = cached(key);
  if (hit) {
    log(`[stills] ${tag}: cache hit`);
    return hit;
  }
  const c = creds();
  if (!c) {
    log(`[stills] ${tag}: no Cloudflare credentials (CF_ACCOUNT_ID/CF_API_TOKEN or ~/.cf_account,~/.cf_token)`);
    return null;
  }
  // One retry: the prompt filter has false-positived on a benign prompt and then
  // passed the identical text (generate-portraits-cf.py header), and a 429/5xx is
  // worth one more try. Anything else is final.
  let r = await callCloudflare(c, prompt, 60000);
  if (!r.ok && (r.status === 429 || r.status >= 500 || r.status === 0 || /nsfw/i.test(r.msg))) {
    r = await callCloudflare(c, prompt, 60000);
  }
  if (!r.ok) {
    log(`[stills] ${tag}: cloudflare ${r.status || "-"} ${r.msg}`.trimEnd());
    return null;
  }
  const t = sniffType(r.buf);
  if (!t || r.buf.length < 1000) {
    log(`[stills] ${tag}: cloudflare returned a non-image body`);
    return null;
  }
  try {
    fs.mkdirSync(cacheDir(), { recursive: true });
    fs.writeFileSync(path.join(cacheDir(), `${key}.${t.ext}`), r.buf);
  } catch {
    /* an unwritable cache costs a re-generation next time, nothing more */
  }
  return `data:${t.type};base64,${r.buf.toString("base64")}`;
}

/**
 * Public single-still entry (used by still-cli.mjs, the path agents call from Bash
 * so they never touch credentials). Returns a data: URI or null. Never throws.
 */
export async function generateStill(prompt, log = () => {}) {
  if (!prompt || !String(prompt).trim()) return null;
  return generate(String(prompt), log, "still");
}

/** Populate `.image` on any object carrying an `.imagePrompt` (and no image). */
async function resolveOne(obj, tag, log) {
  if (!obj || obj.image || !obj.imagePrompt) return;
  log(`[stills] ${tag}: generating "${obj.imagePrompt.slice(0, 48)}…"`);
  const uri = await generate(obj.imagePrompt, log, tag);
  if (uri) {
    obj.image = uri;
    log(`[stills] ${tag}: ok (${Math.round(uri.length / 1024)} KB, FLUX.1-schnell)`);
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
