// TTS adapters. One interface:
//   synth({ speaker, text, settings, outPath }) -> { path, duration_s, provider, model, voice_id, usd, chars, words|null, request_id }
// Providers: elevenlabs (preferred, needs a valid sk_ key + voice ids in voices.json) and
// gemini-tts (free tier on the existing Gemini key; prebuilt voices steered by a style prefix).
// kokoro (local open-weights Kokoro-82M, Apache-2.0; offline, $0): ONLY when the caller asks for it with
// args.engine = "kokoro" (or settings.engine). It is never picked automatically. See vendors/kokoro/README.md.
import fs from "node:fs";
import path from "node:path";
import { spawn } from "node:child_process";
import { env, geminiKey, fetchJson, readJson, freeRamGb, LOCALAPPDATA, PIPELINE, VOICE_BRIEFS, TALK_NOTES, TALK_SCENES } from "../lib/common.mjs";
import { pcmToMp3, toMp3, probe } from "../lib/media.mjs";

export const VOICES_FILE = path.join(PIPELINE, "voices.json");
export const ELEVEN_MODEL = "eleven_multilingual_v2";
export const GEMINI_TTS_MODEL = "gemini-3.8-flash-tts";
export const GEMINI_TTS_CHAIN = ["gemini-3.8-flash-tts", "gemini-3.8-flash-lite-tts", "gemini-3.1-flash-tts-preview", "gemini-2.5-flash-preview-tts", "gemini-2.5-pro-preview-tts"];
// Rough list price, ElevenLabs Starter-class overage. Used for ESTIMATES only; real spend is logged from the call.
export const ELEVEN_USD_PER_CHAR = 0.0003;

export function loadVoices() {
  try { return readJson(VOICES_FILE); } catch { return null; }
}

export function elevenKeyLooksValid() {
  return /^sk_/.test(env("ELEVENLABS_API_KEY"));
}

/** Which provider will actually speak for this speaker. */
export function pickProvider(speaker, voices = loadVoices()) {
  if (voices?.elevenlabs?.voices?.[speaker]?.voice_id && elevenKeyLooksValid()) return "elevenlabs";
  if (voices?.["gemini-tts"]?.voices?.[speaker]) return "gemini-tts";
  return null;
}

export function estimateTtsUsd(provider, text) {
  return provider === "elevenlabs" ? text.length * ELEVEN_USD_PER_CHAR : 0;
}

/** Character-level alignment -> [{w, start, end}] word timings. */
function wordsFromAlignment(al) {
  if (!al?.characters) return null;
  const words = [];
  let cur = "", s = 0, e = 0;
  al.characters.forEach((ch, i) => {
    const st = al.character_start_times_seconds[i], en = al.character_end_times_seconds[i];
    if (/\s/.test(ch)) {
      if (cur) { words.push({ w: cur, start: s, end: e }); cur = ""; }
    } else {
      if (!cur) s = st;
      cur += ch; e = en;
    }
  });
  if (cur) words.push({ w: cur, start: s, end: e });
  return words;
}

async function synthEleven({ speaker, text, settings = {}, outPath }, voices) {
  const v = voices.elevenlabs.voices[speaker];
  const model = v.model_id || ELEVEN_MODEL;
  const res = await fetchJson(
    `https://api.elevenlabs.io/v1/text-to-speech/${v.voice_id}/with-timestamps?output_format=mp3_44100_128`,
    {
      method: "POST",
      headers: { "xi-api-key": env("ELEVENLABS_API_KEY"), "content-type": "application/json" },
      body: JSON.stringify({
        text, model_id: model,
        voice_settings: {
          stability: settings.stability ?? 0.55, similarity_boost: settings.similarity_boost ?? 0.75,
          style: settings.style ?? 0.2, speed: settings.speed ?? 1.0, use_speaker_boost: true,
        },
      }),
    },
    120000,
  );
  if (!res.ok) throw new Error(`elevenlabs tts ${res.status}: ${(res.json?.detail?.message || res.json?.detail?.status || res.text || "").slice(0, 200)}`);
  const raw = `${outPath}.src.mp3`;
  fs.writeFileSync(raw, Buffer.from(res.json.audio_base64, "base64"));
  toMp3(raw, outPath, false); // keep alignment timings valid: no trim
  fs.unlinkSync(raw);
  const al = res.json.normalized_alignment || res.json.alignment;
  return {
    path: outPath, duration_s: probe(outPath).duration_s, provider: "elevenlabs", model, voice_id: v.voice_id,
    usd: text.length * ELEVEN_USD_PER_CHAR, chars: text.length, words: wordsFromAlignment(al),
    request_id: res.headers.get("request-id") || null,
  };
}

// Director's notes for the "talk" style (TALK_* in common.mjs). The notes sit above the transcript
// heading so the model performs them instead of reading them out.
function talkNotes(sceneKey) {
  const scene = TALK_SCENES[sceneKey] || TALK_SCENES.host;
  return `## THE SCENE\n${scene}\n\n### DIRECTOR'S NOTES\nStyle: ${TALK_NOTES.style}\nPacing: ${TALK_NOTES.pacing}\nAccent: ${TALK_NOTES.accent}`;
}

/**
 * Two-speaker conversation in ONE Gemini call (multiSpeakerVoiceConfig, max 2 speakers), so the
 * second voice actually reacts to the first instead of each line being voiced alone.
 * turns: [{ speaker, text }]. Returns one mp3 for the whole exchange.
 */
export async function synthDialog({ turns, outPath, scene = "sitcom" }) {
  const voices = loadVoices();
  const g = voices?.["gemini-tts"];
  if (!g) throw new Error("no gemini-tts voices");
  const k = geminiKey();
  if (!k) throw new Error("no Gemini key");
  const names = [...new Set(turns.map((t) => t.speaker))];
  if (names.length > 2) throw new Error(`synthDialog takes at most 2 speakers, got ${names.length}`);
  for (const n of names) if (!g.voices[n]) throw new Error(`no gemini voice for "${n}"`);
  const label = (n) => n.charAt(0).toUpperCase() + n.slice(1);
  const profiles = names.map((n) => `${label(n)}: a ${VOICE_BRIEFS[n] || "natural adult"} voice.`).join("\n");
  const transcript = turns.map((t) => `${label(t.speaker)}: ${t.text}`).join("\n");
  const speechConfig = {
    multiSpeakerVoiceConfig: {
      speakerVoiceConfigs: names.map((n) => ({ speaker: label(n), voiceConfig: { prebuiltVoiceConfig: { voiceName: g.voices[n] } } })),
    },
  };
  // gemini-3.8 TTS (verified 2026-11-07): multi-speaker needs one text part per turn tagged with
  // speechMetadata.speaker, and rejects both an untagged notes part and systemInstruction. So the
  // turn-taking comes from voicing the exchange in one call; the dialog text carries the naturalness.
  // Older models take the classic one-part "Name: line" transcript with director's notes on top.
  let out;
  try {
    out = await geminiCall(g, k, [{ parts: turns.map((t) => ({ text: t.text, speechMetadata: { speaker: label(t.speaker) } })) }], speechConfig);
  } catch (e) {
    const prompt = `# AUDIO PROFILE\n${profiles}\nReal people talking, not voice actors reading.\n\n${talkNotes(scene)}\n\n#### TRANSCRIPT\n${transcript}`;
    out = await geminiCall(g, k, [{ parts: [{ text: prompt }] }], speechConfig);
  }
  const { res, model } = out;
  writeGeminiAudio(res, outPath);
  return {
    path: outPath, duration_s: probe(outPath).duration_s, provider: "gemini-tts", model, voice_id: names.map((n) => g.voices[n]).join("+"),
    usd: 0, chars: transcript.length, words: null, request_id: null,
  };
}

// Free tier: ~10 requests/day PER MODEL. Walk the model chain; a short per-minute 429 is waited out,
// a per-day 429 (retry hint in hours) moves on to the next model.
async function geminiCall(g, k, promptOrContents, speechConfig) {
  const contents = typeof promptOrContents === "string" ? [{ parts: [{ text: promptOrContents }] }] : promptOrContents;
  const chain = g.models || [g.model];
  let res, usedModel = chain[0];
  outer: for (const model of chain) {
    usedModel = model;
    for (let attempt = 0; attempt < 3; attempt++) {
      res = await fetchJson(
        `https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent`,
        {
          method: "POST",
          headers: { "x-goog-api-key": k.key, "content-type": "application/json" },
          body: JSON.stringify({ contents, generationConfig: { responseModalities: ["AUDIO"], speechConfig } }),
        },
        120000,
      );
      if (res.status !== 429) break outer;
      const msg = res.json?.error?.message || "";
      const secs = (() => { const m = /retry in (?:(\d+)h)?(?:(\d+)m)?([\d.]+)s/i.exec(msg); return m ? (+(m[1] || 0)) * 3600 + (+(m[2] || 0)) * 60 + Number(m[3]) : 20; })();
      if (secs > 90 || /per day/i.test(msg)) continue outer;
      await new Promise((r) => setTimeout(r, (secs + 1) * 1000));
    }
  }
  if (!res.ok) throw new Error(`gemini tts ${res.status}: ${(res.json?.error?.message || res.text || "").slice(0, 200)}`);
  return { res, model: usedModel };
}

function writeGeminiAudio(res, outPath) {
  const part = res.json?.candidates?.[0]?.content?.parts?.find((p) => p.inlineData);
  if (!part) throw new Error("gemini tts returned no audio");
  const buf = Buffer.from(part.inlineData.data, "base64");
  const mime = part.inlineData.mimeType || "";
  if (/wav|wave/.test(mime)) {
    const raw = `${outPath}.src.wav`;
    fs.writeFileSync(raw, buf);
    toMp3(raw, outPath);
    fs.unlinkSync(raw);
  } else {
    pcmToMp3(buf, Number(/rate=(\d+)/.exec(mime)?.[1] || 24000), outPath);
  }
}

async function synthGemini({ speaker, text, outPath, settings = {} }, voices) {
  const g = voices["gemini-tts"];
  const voiceName = g.voices[speaker];
  const k = geminiKey();
  if (!k) throw new Error("no Gemini key");
  const brief = VOICE_BRIEFS[speaker] || "";
  // Director's-notes style: the style line is kept apart from the transcript so it is not read aloud.
  // settings.talk = a TALK_SCENES key -> full scene + director's notes ("like real people talk").
  if (settings.talk) {
    const prompt = `# AUDIO PROFILE\nA ${brief} voice. A real person talking, not a voice actor reading.\n\n${talkNotes(settings.talk)}\n\n#### TRANSCRIPT\n${text}`;
    const { res, model } = await geminiCall(g, k, prompt, { voiceConfig: { prebuiltVoiceConfig: { voiceName } } });
    g.model = model;
    writeGeminiAudio(res, outPath);
    return {
      path: outPath, duration_s: probe(outPath).duration_s, provider: "gemini-tts", model, voice_id: voiceName,
      usd: 0, chars: text.length, words: null, request_id: null, style: settings.talk,
    };
  }
  const prompt = `# AUDIO PROFILE\nA ${brief} voice. Natural adult human delivery.\n\n# TRANSCRIPT\n${text}`;
  // Free tier: ~10 requests/day PER MODEL. Walk the model chain; a short per-minute 429 is waited out,
  // a per-day 429 (retry hint in hours) moves on to the next model.
  const chain = g.models || [g.model];
  let res, usedModel = chain[0];
  outer: for (const model of chain) {
    usedModel = model;
    for (let attempt = 0; attempt < 3; attempt++) {
      res = await fetchJson(
        `https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent`,
        {
          method: "POST",
          headers: { "x-goog-api-key": k.key, "content-type": "application/json" },
          body: JSON.stringify({
            contents: [{ parts: [{ text: prompt }] }],
            generationConfig: { responseModalities: ["AUDIO"], speechConfig: { voiceConfig: { prebuiltVoiceConfig: { voiceName } } } },
          }),
        },
        120000,
      );
      if (res.status !== 429) break outer;
      const msg = res.json?.error?.message || "";
      const secs = (() => { const m = /retry in (?:(\d+)h)?(?:(\d+)m)?([\d.]+)s/i.exec(msg); return m ? (+(m[1] || 0)) * 3600 + (+(m[2] || 0)) * 60 + Number(m[3]) : 20; })();
      if (secs > 90 || /per day/i.test(msg)) continue outer;   // daily bucket empty: next model
      await new Promise((r) => setTimeout(r, (secs + 1) * 1000));
    }
  }
  g.model = usedModel;
  if (!res.ok) throw new Error(`gemini tts ${res.status}: ${(res.json?.error?.message || res.text || "").slice(0, 200)}`);
  const part = res.json?.candidates?.[0]?.content?.parts?.find((p) => p.inlineData);
  if (!part) throw new Error("gemini tts returned no audio");
  const buf = Buffer.from(part.inlineData.data, "base64");
  const mime = part.inlineData.mimeType || "";
  if (/wav|wave/.test(mime)) {
    const raw = `${outPath}.src.wav`;
    fs.writeFileSync(raw, buf);
    toMp3(raw, outPath);
    fs.unlinkSync(raw);
  } else {
    const rate = Number(/rate=(\d+)/.exec(mime)?.[1] || 24000);
    pcmToMp3(buf, rate, outPath);
  }
  return {
    path: outPath, duration_s: probe(outPath).duration_s, provider: "gemini-tts", model: g.model, voice_id: voiceName,
    usd: 0, chars: text.length, words: null, request_id: null,
  };
}

// ---- kokoro (local) ----------------------------------------------------------------------------
export const KOKORO_DIR = path.join(PIPELINE, "vendors", "kokoro");
export const KOKORO_HOME = process.env.JARVIS_KOKORO_HOME || path.join(LOCALAPPDATA, "jarvis", "kokoro");
const KOKORO_PY = path.join(KOKORO_HOME, "venv", process.platform === "win32" ? "Scripts/python.exe" : "bin/python");
const ENGINES = new Set(["kokoro", "gemini-tts", "elevenlabs"]);

/** True when the Kokoro runtime is installed (install.py ran). Cheap: no model load, no hashing. */
export function kokoroReady() {
  return fs.existsSync(KOKORO_PY) && fs.existsSync(path.join(KOKORO_HOME, "install.json"));
}

// The worker gets no API keys or tokens: only what Windows + Python need to start.
function kokoroEnv() {
  const pick = ["SystemRoot", "SYSTEMROOT", "WINDIR", "SystemDrive", "TEMP", "TMP", "LOCALAPPDATA", "USERPROFILE",
    "NUMBER_OF_PROCESSORS", "PROCESSOR_ARCHITECTURE", "JARVIS_KOKORO_HOME"];
  const e = {};
  for (const k of pick) if (process.env[k]) e[k] = process.env[k];
  const sys = e.SystemRoot || e.SYSTEMROOT || "C:\\Windows";
  e.PATH = `${sys}\\System32;${sys}`;
  return e; // no PYTHON* vars: -I ignores them; UTF-8 comes from -X utf8 + synth.py's explicit decode
}

function runKokoro(req, timeoutMs = 180000) {
  return new Promise((resolve, reject) => {
    const p = spawn(KOKORO_PY, ["-I", "-B", "-X", "utf8", path.join(KOKORO_DIR, "synth.py")], { env: kokoroEnv(), windowsHide: true });
    let out = "", err = "";
    const t = setTimeout(() => { p.kill(); reject(new Error(`kokoro timed out after ${timeoutMs / 1000}s`)); }, timeoutMs);
    p.stdout.on("data", (d) => { out += d; });
    p.stderr.on("data", (d) => { err += d; });
    p.on("error", (e) => { clearTimeout(t); reject(new Error(`kokoro not runnable: ${e.message}`)); });
    p.on("close", () => {
      clearTimeout(t);
      const line = out.trim().split(/\r?\n/).pop() || "";
      let j = null;
      try { j = JSON.parse(line); } catch {}
      if (j?.ok) resolve(j);
      else reject(new Error(`kokoro: ${j?.error || err.trim().split(/\r?\n/).pop() || "no reply"}`.slice(0, 300)));
    });
    p.stdin.on("error", () => {}); // worker died before reading stdin: the close handler reports why
    p.stdin.end(Buffer.from(JSON.stringify(req), "utf8"));
  });
}

async function synthKokoro({ speaker, text, settings = {}, outPath }, voices) {
  const k = voices?.kokoro;
  const voiceId = settings.kokoro_voice || k?.voices?.[speaker];
  if (!voiceId) throw new Error(`no kokoro voice for "${speaker}" (voices.json kokoro.voices)`);
  if (!kokoroReady()) throw new Error(`kokoro not installed at ${KOKORO_HOME} (py -3 -I ${path.join(KOKORO_DIR, "install.py")})`);
  const minRam = k?.min_free_ram_gb ?? 0.6;
  const free = freeRamGb();
  if (free < minRam) throw new Error(`kokoro RAM guard: ${free.toFixed(2)} GB free < ${minRam} GB`);
  const wav = path.resolve(`${outPath}.src.wav`);
  const r = await runKokoro({
    text, voice: voiceId, out: wav, speed: settings.speed ?? k?.speed ?? 1.0,
    variant: settings.kokoro_variant || k?.variant || "fp32", verify: settings.verify || "fast",
  });
  try { toMp3(wav, outPath); } finally { try { fs.unlinkSync(wav); } catch {} }
  return {
    path: outPath, duration_s: probe(outPath).duration_s, provider: "kokoro", model: r.model, voice_id: voiceId,
    usd: 0, chars: text.length, words: null, request_id: null,
    engine_stats: { load_s: r.load_s, synth_s: r.synth_s, rtf: r.rtf, peak_mb: r.peak_mb, raw_s: r.seconds },
  };
}

export async function synth(args) {
  const voices = loadVoices();
  const engine = args.engine || args.settings?.engine || null;
  if (engine && !ENGINES.has(engine)) throw new Error(`unknown TTS engine "${engine}" (kokoro | gemini-tts | elevenlabs)`);
  if (engine === "kokoro") return synthKokoro(args, voices);
  if (engine === "gemini-tts") {
    if (!voices?.["gemini-tts"]?.voices?.[args.speaker]) throw new Error(`no gemini-tts voice for "${args.speaker}"`);
    return synthGemini(args, voices);
  }
  if (engine === "elevenlabs") {
    if (pickProvider(args.speaker, voices) !== "elevenlabs") throw new Error(`elevenlabs not usable for "${args.speaker}"`);
    return synthEleven(args, voices);
  }
  const provider = pickProvider(args.speaker, voices);
  if (!provider) throw new Error(`no voice for speaker "${args.speaker}" (run: node pipeline/voices.mjs)`);
  return provider === "elevenlabs" ? synthEleven(args, voices) : synthGemini(args, voices);
}
