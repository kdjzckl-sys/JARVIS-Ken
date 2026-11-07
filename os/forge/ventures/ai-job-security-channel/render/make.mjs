// AI Job Security channel: episode renderer (forge venture, Class B, $0).
//   node render/make.mjs <epNN> [--draft] [--clip <N>] [--dry-run] [--smoke]
//
// Reads episodes/<epNN>/scenes.json (contracts/scene.schema.json), makes the voiceover with the free
// Gemini TTS adapter from ai-baby-reels (one call per voiced section, cached), writes props, and renders
//   1920x1080 -> renders/<epNN>/master.mp4
//   --clip N  -> 1080x1920 -> renders/<epNN>-clip<N>/master.mp4  (clip N is defined in scenes.json "clips")
// --draft  = Remotion --scale=0.5.   --dry-run = validate + plan + write props, no TTS, no render.
// --smoke  = render only the first 2 seconds at scale 0.5 to master.smoke.mp4 (use only when the forge preflight says GO).
// Concurrency is always 1. Nothing here posts, buys, or signs in.
//
// Exit: 0 ok | 1 failed | 2 bad args / invalid scenes / tts policy | 5 RAM gate (assets built, render skipped)
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import crypto from "node:crypto";
import { spawnSync } from "node:child_process";
import { fileURLToPath, pathToFileURL } from "node:url";

const HERE = path.dirname(fileURLToPath(import.meta.url));
const VENTURE = path.resolve(HERE, "..");
const REPO = path.resolve(VENTURE, "..", "..", "..", "..");
const REELS_DIR = path.join(REPO, "jarvis-reels");
const BABY = path.join(REPO, "os", "forge", "ventures", "ai-baby-reels", "pipeline");
const SCHEMA = path.join(VENTURE, "contracts", "scene.schema.json");

const FPS = 30;
const MIN_FREE_RAM_GB = 1.5;
const MAX_TTS_CALLS = 14; // about 12 is the target; hard cap protects the free-tier daily quota
const TAIL_S = 0.4; // breathing room after the last word of a section
const WPS = 2.6; // dry-run estimate only: spoken words per second

const argv = process.argv.slice(2);
const flag = (n) => argv.includes(n);
const clipIdx = argv.indexOf("--clip");
const clipN = clipIdx >= 0 ? Number(argv[clipIdx + 1]) : null;
const ep = argv.find((a, i) => !a.startsWith("--") && !(clipIdx >= 0 && i === clipIdx + 1));
const DRY = flag("--dry-run");
const DRAFT = flag("--draft");
const SMOKE = flag("--smoke");

const die = (code, msg) => { console.error(msg); process.exit(code); };
if (!ep || !/^[a-z0-9_-]+$/.test(ep)) die(2, "usage: node render/make.mjs <epNN> [--draft] [--clip <N>] [--dry-run] [--smoke]");
if (clipIdx >= 0 && !(Number.isInteger(clipN) && clipN >= 1)) die(2, "--clip needs a positive integer");

const log = (m) => console.log(`[make ${ep}${clipN ? `/clip${clipN}` : ""}] ${m}`);
const readJson = (f) => JSON.parse(fs.readFileSync(f, "utf8").replace(/^﻿/, ""));
const writeJson = (f, o) => { fs.mkdirSync(path.dirname(f), { recursive: true }); const t = `${f}.${process.pid}.tmp`; fs.writeFileSync(t, JSON.stringify(o, null, 2) + "\n"); fs.renameSync(t, f); };
const freeRamGb = () => os.freemem() / 1024 / 1024 / 1024;

// ---------- minimal JSON-schema subset validator (schema file stays authoritative) ----------
function validate(schema, root, v, p, errs) {
  if (schema.$ref) {
    const target = schema.$ref.replace(/^#\//, "").split("/").reduce((o, k) => o?.[k], root);
    if (!target) { errs.push(`${p}: unresolved ${schema.$ref}`); return; }
    return validate(target, root, v, p, errs);
  }
  if (schema.oneOf) {
    const results = schema.oneOf.map((s) => { const e = []; validate(s, root, v, p, e); return e; });
    const ok = results.filter((e) => e.length === 0).length;
    if (ok === 1) return;
    if (ok > 1) { errs.push(`${p}: matches more than one alternative`); return; }
    // pick the branch whose "kind" const matches, else the first; its errors are the useful ones
    const idx = schema.oneOf.findIndex((s) => {
      const t = s.$ref ? s.$ref.replace(/^#\//, "").split("/").reduce((o, k) => o?.[k], root) : s;
      return t?.properties?.kind?.const !== undefined && t.properties.kind.const === v?.kind;
    });
    if (idx < 0 && v && typeof v === "object" && v.kind) { errs.push(`${p}: unknown kind "${v.kind}"`); return; }
    // no kind match: prefer the branch whose basic type fits the value, so errors point at the real problem
    const fit = idx >= 0 ? idx : Math.max(0, results.findIndex((e) => !e.some((x) => x.startsWith(`${p}: expected`))));
    errs.push(...(results[fit].length ? results[fit] : [`${p}: matches no alternative`]));
    return;
  }
  const types = schema.type ? [].concat(schema.type) : null;
  if (types) {
    const actual = v === null ? "null" : Array.isArray(v) ? "array" : Number.isInteger(v) ? "integer" : typeof v;
    const okT = types.some((t) => t === actual || (t === "number" && actual === "integer"));
    if (!okT) { errs.push(`${p}: expected ${types.join("|")}, got ${actual}`); return; }
  }
  if (schema.const !== undefined && v !== schema.const) errs.push(`${p}: must be ${JSON.stringify(schema.const)}`);
  if (schema.enum && !schema.enum.includes(v)) errs.push(`${p}: must be one of ${schema.enum.join(", ")} (got ${JSON.stringify(v)})`);
  if (typeof v === "string") {
    if (schema.minLength !== undefined && v.length < schema.minLength) errs.push(`${p}: too short`);
    if (schema.pattern && !new RegExp(schema.pattern).test(v)) errs.push(`${p}: "${v}" does not match ${schema.pattern}`);
  }
  if (typeof v === "number" && schema.minimum !== undefined && v < schema.minimum) errs.push(`${p}: ${v} < minimum ${schema.minimum}`);
  if (Array.isArray(v)) {
    if (schema.minItems !== undefined && v.length < schema.minItems) errs.push(`${p}: needs at least ${schema.minItems} item(s)`);
    if (schema.items) v.forEach((x, i) => validate(schema.items, root, x, `${p}[${i}]`, errs));
  }
  if (v && typeof v === "object" && !Array.isArray(v)) {
    for (const r of schema.required || []) if (!(r in v)) errs.push(`${p}: missing "${r}"`);
    const props = schema.properties || {};
    if (schema.additionalProperties === false) for (const k of Object.keys(v)) if (!(k in props)) errs.push(`${p}: unknown field "${k}"`);
    if (schema.additionalProperties && typeof schema.additionalProperties === "object")
      for (const k of Object.keys(v)) if (!(k in props)) validate(schema.additionalProperties, root, v[k], `${p}.${k}`, errs);
    for (const [k, s] of Object.entries(props)) if (k in v) validate(s, root, v[k], `${p}.${k}`, errs);
  }
}

// ---------- load + validate ----------
const scenesPath = path.join(VENTURE, "episodes", ep, "scenes.json");
if (!fs.existsSync(scenesPath)) die(2, `no scenes file: ${scenesPath}`);
let scenes;
try { scenes = readJson(scenesPath); } catch (e) { die(2, `scenes.json is not valid JSON: ${e.message}`); }
const schema = readJson(SCHEMA);
const errs = [];
validate(schema, schema, scenes, "$", errs);
const ids = new Set();
for (const s of scenes.sections || []) { if (ids.has(s.id)) errs.push(`duplicate section id "${s.id}"`); ids.add(s.id); }
for (const c of scenes.clips || []) for (const s of c.sections || []) if (typeof s === "string" && !ids.has(s)) errs.push(`clip ${c.n}: unknown section "${s}"`);
const clipNs = (scenes.clips || []).map((c) => c.n);
if (new Set(clipNs).size !== clipNs.length) errs.push("duplicate clip n");
if (errs.length) die(2, `scenes.json INVALID (${errs.length}):\n  ` + errs.slice(0, 25).join("\n  "));

// ---------- pick the section list ----------
let list, outName, width, height, label;
if (clipN) {
  const clip = (scenes.clips || []).find((c) => c.n === clipN);
  if (!clip) die(2, `episode ${ep} has no clip ${clipN} (defined: ${clipNs.join(", ") || "none"}). Clips live in scenes.json "clips"; episodes/${ep}/clips.md is the prose plan.`);
  const byId = Object.fromEntries(scenes.sections.map((s) => [s.id, s]));
  list = clip.sections.map((s) => (typeof s === "string" ? byId[s] : s));
  outName = `${ep}-clip${clipN}`; width = 1080; height = 1920; label = `${scenes.title} (clip ${clipN}: ${clip.title})`;
} else {
  list = scenes.sections; outName = ep; width = 1920; height = 1080; label = scenes.title;
}
const rdir = path.join(VENTURE, "renders", outName);
const masterDir = path.join(VENTURE, "renders", ep);
const voiced = list.filter((s) => s.vo.trim());
if (voiced.length > MAX_TTS_CALLS) die(2, `${voiced.length} voiced sections > ${MAX_TTS_CALLS}: merge sections (one TTS call per section, free-tier quota).`);

// Voice = "host" with the talk direction. Kenneth 2026-11-07: "the reels should be like real people
// talk but its ai" (was "narrator", an audiobook read). The speaker and TALK_VERSION are in the cache
// hash, so a voice or direction change re-voices instead of reusing the old read.
const { TALK_VERSION } = await import(pathToFileURL(path.join(BABY, "lib", "common.mjs")).href);
const SPEAKER = "host";
const VOICE_TAG = `${SPEAKER}:${TALK_VERSION}`;
const hashOf = (s) => crypto.createHash("sha256").update(`${VOICE_TAG}\n${s.vo.trim()}`).digest("hex").slice(0, 16);
const estS = (s) => s.vo.trim().split(/\s+/).filter(Boolean).length / WPS;
// Element times (at / until / items[].at / highlights[].at) are planned from word position at WPS words/s.
// Real TTS reads at its own pace (the talk voice runs ~2.7-2.8 w/s), so once a section has audio, stretch
// its times by audio/estimate. Otherwise a quicker read leaves the picture behind the voice and ends on dead air.
const scaleT = (t, k, cap) => (typeof t === "number" ? Math.min(cap, Math.round(t * k * 100) / 100) : t);
const retime = (els, k, cap) =>
  els.map((e) => {
    const o = { ...e, at: scaleT(e.at, k, cap), until: scaleT(e.until, k, cap) };
    if (e.at === undefined) delete o.at;
    if (e.until === undefined) delete o.until;
    for (const key of ["items", "highlights"])
      if (Array.isArray(e[key])) o[key] = e[key].map((x) => (x && typeof x.at === "number" ? { ...x, at: scaleT(x.at, k, cap) } : x));
    return o;
  });
const buildProps = (audio, voiceNote) => {
  let from = 0;
  const sections = list.map((s, i) => {
    const a = audio[i];
    const est = s.vo.trim() ? estS(s) : 0;
    // with real audio the section is as long as the read; without it, the planned length
    const dur = a ? a.duration_s + TAIL_S : Math.max(s.duration_s, est ? est + TAIL_S : 0);
    const frames = Math.max(FPS, Math.ceil(dur * FPS));
    const k = a && est > 0 ? a.duration_s / est : 1;
    const elements = k === 1 ? s.elements : retime(s.elements, k, Math.max(0, dur - 0.1));
    // vo + vo_frames drive the burned-in captions (char-weighted timing; Gemini TTS gives no word timings)
    const voFrames = a ? Math.round(a.duration_s * FPS) : est ? Math.round(est * FPS) : 0;
    const o = { id: s.id, pass: s.pass, from, frames, audio: a ? a.rel : null, elements, vo: s.vo.trim(), vo_frames: Math.min(frames, voFrames), retime: Math.round(k * 1000) / 1000 };
    from += frames;
    return o;
  });
  return {
    width, height, durationInFrames: from, title: label, sections, synthetic: !!scenes.synthetic_data,
    disclosure: { label: scenes.disclosure.label, model_label: scenes.disclosure.model_label, voice_note: voiceNote },
  };
};

// ---------- dry run: no network, no ffmpeg, no render ----------
if (DRY) {
  const props = buildProps(list.map(() => null), voiced.length ? "Narration: AI voice (Gemini TTS, planned)" : undefined);
  writeJson(path.join(rdir, "props.json"), props);
  const total = props.durationInFrames / FPS;
  const ram = freeRamGb();
  const plan = {
    mode: "dry-run", ep, clip: clipN, draft: DRAFT, size: `${width}x${height}`, sections: list.length, tts_calls: voiced.length,
    total_seconds_planned: +total.toFixed(2), frames: props.durationInFrames, free_ram_gb: +ram.toFixed(2),
    render_would_be_gated: ram < MIN_FREE_RAM_GB, output: path.join("renders", outName, "master.mp4"),
    remotion: ["render", "src/channelIndex.ts", "ChannelEpisode", "<out>", "--concurrency=1", "--x264-preset=veryfast", ...(DRAFT ? ["--scale=0.5"] : [])],
  };
  writeJson(path.join(rdir, "plan.json"), plan);
  log(`scenes valid: ${list.length} section(s), ${voiced.length} TTS call(s) (cap ${MAX_TTS_CALLS})`);
  for (const s of props.sections) log(`  ${s.id.padEnd(12)} ${s.pass.padEnd(6)} ${(s.frames / FPS).toFixed(1)}s  elements: ${s.elements.map((e) => e.kind).join(", ") || "-"}`);
  log(`planned length ${total.toFixed(1)}s at ${width}x${height}${DRAFT ? " (draft scale 0.5)" : ""} | free RAM ${ram.toFixed(2)} GB (render needs >= ${MIN_FREE_RAM_GB}${plan.render_would_be_gated ? ": WOULD EXIT 5" : ""})`);
  log(`wrote ${path.join(rdir, "props.json")} and plan.json. No TTS, no render.`);
  process.exit(0);
}

// ---------- voiceover: Gemini TTS via the ai-baby-reels adapter, SAPI fallback ----------
const { synth, pickProvider } = await import(pathToFileURL(path.join(BABY, "vendors", "tts.mjs")).href);
const { toMp3, probe } = await import(pathToFileURL(path.join(BABY, "lib", "media.mjs")).href);
const provider = pickProvider(SPEAKER);
if (voiced.length && provider !== "gemini-tts")
  die(2, `${SPEAKER} would be spoken by "${provider}", not the free gemini-tts. Refusing: this venture spends $0.`);

function sapi(text, outMp3) {
  const txt = `${outMp3}.txt`, wav = `${outMp3}.wav`;
  fs.writeFileSync(txt, text, "utf8");
  const ps = "Add-Type -AssemblyName System.Speech; $s=New-Object System.Speech.Synthesis.SpeechSynthesizer; " +
    `$s.SetOutputToWaveFile('${wav.replace(/\\/g, "/")}'); $s.Speak([IO.File]::ReadAllText('${txt.replace(/\\/g, "/")}')); $s.Dispose()`;
  const r = spawnSync("powershell", ["-NoProfile", "-NonInteractive", "-Command", ps], { encoding: "utf8", windowsHide: true });
  try { fs.unlinkSync(txt); } catch {}
  if (r.status !== 0 || !fs.existsSync(wav)) throw new Error(`SAPI failed: ${(r.stderr || "").slice(0, 200)}`);
  toMp3(wav, outMp3);
  try { fs.unlinkSync(wav); } catch {}
}

const audioDir = path.join(rdir, "audio");
fs.mkdirSync(audioDir, { recursive: true });
const manifestPath = path.join(audioDir, "manifest.json");
const manifest = fs.existsSync(manifestPath) ? readJson(manifestPath) : {};
const masterManifestPath = path.join(masterDir, "audio", "manifest.json");
const masterManifest = clipN && fs.existsSync(masterManifestPath) ? readJson(masterManifestPath) : {};
const audio = [];
let ttsCalls = 0;
const noVoice = []; // sections Gemini could not voice this run (no SAPI without --sapi-ok)
for (const [i, s] of list.entries()) {
  if (!s.vo.trim()) { audio.push(null); continue; }
  const key = `${String(i + 1).padStart(2, "0")}-${s.id}`;
  const rel = `audio/${key}.mp3`, out = path.join(rdir, rel), h = hashOf(s);
  const cached = manifest[key];
  if (cached && cached.hash === h && cached.provider !== "sapi" && fs.existsSync(out)) { log(`${key}: cached (${cached.provider})`); audio.push({ ...cached, rel }); continue; }
  // a clip re-uses the master's audio for an identical line instead of spending another TTS call
  const mk = Object.keys(masterManifest).find((k) => masterManifest[k].hash === h && masterManifest[k].provider !== "sapi" && fs.existsSync(path.join(masterDir, "audio", `${k}.mp3`)));
  if (mk) {
    fs.copyFileSync(path.join(masterDir, "audio", `${mk}.mp3`), out);
    manifest[key] = { ...masterManifest[mk], hash: h }; audio.push({ ...manifest[key], rel }); log(`${key}: reused master audio ${mk}`); continue;
  }
  let rec;
  try {
    ttsCalls++;
    const r = await synth({ speaker: SPEAKER, text: s.vo.trim(), outPath: out, settings: { talk: "host" } });
    rec = { hash: h, provider: "gemini-tts", model: r.model, duration_s: r.duration_s };
    log(`${key}: gemini-tts ${r.model} ${r.duration_s.toFixed(1)}s`);
  } catch (e) {
    // 2026-11-07: the robotic SAPI voice defeats "like real people talk", and a long-form with it wastes
    // ~55 min of render. Default: keep voicing the other sections (cached), then stop before rendering.
    if (!flag("--sapi-ok")) {
      log(`${key}: Gemini TTS failed (${String(e.message).slice(0, 120)}). No SAPI fallback without --sapi-ok.`);
      noVoice.push(key);
      audio.push(null);
      continue;
    }
    log(`${key}: Gemini TTS failed (${String(e.message).slice(0, 120)}). Falling back to Windows SAPI voice (--sapi-ok).`);
    try {
      sapi(s.vo.trim(), out);
      rec = { hash: h, provider: "sapi", model: "windows-sapi", duration_s: probe(out).duration_s };
      log(`${key}: sapi ${rec.duration_s.toFixed(1)}s`);
    } catch (e2) { die(1, `${key}: SAPI fallback also failed: ${e2.message}`); }
  }
  manifest[key] = rec;
  audio.push({ ...rec, rel });
  writeJson(manifestPath, manifest);
}
writeJson(manifestPath, manifest);
if (noVoice.length)
  die(1, `${noVoice.length} section(s) have no Gemini voice yet (${noVoice.join(", ")}): free TTS quota is likely out. ` +
    `The other ${voiced.length - noVoice.length} are cached. Re-run after the daily reset; --sapi-ok renders with the robotic fallback.`);

const used = audio.filter(Boolean);
const nSapi = used.filter((a) => a.provider === "sapi").length;
const voiceNote = !used.length ? undefined
  : nSapi === 0 ? "Narration: AI voice (Gemini TTS)"
  : nSapi === used.length ? "Narration: AI voice (Windows SAPI fallback, not Gemini)"
  : `Narration: AI voice (Gemini TTS; ${nSapi} of ${used.length} sections Windows SAPI fallback)`;
const props = buildProps(audio, voiceNote);
writeJson(path.join(rdir, "props.json"), props);
log(`props written: ${(props.durationInFrames / FPS).toFixed(1)}s, ${ttsCalls} new TTS call(s)${voiceNote ? ` | ${voiceNote}` : ""}`);
// --voice-only: spend the free TTS quota now and render later (e.g. while the disk or RAM floor blocks a
// render). Audio and props are cached; the same command without the flag renders with no new TTS.
if (flag("--voice-only")) {
  const k = props.sections.filter((s) => s.audio).map((s) => `${s.id} x${s.retime}`).join(", ");
  log(`voice-only: done, no render. retime per section: ${k}`);
  process.exit(0);
}

// ---------- RAM gate, then Remotion at concurrency 1 ----------
const ram = freeRamGb();
if (ram < MIN_FREE_RAM_GB) {
  console.error(`RAM GATE: ${ram.toFixed(2)} GB free < ${MIN_FREE_RAM_GB} GB. Audio and props are built and cached; re-run the same command when RAM is free (no TTS is re-spent).`);
  process.exit(5);
}
const outFile = path.join(rdir, SMOKE ? "master.smoke.mp4" : "master.mp4");
const remotionBin = path.join(REELS_DIR, "node_modules", ".bin", process.platform === "win32" ? "remotion.cmd" : "remotion");
const rargs = ["render", "src/channelIndex.ts", "ChannelEpisode", `"${outFile}"`, `--props="${path.join(rdir, "props.json")}"`, `--public-dir="${rdir}"`, "--concurrency=1", "--x264-preset=veryfast", "--log=warn"];
if (DRAFT || SMOKE) rargs.push("--scale=0.5");
if (SMOKE) rargs.push(`--frames=0-${Math.min(props.durationInFrames, 2 * FPS) - 1}`);
log(`rendering ${SMOKE ? "SMOKE (2 s) " : ""}${DRAFT ? "draft " : ""}${width}x${height} with Remotion (concurrency 1) ...`);
const t0 = Date.now();
const r = spawnSync(`"${remotionBin}"`, rargs, { cwd: REELS_DIR, stdio: "inherit", shell: true });
if (r.status !== 0 || !fs.existsSync(outFile)) die(1, `remotion render failed (exit ${r.status})`);
const pr = probe(outFile);
writeJson(path.join(rdir, SMOKE ? "render.smoke.json" : "render.json"), {
  ep, clip: clipN, draft: DRAFT, smoke: SMOKE, output: outFile, probe: pr, tts_calls_this_run: ttsCalls, voice_note: voiceNote ?? null,
  free_ram_gb_at_start: +ram.toFixed(2), render_seconds: Math.round((Date.now() - t0) / 1000), at: new Date().toISOString(), cost_usd: 0,
});
log(`done: ${outFile} ${pr.width}x${pr.height} ${pr.duration_s.toFixed(1)}s in ${Math.round((Date.now() - t0) / 1000)}s`);
