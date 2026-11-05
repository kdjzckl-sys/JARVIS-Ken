// Hero-clip vendor adapters. ONE interface, so a vendor swap is one line in make.mjs / VIDEO_VENDORS:
//
//   adapter = {
//     id, model,                      // pinned model id (goes into render.generators and spend.log)
//     audio: "driven" | "native",     // driven = lip-syncs to OUR TTS audio; native = vendor voices the line itself
//     configured(): { ok, reason },   // cheap, no network
//     estimateUsd(durS): number,      // used by --dry-run and the spend precheck
//     generate({ reelId, n, prompt, dialog, imagePath, audioPath, durS, outPath }) -> { path, usd, units, request_id }
//   }
//
// Free fallback = no adapter: the beat is downgraded to still_motion (Ken-Burns on the still) by make.mjs.
// Vendor order: VIDEO_VENDORS env (comma list of ids) else DEFAULT_ORDER.
//
// STATUS 2026-11-04: neither paid adapter has produced a clip yet. Omni returned a free-tier "limit: 0"
// 429 (Gemini billing not enabled on the key); fal has no key on the box. Request/response shapes below
// are from vendor docs knowledge and are UNVERIFIED until the first paid call succeeds.
import fs from "node:fs";
import path from "node:path";
import { env, geminiKey, fetchJson, readJson, writeJsonAtomic, PIPELINE, etNow } from "../lib/common.mjs";

// vendor-state.json: written by acceptance.mjs / make.mjs when a vendor is proven unusable (no billing, etc.).
// A "blocked" record is honoured for STATE_TTL_H hours so a plan never retries a known-dead vendor per beat.
// Re-run `node pipeline/acceptance.mjs` (or set VIDEO_FORCE=1) after fixing billing.
const STATE_FILE = path.join(PIPELINE, "vendor-state.json");
const STATE_TTL_H = 6;
export function vendorState() { try { return readJson(STATE_FILE); } catch { return {}; } }
export function markVendor(id, blocked, reason) {
  const st = vendorState();
  st[id] = { blocked, reason: reason || null, at: etNow(), at_ms: Date.now() };
  writeJsonAtomic(STATE_FILE, st);
}
function blockedByState(id) {
  if (process.env.VIDEO_FORCE) return null;
  const r = vendorState()[id];
  return r?.blocked && Date.now() - r.at_ms < STATE_TTL_H * 3600e3 ? r.reason || "blocked" : null;
}

const b64 = (f) => fs.readFileSync(f).toString("base64");
const mimeOf = (f) => (/\.jpe?g$/i.test(f) ? "image/jpeg" : "image/png");

/** Gemini Omni: text + reference image in, video (with native audio) out via generateContent. */
export const omni = {
  id: "gemini-omni-1.1-flash",
  model: "gemini-omni-1.1-flash",
  audio: "native",
  usdPerSec: 0.15, // ESTIMATE (STRATEGY: $0.90-1.80/reel for ~2x6 s). Replace with the measured value after the first paid clip.
  configured() {
    if (!geminiKey()) return { ok: false, reason: "no Gemini key" };
    const b = blockedByState(this.id);
    return b ? { ok: false, reason: b } : { ok: true };
  },
  estimateUsd(durS) { return +(durS * this.usdPerSec).toFixed(3); },
  async generate({ reelId, n, prompt, dialog, imagePath, durS, outPath }) {
    const k = geminiKey();
    const text = `${prompt}\nDuration about ${Math.round(durS)} seconds. The character speaks this line to camera with natural lip sync: "${dialog}". Keep the character's face and outfit identical to the reference image. No captions, no on-screen text, no watermark.`;
    const parts = [{ text }];
    if (imagePath) parts.push({ inlineData: { mimeType: mimeOf(imagePath), data: b64(imagePath) } });
    const res = await fetchJson(
      `https://generativelanguage.googleapis.com/v1beta/models/${this.model}:generateContent`,
      { method: "POST", headers: { "x-goog-api-key": k.key, "content-type": "application/json" }, body: JSON.stringify({ contents: [{ role: "user", parts }] }) },
      600000,
    );
    if (!res.ok) {
      const msg = (res.json?.error?.message || res.text || "").split("\n")[0].slice(0, 220);
      const e = new Error(`omni ${res.status}: ${msg}`);
      e.noBilling = res.status === 429 && /free_tier|billing/i.test(res.text || "");
      throw e;
    }
    const outParts = res.json?.candidates?.[0]?.content?.parts || [];
    const vid = outParts.find((p) => p.inlineData && /^video\//.test(p.inlineData.mimeType || ""));
    if (vid) {
      fs.writeFileSync(outPath, Buffer.from(vid.inlineData.data, "base64"));
    } else {
      const uri = outParts.find((p) => p.fileData?.fileUri)?.fileData.fileUri;
      if (!uri) throw new Error("omni returned no video part (shape unverified; inspect response)");
      const r = await fetch(uri, { headers: { "x-goog-api-key": k.key } });
      if (!r.ok) throw new Error(`omni file download ${r.status}`);
      fs.writeFileSync(outPath, Buffer.from(await r.arrayBuffer()));
    }
    const tokens = res.json?.usageMetadata?.totalTokenCount ?? null;
    return { path: outPath, usd: this.estimateUsd(durS), units: `${durS}s`, request_id: res.json?.responseId ?? null, tokens };
  },
};

/** fal.ai audio-driven talking-avatar (Kling avatar class): image + OUR audio in, lip-synced video out. */
export const fal = {
  id: "fal-ai/kling-video/ai-avatar/v2/standard",
  model: "fal-ai/kling-video/ai-avatar/v2/standard",
  audio: "driven",
  usdPerSec: 0.0562, // ESTIMATE from fal's published per-second price; verify on the first call.
  configured() {
    if (!env("FAL_KEY")) return { ok: false, reason: "FAL_KEY not set in venture secrets.env" };
    const b = blockedByState(this.id);
    return b ? { ok: false, reason: b } : { ok: true };
  },
  estimateUsd(durS) { return +(durS * this.usdPerSec).toFixed(3); },
  async generate({ prompt, imagePath, audioPath, durS, outPath }) {
    const key = env("FAL_KEY");
    const H = { Authorization: `Key ${key}`, "content-type": "application/json" };
    const dataUri = (f, mime) => `data:${mime};base64,${b64(f)}`;
    const sub = await fetchJson(`https://queue.fal.run/${this.model}`, {
      method: "POST", headers: H,
      body: JSON.stringify({ image_url: dataUri(imagePath, mimeOf(imagePath)), audio_url: dataUri(audioPath, "audio/mpeg"), prompt }),
    }, 120000);
    if (!sub.ok) throw new Error(`fal submit ${sub.status}: ${(sub.json?.detail || sub.text || "").toString().slice(0, 200)}`);
    const { status_url, response_url, request_id } = sub.json;
    const t0 = Date.now();
    for (;;) {
      if (Date.now() - t0 > 600000) throw new Error("fal timeout (10 min)");
      await new Promise((r) => setTimeout(r, 5000));
      const st = await fetchJson(status_url, { headers: H }, 30000);
      if (st.json?.status === "COMPLETED") break;
      if (!st.ok || st.json?.status === "FAILED") throw new Error(`fal failed ${st.status}`);
    }
    const out = await fetchJson(response_url, { headers: H }, 60000);
    const url = out.json?.video?.url;
    if (!out.ok || !url) throw new Error("fal returned no video url");
    const r = await fetch(url);
    if (!r.ok) throw new Error(`fal download ${r.status}`);
    fs.writeFileSync(outPath, Buffer.from(await r.arrayBuffer()));
    return { path: outPath, usd: this.estimateUsd(durS), units: `${durS}s`, request_id };
  },
};

export const ADAPTERS = { [omni.id]: omni, "omni": omni, [fal.id]: fal, "fal": fal };
export const DEFAULT_ORDER = ["omni", "fal"];

export function vendorOrder() {
  const ids = (process.env.VIDEO_VENDORS || "").split(",").map((s) => s.trim()).filter(Boolean);
  return (ids.length ? ids : DEFAULT_ORDER).map((i) => ADAPTERS[i]).filter(Boolean);
}
