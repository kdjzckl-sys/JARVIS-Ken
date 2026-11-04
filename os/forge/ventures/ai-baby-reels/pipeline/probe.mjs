// Vendor probe. Cheap, read-only calls first. Prints a JSON summary; never prints keys.
//   node pipeline/probe.mjs [gemini|eleven|stills|all]
import { env, geminiKey, fetchJson, REELS_DIR } from "./lib/common.mjs";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";

const which = process.argv[2] || "all";
const out = {};

async function gemini() {
  const k = geminiKey();
  if (!k) return { configured: false };
  const r = { configured: true, key_env_name: k.name };
  const models = [];
  let pageToken = "";
  for (let i = 0; i < 6; i++) {
    const url = "https://generativelanguage.googleapis.com/v1beta/models?pageSize=200" + (pageToken ? `&pageToken=${encodeURIComponent(pageToken)}` : "");
    const res = await fetchJson(url, { headers: { "x-goog-api-key": k.key } });
    if (!res.ok) { r.list_status = res.status; r.list_error = (res.json?.error?.message || res.text || "").slice(0, 300); return r; }
    models.push(...(res.json.models || []));
    pageToken = res.json.nextPageToken || "";
    if (!pageToken) break;
  }
  r.list_status = 200;
  r.model_count = models.length;
  r.video_capable = models
    .filter((m) => /veo|omni|video|lyria-video/i.test(m.name) || (m.supportedGenerationMethods || []).some((x) => /predictLongRunning/i.test(x)))
    .map((m) => ({ name: m.name, methods: m.supportedGenerationMethods }));
  r.image_capable = models.filter((m) => /imagen|image/i.test(m.name)).map((m) => m.name);
  r.tts_capable = models.filter((m) => /tts|audio|live/i.test(m.name)).map((m) => m.name).slice(0, 12);
  return r;
}

async function eleven() {
  const key = env("ELEVENLABS_API_KEY");
  if (!key) return { configured: false };
  const r = { configured: true };
  const sub = await fetchJson("https://api.elevenlabs.io/v1/user/subscription", { headers: { "xi-api-key": key } });
  r.subscription_status = sub.status;
  if (sub.ok) {
    const s = sub.json;
    r.tier = s.tier;
    r.status = s.status;
    r.character_count = s.character_count;
    r.character_limit = s.character_limit;
    r.characters_remaining = (s.character_limit ?? 0) - (s.character_count ?? 0);
    r.voice_limit = s.voice_limit;
    r.can_use_instant_voice_cloning = s.can_use_instant_voice_cloning;
    r.next_reset_unix = s.next_character_count_reset_unix;
  } else {
    r.subscription_error = (sub.json?.detail?.message || sub.json?.detail?.status || sub.text || "").slice(0, 200);
  }
  const voices = await fetchJson("https://api.elevenlabs.io/v1/voices", { headers: { "xi-api-key": key } });
  r.voices_status = voices.status;
  if (voices.ok) r.account_voice_count = (voices.json.voices || []).length;
  else r.voices_error = (voices.json?.detail?.message || voices.json?.detail?.status || voices.text || "").slice(0, 200);
  return r;
}

function stills() {
  const home = os.homedir();
  const has = (f) => { try { return fs.readFileSync(path.join(home, f), "utf8").trim().length > 0; } catch { return false; } };
  return {
    cloudflare_creds_configured: (!!(process.env.CF_ACCOUNT_ID || process.env.CLOUDFLARE_ACCOUNT_ID) || has(".cf_account")) && (!!(process.env.CF_API_TOKEN || process.env.CLOUDFLARE_API_TOKEN) || has(".cf_token")),
    still_cli: fs.existsSync(path.join(REELS_DIR, "still-cli.mjs")),
    note: "still-cli.mjs = Cloudflare FLUX.1-schnell (Apache-2.0); Pollinations is licence-rejected in this repo (2026-08-22) so it is not used.",
  };
}

if (which === "all" || which === "gemini") out.gemini = await gemini();
if (which === "all" || which === "eleven") out.elevenlabs = await eleven();
if (which === "all" || which === "stills") out.stills = stills();
console.log(JSON.stringify(out, null, 2));
