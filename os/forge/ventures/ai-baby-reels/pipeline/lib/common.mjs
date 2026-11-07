// Shared helpers for the Nap Time Network generation pipeline. Zero dependencies.
// Secrets are loaded here and never printed, logged or put in a URL.
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import crypto from "node:crypto";
import { fileURLToPath } from "node:url";

export const HERE = path.dirname(fileURLToPath(import.meta.url));
export const PIPELINE = path.resolve(HERE, "..");
export const ROOT = path.resolve(PIPELINE, "..");
export const REPO = path.resolve(ROOT, "..", "..", "..", "..");
export const REELS_DIR = path.join(REPO, "jarvis-reels");
export const LOCALAPPDATA = process.env.LOCALAPPDATA || path.join(os.homedir(), "AppData", "Local");
export const VENTURE_SECRETS = path.join(LOCALAPPDATA, "jarvis", "ai-baby-reels", "secrets.env");
export const SPEND_LOG = path.join(ROOT, "spend.log");

export const STYLE_LINE =
  "stylized 3D animated film style, soft global illumination, warm cinematic color grade, expressive cartoon proportions, clean background, not photorealistic, 9:16 vertical framing";
export const STYLE_LINE_169 = STYLE_LINE.replace("9:16 vertical framing", "16:9 widescreen framing");

// Verbatim look prompts from contracts/characters.md. Do not paraphrase.
export const LOOKS = {
  barry:
    "a chubby toddler boy with a bare round head and two small wispy sandy-blond puffs of hair above his ears, round rosy cheeks, half-lidded unimpressed eyes, one raised eyebrow, wearing a deep teal chunky shawl-collar knit cardigan over an ivory collared romper with rolled sleeves, burnt orange suspenders, chestnut brown leather lace-up booties, an oversized gold wristwatch",
  margot:
    "a toddler girl with two tiny dark pigtails on top of her head, big round tortoiseshell glasses, sleepy skeptical eyes, wearing an oversized mustard cardigan over a cream onesie, large studio headphones around her neck",
  gus: "a cheerful bald toddler boy with one curl of black hair on his forehead, huge bright eyes, a wide gummy smile with two tiny teeth, wearing a blue-and-white striped onesie with a lanyard ID badge that says INTERN",
  lolo: "a toddler girl with a neat auburn bob haircut, a tiny pearl necklace, calm judgmental eyes, wearing a lavender blazer over a white onesie, holding a small clipboard",
};

export const VOICE_BRIEFS = {
  barry: "deep gravelly middle-aged male executive, slow deliberate pacing, unimpressed, American",
  margot: "raspy low female podcast host, dry sarcastic deadpan, relaxed pacing, American",
  gus: "eager young adult male, fast enthusiastic pacing, earnest, American",
  lolo: "precise polished older female manager, calm, clipped consonants, quietly menacing politeness",
  interviewer: "neutral friendly adult in their thirties, warm clear conversational delivery, American",
  narrator: "neutral warm adult narrator, steady storyteller pacing, American",
  host: "casual man in his late twenties who explains spreadsheets to coworkers every day, easy and a little amused, American",
};

// "Talk" direction. Kenneth 2026-11-07: "the reels should be like real people talk but its ai".
// Passed as Gemini TTS director's notes (kept out of the transcript, so never read aloud) when a caller
// sets settings.talk to a scene key. TALK_VERSION goes into callers' cache hashes so a change re-voices.
export const TALK_VERSION = "talk-v1";
export const TALK_NOTES = {
  style:
    "Unscripted and spoken, like a screen-share with a friend or a voice memo, not a read. Real human texture: small breaths, leaning on the one word that matters, dropping the voice a little on asides, a hint of amusement. Never announcer-smooth, never audiobook, never salesy.",
  pacing:
    "Uneven like real speech: quicker through the obvious parts, a short beat before the important bit, slower on numbers and names so they land. Questions go up at the end like real questions.",
  accent: "General American, casual.",
};
export const TALK_SCENES = {
  host:
    "He is sitting beside a friend at their desk, laptop open between them, showing them something he figured out at work. Relaxed. He genuinely wants them to get it, so he checks in with them as he goes.",
  sitcom:
    "Coworkers who know each other far too well, mid-conversation in an office. Each line reacts to the one before it; they pick up each other's cues fast and never sound like they are reading. Deadpan characters stay deadpan, but still sound like people, not narrators.",
};

export function parseEnvFile(file) {
  const out = {};
  let txt = "";
  try {
    txt = fs.readFileSync(file, "utf8");
  } catch {
    return out;
  }
  for (const line of txt.split(/\r?\n/)) {
    const m = /^\s*([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(.*?)\s*$/.exec(line);
    if (!m || m[1].startsWith("#")) continue;
    let v = m[2];
    if ((v.startsWith('"') && v.endsWith('"')) || (v.startsWith("'") && v.endsWith("'"))) v = v.slice(1, -1);
    out[m[1]] = v;
  }
  return out;
}

let _env = null;
/** Merged secrets: process env > venture secrets.env > jarvis-voice/.env. Never printed. */
export function env(name) {
  if (!_env) {
    _env = {
      ...parseEnvFile(path.join(REPO, "jarvis-voice", ".env")),
      ...parseEnvFile(VENTURE_SECRETS),
    };
  }
  return (process.env[name] || _env[name] || "").trim();
}

/** Gemini key: GEMINI_API_KEY if present, else the Google AI keys that ARE in jarvis-voice/.env. */
export function geminiKey() {
  for (const n of ["GEMINI_API_KEY", "GOOGLE_API_KEY", "GOOGLE_API_KEY_MERCEDES", "GOOGLE_API_KEY_FERRARI"]) {
    const v = env(n);
    if (v) return { name: n, key: v };
  }
  return null;
}

export function sha256File(f) {
  return crypto.createHash("sha256").update(fs.readFileSync(f)).digest("hex");
}

export function readJson(f) {
  return JSON.parse(fs.readFileSync(f, "utf8").replace(/^﻿/, ""));
}

export function writeJsonAtomic(f, obj) {
  fs.mkdirSync(path.dirname(f), { recursive: true });
  const tmp = `${f}.${process.pid}.tmp`;
  fs.writeFileSync(tmp, JSON.stringify(obj, null, 2) + "\n");
  fs.renameSync(tmp, f);
}

/** ET ISO-8601 with explicit offset (EST/EDT) for "now". */
export function etNow(d = new Date()) {
  const fmt = new Intl.DateTimeFormat("en-US", {
    timeZone: "America/New_York",
    hour12: false,
    year: "numeric", month: "2-digit", day: "2-digit",
    hour: "2-digit", minute: "2-digit", second: "2-digit",
    timeZoneName: "longOffset",
  });
  const p = Object.fromEntries(fmt.formatToParts(d).map((x) => [x.type, x.value]));
  const off = (p.timeZoneName || "GMT-05:00").replace("GMT", "") || "+00:00";
  const hh = p.hour === "24" ? "00" : p.hour;
  return `${p.year}-${p.month}-${p.day}T${hh}:${p.minute}:${p.second}${off.length === 3 ? off + ":00" : off}`;
}

export function freeRamGb() {
  return os.freemem() / 1024 / 1024 / 1024;
}

/** Build the full visual prompt: global style line + verbatim looks + scene. */
export function visualPrompt(chars, shotPrompt, aspect = "9:16") {
  const looks = chars.map((c) => LOOKS[c]).filter(Boolean).join("; ");
  const style = aspect === "16:9" ? STYLE_LINE_169 : STYLE_LINE;
  return [style, looks, shotPrompt].filter(Boolean).join(". ");
}

export async function fetchJson(url, opts = {}, timeoutMs = 60000) {
  const ctrl = new AbortController();
  const t = setTimeout(() => ctrl.abort(), timeoutMs);
  try {
    const r = await fetch(url, { ...opts, signal: ctrl.signal });
    const text = await r.text();
    let json = null;
    try { json = JSON.parse(text); } catch {}
    return { ok: r.ok, status: r.status, json, text, headers: r.headers };
  } finally {
    clearTimeout(t);
  }
}
