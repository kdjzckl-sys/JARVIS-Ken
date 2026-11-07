// Lock one voice per character. Writes pipeline/voices.json and characters/registry.json.
//   node pipeline/voices.mjs            -> (re)build voices.json; designs ElevenLabs voices if the key is valid
//   node pipeline/voices.mjs --sample   -> also render one sample line per voice into renders/_acceptance/voices/
//
// ElevenLabs path (preferred): Voice Design from the briefs in characters.md (never a clone of a real person).
// Fallback path (active today): Gemini TTS prebuilt voices on the existing Gemini key (free tier).
import fs from "node:fs";
import path from "node:path";
import { env, fetchJson, readJson, writeJsonAtomic, etNow, VOICE_BRIEFS, ROOT } from "./lib/common.mjs";
import { patchRegistry, IDS } from "./lib/registry.mjs";
import { VOICES_FILE, GEMINI_TTS_MODEL, GEMINI_TTS_CHAIN, ELEVEN_MODEL, elevenKeyLooksValid, synth } from "./vendors/tts.mjs";

// Prebuilt Gemini voices matched to the characters.md briefs (low/gravelly male, raspy low female,
// bright fast male, crisp older female, neutral friendly, warm narrator).
const GEMINI_VOICES = {
  barry: "Charon", margot: "Gacrux", gus: "Puck", lolo: "Kore", interviewer: "Achird", narrator: "Sadaltager",
  host: "Zubenelgenubi", // the channel's talker (2026-11-07 "like real people talk"); Gemini lists it as "Casual"
};
const SAMPLE = {
  barry: "Circle back after my nap.", margot: "Respectfully? No.", gus: "Is this a learning opportunity?",
  lolo: "Per my last email.", interviewer: "What is your best advice for adults?", narrator: "Previously, at Diaper and Company.",
  host: "Okay, so this one's actually easy.",
};

let voices = {};
try { voices = readJson(VOICES_FILE); } catch {}
voices.version = 1;
voices["gemini-tts"] = { model: GEMINI_TTS_MODEL, models: GEMINI_TTS_CHAIN, cost_usd_per_char: 0, voices: GEMINI_VOICES };
voices.elevenlabs ||= { model: ELEVEN_MODEL, voices: {} };

const notes = [];
if (elevenKeyLooksValid()) {
  const key = env("ELEVENLABS_API_KEY");
  for (const id of IDS) {
    if (voices.elevenlabs.voices[id]?.voice_id) continue;
    const d = await fetchJson("https://api.elevenlabs.io/v1/text-to-voice/design", {
      method: "POST", headers: { "xi-api-key": key, "content-type": "application/json" },
      body: JSON.stringify({ voice_description: VOICE_BRIEFS[id].length >= 20 ? VOICE_BRIEFS[id] : VOICE_BRIEFS[id] + " voice", auto_generate_text: true }),
    }, 120000);
    const pid = d.json?.previews?.[0]?.generated_voice_id;
    if (!d.ok || !pid) { notes.push(`${id}: design failed ${d.status}`); continue; }
    const c = await fetchJson("https://api.elevenlabs.io/v1/text-to-voice", {
      method: "POST", headers: { "xi-api-key": key, "content-type": "application/json" },
      body: JSON.stringify({ voice_name: `NapTime-${id}`, voice_description: VOICE_BRIEFS[id].padEnd(20, "."), generated_voice_id: pid }),
    }, 60000);
    if (!c.ok || !c.json?.voice_id) { notes.push(`${id}: create failed ${c.status}`); continue; }
    voices.elevenlabs.voices[id] = { voice_id: c.json.voice_id, model_id: ELEVEN_MODEL };
  }
} else {
  notes.push("ELEVENLABS_API_KEY is not a valid secret key (ElevenLabs says it is a key ID; secret keys start with sk_). Using gemini-tts.");
}

const active = Object.keys(voices.elevenlabs.voices).length === IDS.length && elevenKeyLooksValid() ? "elevenlabs" : "gemini-tts";
voices.active_provider = active;
voices.updated_at = etNow();
voices.notes = notes;
writeJsonAtomic(VOICES_FILE, voices);

for (const id of IDS) {
  if (active === "elevenlabs") patchRegistry(id, { voice_provider: "elevenlabs", voice_id: voices.elevenlabs.voices[id].voice_id, voice_model_id: ELEVEN_MODEL });
  else patchRegistry(id, { voice_provider: "gemini-tts", voice_id: GEMINI_VOICES[id], voice_model_id: GEMINI_TTS_MODEL });
}
console.log(JSON.stringify({ active_provider: active, voices_file: path.relative(ROOT, VOICES_FILE), notes }, null, 2));

if (process.argv.includes("--sample")) {
  const dir = path.join(ROOT, "renders", "_acceptance", "voices");
  fs.mkdirSync(dir, { recursive: true });
  for (const id of IDS) {
    const r = await synth({ speaker: id, text: SAMPLE[id], outPath: path.join(dir, `${id}.mp3`) });
    console.log(id, r.provider, r.voice_id, r.duration_s.toFixed(2) + "s");
  }
}
