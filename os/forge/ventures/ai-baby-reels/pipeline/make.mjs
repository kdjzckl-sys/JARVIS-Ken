#!/usr/bin/env node
// Nap Time Network: one ReelSpec JSON -> finished 1080x1920 MP4 in renders/<id>/ (contracts/queue.md).
//
//   node pipeline/make.mjs <spec.json> [--dry-run] [--free] [--no-render] [--no-spec-update] [--draft] [--clip=N:A-B]
//
//   --dry-run         print the plan + estimated cost; NO network, NO paid call, nothing written
//   --free            never call a paid video vendor (hero beats become Ken-Burns stills)
//   --no-render       build assets (stills, audio, captions, props.json) but stop before Remotion
//   --no-spec-update  do not advance status / fill render fields in the spec file
//   --draft           review-quality render: Remotion --scale=0.5 (half-size frames), lighter encode. Never marks the spec "rendered"
//                     (the spec goes back to "gated"; a draft is for Kenneth's eyes, not for posting)
//   --clip=N:A-B      render only beats A..B of the spec as a 1080x1920 vertical cut to renders/<spec-id>-clip<N>/master.mp4.
//                     Stills/audio are read from and cached in the SOURCE spec's renders/<spec-id>/ (shared cache), so the long-form
//                     later reuses them. A 16:9 source works: the 1024x1024 stills are fitted into the 9:16 frame over a blurred backdrop.
//                     Never touches the source spec's status. Hook text comes from longform/clips.json (key "<spec-id>#N") if present.
//   (16:9 long-form specs render at 1920x1080 on their own; no flag needed)
//
// Exit: 0 ok | 2 invalid spec or gate fail | 4 spend guard refused | 5 RAM gate (assets built, render skipped) | 1 failed
import fs from "node:fs";
import path from "node:path";
import { spawnSync } from "node:child_process";
import {
  ROOT, REELS_DIR, readJson, writeJsonAtomic, sha256File, etNow, freeRamGb, visualPrompt, TALK_VERSION,
} from "./lib/common.mjs";
import { dialogRuns, splitPoints, cutSegments } from "./lib/dialog.mjs";
import { validate } from "./lib/schema.mjs";
import { precheck, reelUsd, readSpend, totalUsd, CAP_TOTAL_USD, CAP_REEL_USD, guardedSpend } from "./lib/spend.mjs";
import { ffmpeg, probe } from "./lib/media.mjs";
import { makeStill } from "./stills.mjs";
import { synth, synthDialog, pickProvider, estimateTtsUsd, loadVoices } from "./vendors/tts.mjs";
import { vendorOrder, markVendor } from "./vendors/video.mjs";

const FPS = 30;
const MIN_FREE_RAM_GB = 1.5;
const args = process.argv.slice(2);
const flag = (n) => args.includes(n);
const specArg = args.find((a) => !a.startsWith("--"));
const DRY = flag("--dry-run");
// --voice-only: voice every line (dialog runs + singles), cache it, and stop before stills and render, so
// the free TTS quota can be spent while a disk/RAM floor blocks rendering. Never touches the spec status.
const VOICE_ONLY = flag("--voice-only");
if (!specArg) { console.error("usage: node pipeline/make.mjs <spec.json> [--dry-run] [--free] [--no-render] [--no-spec-update] [--draft] [--clip=N:A-B]"); process.exit(2); }

const DRAFT = flag("--draft");
const clipArg = args.find((a) => a.startsWith("--clip"));
let CLIP = null;
if (clipArg !== undefined) {
  const m = /^--clip=([0-9]{1,2}):([0-9]{1,3})-([0-9]{1,3})$/.exec(clipArg);
  if (!m || +m[2] > +m[3]) { console.error("bad --clip: expected --clip=N:A-B with A <= B (beat numbers), e.g. --clip=1:41-46"); process.exit(2); }
  CLIP = { n: +m[1], a: +m[2], b: +m[3] };
}

const log = (m) => console.error(`[make] ${m}`);
const specPath = path.resolve(specArg);
const spec = readJson(specPath);
const schema = readJson(path.join(ROOT, "contracts", "reel-spec.schema.json"));

// ---------- 1. contract validation + deterministic gate (no LLM) ----------
const errs = validate(schema, spec);
if (errs.length) {
  console.error(`SCHEMA INVALID (${errs.length}):\n  ` + errs.slice(0, 15).join("\n  "));
  process.exit(2);
}

const BANNED = ["kids", "for kids", "nursery", "baby song", "toddler songs", "cocomelon", "real baby", "newborn", "hurt", "crying", "danger", "rescue", "drown", "falls off", "bath", "naked", "beer", "wine", "vodka", "gun"];
for (const lane of fs.existsSync(path.join(ROOT, "build")) ? fs.readdirSync(path.join(ROOT, "build")) : []) {
  try { BANNED.push(...fs.readFileSync(path.join(ROOT, "build", lane, "banned.txt"), "utf8").split(/\r?\n/).map((s) => s.trim().toLowerCase()).filter((s) => s && !s.startsWith("#"))); } catch {}
}
const bannedRe = new RegExp(`(^|[^a-z0-9])(${[...new Set(BANNED)].map((b) => b.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")).join("|")})([^a-z0-9]|$)`, "i");

function gate() {
  const fails = [];
  const shorts = spec.aspect === "9:16";
  const hookWords = spec.hook.text.trim().split(/\s+/).length;
  if (hookWords > 8) fails.push(`hook has ${hookWords} words (max 8)`);
  const heroes = spec.beats.filter((b) => b.shot_type === "hero_clip").length;
  if (shorts && heroes > 2) fails.push(`${heroes} hero_clip beats (max 2 for shorts)`);
  const sum = spec.beats.reduce((a, b) => a + b.duration_s, 0);
  if (Math.abs(sum - spec.duration_target_s) > 0.15 * spec.duration_target_s) fails.push(`beats sum ${sum.toFixed(1)}s vs target ${spec.duration_target_s}s (> 15%)`);
  const speakers = new Set(spec.beats.map((b) => b.speaker).filter((s) => s !== "none"));
  for (const s of speakers) if (!spec.voice[s]) fails.push(`speaker "${s}" has no voice entry`);
  const texts = [spec.title, spec.hook.text, spec.description, ...spec.hashtags, ...spec.beats.flatMap((b) => [b.dialog, b.onscreen_text || ""])];
  for (const t of texts) { const m = bannedRe.exec(t || ""); if (m) fails.push(`banned term "${m[2]}" in: ${String(t).slice(0, 60)}`); }
  if (!/ai-generated/i.test(spec.description.split("\n")[0])) fails.push("description first line must state AI-generated");
  return fails;
}
const gateFails = gate();
if (gateFails.length) { console.error("GATE FAIL:\n  " + gateFails.join("\n  ")); process.exit(2); }
if (!["gated", "rendering", "failed"].includes(spec.status) && !(DRY && spec.status === "scripted")) {
  console.error(`status is "${spec.status}": the pipeline renders only gated specs (contracts/queue.md section 3)`);
  process.exit(2);
}

// ---------- 2. plan ----------
const id = spec.id;
const rdir = path.join(ROOT, "renders", id); // asset cache + Remotion public dir (shared by a long-form and its clips)
const odir = CLIP ? path.join(ROOT, "renders", `${id}-clip${CLIP.n}`) : rdir; // props, captions, master
const selBeats = CLIP ? spec.beats.filter((b) => b.n >= CLIP.a && b.n <= CLIP.b) : spec.beats;
if (CLIP && selBeats.length !== CLIP.b - CLIP.a + 1) {
  console.error(`--clip=${CLIP.n}:${CLIP.a}-${CLIP.b}: ${selBeats.length} beats found in that range, need ${CLIP.b - CLIP.a + 1} (spec beats run ${spec.beats[0]?.n}-${spec.beats.at(-1)?.n})`);
  process.exit(2);
}
const clipHook = (() => { if (!CLIP) return null; try { return readJson(path.join(ROOT, "longform", "clips.json"))[`${id}#${CLIP.n}`]?.hook || null; } catch { return null; } })();
const OUT_W = CLIP || spec.aspect === "9:16" ? 1080 : 1920;
const OUT_H = CLIP || spec.aspect === "9:16" ? 1920 : 1080;
const voices = loadVoices();
const hasVoices = !!voices;
const forceFree = flag("--free");
const vendors = forceFree ? [] : vendorOrder().filter((v) => v.configured().ok);
const vendor = vendors[0] || null;

const plan = selBeats.map((b) => {
  const provider = b.speaker !== "none" && b.dialog ? pickProvider(b.speaker, voices) : null;
  const isHero = b.shot_type === "hero_clip";
  const useVendor = isHero && vendor;
  const nativeVoice = useVendor && vendor.audio === "native";
  const durS = Math.max(b.duration_s, 1);
  return {
    n: b.n,
    shot: b.shot_type,
    visual: b.shot_type === "title_card" ? "card" : useVendor ? `clip:${vendor.id}` : isHero ? "kenburns-fallback" : "kenburns-still",
    voice: nativeVoice ? "native(vendor)" : provider ? `${provider}` : b.dialog ? "NO-VOICE" : "-",
    est_usd: +((useVendor ? vendor.estimateUsd(durS) : 0) + (nativeVoice || !provider ? 0 : estimateTtsUsd(provider, b.dialog))).toFixed(3),
  };
});
const estUsd = +plan.reduce((a, p) => a + p.est_usd, 0).toFixed(3);
const already = reelUsd(id);
const spent = totalUsd();

console.log(`REEL ${id} | ${spec.series} | ${spec.aspect} | target ${spec.duration_target_s}s | status ${spec.status}`);
console.log(`mode: ${CLIP ? `CLIP ${CLIP.n} = beats ${CLIP.a}-${CLIP.b} (${selBeats.length} beats, ${selBeats.reduce((a, b) => a + b.duration_s, 0).toFixed(1)}s planned)` : "full spec"} at ${OUT_W}x${OUT_H} | ${DRAFT ? "DRAFT (--scale=0.5, spec never marked rendered)" : "full quality"} | AI tag on screen: yes`);
console.log(`output: renders/${path.basename(odir)}/master.mp4 | asset cache: renders/${id}/${clipHook ? ` | clip hook: "${clipHook}"` : ""}`);
console.log(`schema: valid | gate: pass | voices.json: ${hasVoices ? "present" : "MISSING (run pipeline/voices.mjs)"} | video vendor: ${vendor ? vendor.id : "none (free Ken-Burns fallback)"}`);
console.table(plan);
console.log(`estimated cost this run: $${estUsd.toFixed(2)} | already on this reel: $${already.toFixed(2)} (cap $${CAP_REEL_USD.toFixed(2)}/reel) | launch-week total: $${spent.toFixed(2)} of $${CAP_TOTAL_USD} (cap)`);
console.log(`free RAM now: ${freeRamGb().toFixed(2)} GB (render needs >= ${MIN_FREE_RAM_GB})`);

try { precheck(id, estUsd); console.log("spend guard: OK"); } catch (e) { console.error(e.message); process.exit(4); }
if (!hasVoices && plan.some((p) => p.voice === "NO-VOICE")) { console.error("no voices: run node pipeline/voices.mjs"); process.exit(2); }
if (DRY) { console.log("DRY RUN: no paid calls, nothing written."); process.exit(0); }

// ---------- 3. build assets ----------
const updateSpec = !CLIP && !VOICE_ONLY && !flag("--no-spec-update") && specPath.startsWith(path.join(ROOT, "scripts"));
const setStatus = (status, note) => {
  if (!updateSpec) return;
  const s = readJson(specPath);
  s.status = status;
  s.status_history.push({ status, at: etNow(), by: "pipeline", ...(note ? { note: note.slice(0, 290) } : {}) });
  s.updated_at = etNow();
  writeJsonAtomic(specPath, s);
};
const renderMeta = (() => { try { return readJson(path.join(odir, "render.json")); } catch { return { attempts: 0 }; } })();

fs.mkdirSync(path.join(rdir, "clips"), { recursive: true });
fs.mkdirSync(path.join(rdir, "audio"), { recursive: true });
fs.mkdirSync(odir, { recursive: true });
setStatus("rendering", `attempt ${renderMeta.attempts + 1}`);

const keyOf = (...p) => Buffer.from(p.join("|")).toString("base64").slice(0, 80) + p.join("|").length;
const readKey = (f) => { try { return fs.readFileSync(f + ".key", "utf8"); } catch { return null; } };
const writeKey = (f, k) => fs.writeFileSync(f + ".key", k);

const generators = new Set();
const spendIds = [];
const beatOut = [];
let deadVendors = new Set();

// "Like real people talk" (Kenneth 2026-11-07): every line gets the sitcom talk direction, and runs of
// lines between two characters are voiced as ONE exchange, then cut back per beat (lib/dialog.mjs).
const talkSettings = (sp) => ({ ...(spec.voice?.[sp] || {}), talk: "sitcom" });
const runKey = new Map(); // beat n -> cache key of its dialog-run segment
const runLast = new Set(); // last beat n of each voiced run (it ends tight, so it gets the end gap)

try {
  {
    const needsTts = (b) => b.speaker !== "none" && !!b.dialog && !(b.shot_type === "hero_clip" && vendor && vendor.audio === "native");
    // the narrator breaks runs: a scene-setting line is not part of the characters' exchange
    for (const run of dialogRuns(selBeats, (b) => needsTts(b) && b.speaker !== "narrator")) {
      if (run.length < 2 || run.some((b) => pickProvider(b.speaker, voices) !== "gemini-tts")) continue;
      const span = `beats ${run[0].n}-${run.at(-1).n}`;
      const turns = run.map((b) => ({ speaker: b.speaker, text: b.dialog.trim() }));
      const ks = run.map((_, i) => keyOf("dialog", TALK_VERSION, JSON.stringify(turns), i, voices?.active_provider));
      const files = run.map((b) => path.join(rdir, "audio", `${b.n}.mp3`));
      if (files.every((f, i) => fs.existsSync(f) && readKey(f)?.split("\n")[0] === ks[i])) {
        run.forEach((b, i) => runKey.set(b.n, ks[i])); runLast.add(run.at(-1).n); log(`${span}: dialog cached`); continue;
      }
      const whole = path.join(rdir, "audio", `run-${run[0].n}-${run.at(-1).n}.mp3`);
      try {
        const t = await guardedSpend({ reelId: id, vendor: "tts", model: "tts-dialog", purpose: "tts", estUsd: 0 },
          () => synthDialog({ turns, outPath: whole, scene: "sitcom" }));
        const cuts = splitPoints(whole, turns.map((x) => x.text));
        if (!cuts) { log(`${span}: the dialog cut did not look like ${run.length} turns; voicing them one by one`); continue; }
        cutSegments(whole, cuts, files);
        const gen = `${t.provider}:${t.model}:dialog`;
        files.forEach((f, i) => writeKey(f, ks[i] + "\n" + JSON.stringify({ gen, words: null, run: [run[0].n, run.at(-1).n] })));
        run.forEach((b, i) => runKey.set(b.n, ks[i])); runLast.add(run.at(-1).n);
        log(`${span}: dialog ${t.duration_s.toFixed(1)}s, ${run.length} turns in one call`);
      } catch (e) {
        if (/SPEND GUARD/.test(e.message)) throw e;
        log(`${span}: dialog failed (${String(e.message).slice(0, 120)}); voicing them one by one`);
      }
    }
  }

  for (const b of selBeats) {
    const o = { b, kind: "still", src: null, audio: null, audioDur: 0, words: null, clipAudio: false, generator: null };
    const chars = b.characters_in_shot;
    const vprompt = visualPrompt(chars, b.shot_prompt, spec.aspect);

    // --- voice (skipped when a native-voice clip will carry the line) ---
    let heroDone = false;
    const wantHero = b.shot_type === "hero_clip" && vendor && !deadVendors.has(vendor.id);
    const speaks = b.speaker !== "none" && b.dialog;
    const needTtsFirst = speaks && !(wantHero && vendor.audio === "native");
    if (needTtsFirst) {
      const f = path.join(rdir, "audio", `${b.n}.mp3`);
      const k = runKey.get(b.n) || keyOf(b.speaker, b.dialog, JSON.stringify(spec.voice[b.speaker]), voices?.active_provider, TALK_VERSION);
      if (fs.existsSync(f) && readKey(f)?.split("\n")[0] === k) {
        const meta = (() => { try { return JSON.parse(readKey(f).split("\n")[1]); } catch { return {}; } })();
        o.audio = f; o.audioDur = probe(f).duration_s; o.words = meta.words || null;
        generators.add(meta.gen || "tts:cached");
        log(`beat ${b.n}: audio cached`);
      } else {
        const t = await guardedSpend(
          { reelId: id, vendor: "elevenlabs", model: "tts", purpose: "tts", estUsd: estimateTtsUsd(pickProvider(b.speaker, voices), b.dialog) },
          () => synth({ speaker: b.speaker, text: b.dialog, settings: talkSettings(b.speaker), outPath: f }),
        );
        o.audio = f; o.audioDur = t.duration_s; o.words = t.words;
        const gen = `${t.provider}:${t.model}`;
        generators.add(gen);
        writeKey(f, k + "\n" + JSON.stringify({ gen, words: t.words }));
        log(`beat ${b.n}: ${t.provider} ${t.duration_s.toFixed(2)}s`);
      }
    }

    if (VOICE_ONLY) { beatOut.push(o); continue; }

    // --- visual ---
    if (b.shot_type === "title_card") {
      o.kind = "card";
    } else {
      const anchor = chars[0] ? path.join(ROOT, "characters", chars[0], "anchor.png") : null;
      if (wantHero) {
        const f = path.join(rdir, "clips", `${b.n}.mp4`);
        const k = keyOf(vendor.id, vprompt, b.dialog, o.audio ? sha256File(o.audio) : "native");
        if (fs.existsSync(f) && readKey(f) === k) {
          o.kind = "clip"; o.src = `clips/${b.n}.mp4`; o.clipAudio = vendor.audio === "native"; o.generator = vendor.id; heroDone = true;
          generators.add(vendor.id); log(`beat ${b.n}: hero clip cached`);
        } else {
          try {
            const durS = Math.min(12, Math.max(b.duration_s, o.audioDur + 0.3));
            const r = await guardedSpend(
              { reelId: id, vendor: vendor.id.split("/")[0], model: vendor.model, purpose: "hero_clip", estUsd: vendor.estimateUsd(durS) },
              () => vendor.generate({ reelId: id, n: b.n, prompt: vprompt, dialog: b.dialog, imagePath: anchor && fs.existsSync(anchor) ? anchor : null, audioPath: o.audio, durS, outPath: f }),
            );
            if (r.request_id) spendIds.push(r.request_id);
            writeKey(f, k);
            o.kind = "clip"; o.src = `clips/${b.n}.mp4`; o.clipAudio = vendor.audio === "native"; o.generator = vendor.id; heroDone = true;
            generators.add(vendor.id);
            if (vendor.audio === "native") { o.audioDur = probe(f).duration_s; }
          } catch (e) {
            if (/SPEND GUARD/.test(e.message)) throw e;
            log(`beat ${b.n}: hero clip failed (${e.message.slice(0, 120)}); falling back to Ken-Burns still`);
            if (e.noBilling) { deadVendors.add(vendor.id); markVendor(vendor.id, true, "no billing: Gemini free tier limit 0 for this model"); }
            if (!o.audio && speaks) {
              // native vendor failed before TTS was made: make the TTS line now
              const f2 = path.join(rdir, "audio", `${b.n}.mp3`);
              const t = await guardedSpend({ reelId: id, vendor: "elevenlabs", model: "tts", purpose: "tts", estUsd: estimateTtsUsd(pickProvider(b.speaker, voices), b.dialog) },
                () => synth({ speaker: b.speaker, text: b.dialog, settings: talkSettings(b.speaker), outPath: f2 }));
              o.audio = f2; o.audioDur = t.duration_s; o.words = t.words;
              generators.add(`${t.provider}:${t.model}`);
            }
          }
        }
      } else if (b.shot_type === "hero_clip" && speaks && !o.audio) {
        // no vendor at all: voice still needed
        const f2 = path.join(rdir, "audio", `${b.n}.mp3`);
        const t = await guardedSpend({ reelId: id, vendor: "tts", model: "tts", purpose: "tts", estUsd: estimateTtsUsd(pickProvider(b.speaker, voices), b.dialog) },
          () => synth({ speaker: b.speaker, text: b.dialog, settings: talkSettings(b.speaker), outPath: f2 }));
        o.audio = f2; o.audioDur = t.duration_s; o.words = t.words;
        generators.add(`${t.provider}:${t.model}`);
      }
      if (!heroDone) {
        const f = path.join(rdir, "clips", `${b.n}.png`);
        const k = keyOf("flux", vprompt);
        if (!(fs.existsSync(f) && readKey(f) === k)) {
          await makeStill(vprompt, f, log);
          writeKey(f, k);
          log(`beat ${b.n}: still ok`);
        } else log(`beat ${b.n}: still cached`);
        o.kind = "still"; o.src = `clips/${b.n}.png`; o.generator = "flux-1-schnell(kenburns)";
        generators.add("cloudflare:flux-1-schnell");
      }
    }
    beatOut.push(o);
  }

  if (VOICE_ONLY) {
    const spoken = beatOut.filter((o) => o.audio);
    const secs = spoken.reduce((a, o) => a + o.audioDur, 0);
    log(`voice-only: ${spoken.length} line(s) voiced, ${runKey.size} of them from ${runLast.size} dialog run(s), ${secs.toFixed(1)}s of speech. No stills, no render.`);
    process.exit(0);
  }

  // ---------- 4. timeline, captions, props ----------
  const TAIL = 0.25;
  let cursor = 0;
  const beats = [], voice = [], lines = [];
  const mwl = spec.captions.max_words_per_line;
  // A spoken still beat lasts as long as its line plus a natural gap, not its planned duration_s: padding
  // every line to the plan was the dead air between lines. A run segment already holds the pause before
  // the next turn, so only a line that ends tight (alone, or last in its run) gets END_GAP.
  const END_GAP = 0.35, MIN_SPOKEN_S = 1.2;
  for (const o of beatOut) {
    const { b } = o;
    const spokenStill = o.audio && o.kind !== "clip" && !o.clipAudio;
    const durS = spokenStill
      ? Math.max(MIN_SPOKEN_S, o.audioDur + (runKey.has(b.n) && !runLast.has(b.n) ? 0.02 : END_GAP))
      : Math.max(b.duration_s, o.audioDur ? o.audioDur + TAIL : 0);
    const from = Math.round(cursor * FPS);
    const frames = Math.max(1, Math.round(durS * FPS));
    beats.push({ kind: o.kind, src: o.src, from, frames, camera: b.camera, topText: b.onscreen_text || (CLIP ? (b.n === CLIP.a ? clipHook : null) : b.n === 1 ? spec.hook.text : null), clipAudio: o.clipAudio });
    if (o.audio) voice.push({ src: `audio/${b.n}.mp3`, from });
    if (o.clipAudio) { /* clip carries its own voice */ }
    if (b.dialog && b.speaker !== "none") {
      const words = b.dialog.trim().split(/\s+/);
      let timed;
      const dur = o.audioDur || durS;
      if (o.words && o.words.length === words.length) timed = o.words.map((w, i) => ({ w: words[i], from: w.start, to: w.end }));
      else { // proportional by character weight across the trimmed speech
        const wts = words.map((w) => w.length + 1);
        const tot = wts.reduce((a, c) => a + c, 0);
        let t = 0.04;
        timed = words.map((w, i) => { const d = (wts[i] / tot) * Math.max(0.2, dur - 0.08); const r = { w, from: t, to: t + d }; t += d; return r; });
      }
      for (let i = 0; i < timed.length; i += mwl) {
        const grp = timed.slice(i, i + mwl);
        lines.push({
          from: Math.round((cursor + grp[0].from) * FPS),
          to: Math.round((cursor + grp[grp.length - 1].to) * FPS),
          words: grp.map((x) => ({ w: x.w, from: Math.round((cursor + x.from) * FPS), to: Math.round((cursor + x.to) * FPS) })),
        });
      }
    }
    cursor += durS;
  }
  // hold each caption line until the next one starts (min 4 frames), never past the final frame
  const total = Math.round(cursor * FPS);
  lines.forEach((l, i) => { const nxt = lines[i + 1]?.from ?? total; l.to = Math.min(Math.max(l.to + 4, l.from + 4), nxt, total); if (l.to <= l.from) l.to = l.from + 1; });

  let music = null;
  if (spec.music.mode === "onbox_bed" && spec.music.track) {
    const src = path.join(REELS_DIR, "public", "audio", spec.music.track);
    if (fs.existsSync(src)) { fs.copyFileSync(src, path.join(rdir, "audio", "bed.mp3")); music = { src: "audio/bed.mp3", gainDb: spec.music.gain_db ?? -18 }; }
    else log(`music bed ${spec.music.track} not found: rendering without music`);
  }

  const props = { width: OUT_W, height: OUT_H, durationInFrames: total, beats, voice, captions: lines, captionPosition: spec.captions.position, music, aiTag: "AI-generated" };
  writeJsonAtomic(path.join(odir, "props.json"), props);
  const srtT = (f) => { const ms = Math.round((f / FPS) * 1000); const p = (n, l = 2) => String(n).padStart(l, "0"); return `${p(Math.floor(ms / 3600000))}:${p(Math.floor(ms / 60000) % 60)}:${p(Math.floor(ms / 1000) % 60)},${p(ms % 1000, 3)}`; };
  fs.writeFileSync(path.join(odir, "captions.srt"), lines.map((l, i) => `${i + 1}\n${srtT(l.from)} --> ${srtT(l.to)}\n${l.words.map((w) => w.w).join(" ")}\n`).join("\n"));
  log(`assets ready: ${beats.length} beats, ${(total / FPS).toFixed(1)}s, ${lines.length} caption lines`);

  if (flag("--no-render")) { setStatus("gated", "assets built; --no-render"); console.log("assets built; render skipped (--no-render)"); process.exit(0); }

  // ---------- 5. RAM gate + Remotion render ----------
  const ram = freeRamGb();
  if (ram < MIN_FREE_RAM_GB) {
    setStatus("gated", `render deferred: ${ram.toFixed(2)} GB free < ${MIN_FREE_RAM_GB}`);
    console.error(`RAM GATE: ${ram.toFixed(2)} GB free < ${MIN_FREE_RAM_GB} GB. Assets are built and cached; re-run the same command when RAM is free (nothing is regenerated or re-billed).`);
    process.exit(5);
  }
  const raw = path.join(odir, "raw.mp4");
  const remotionBin = path.join(REELS_DIR, "node_modules", ".bin", process.platform === "win32" ? "remotion.cmd" : "remotion");
  log(`rendering with Remotion (concurrency 1${DRAFT ? ", draft scale 0.5" : ""}) ...`);
  const t0 = Date.now();
  const r = spawnSync(`"${remotionBin}"`, ["render", "src/napIndex.ts", "NapReel", `"${raw}"`, `--props="${path.join(odir, "props.json")}"`, `--public-dir="${rdir}"`, "--concurrency=1", "--x264-preset=veryfast", "--log=warn", ...(DRAFT ? ["--scale=0.5", "--jpeg-quality=70"] : [])], { cwd: REELS_DIR, stdio: "inherit", shell: true });
  if (r.status !== 0 || !fs.existsSync(raw)) throw new Error(`remotion render failed (exit ${r.status})`);
  log(`remotion done in ${((Date.now() - t0) / 1000).toFixed(0)}s`);

  // master per contract: H.264 High, AAC 48k stereo, 30 fps, faststart, <=100MB
  const master = path.join(odir, "master.mp4");
  ffmpeg(["-i", raw, "-c:v", "libx264", "-profile:v", "high", "-pix_fmt", "yuv420p", "-r", "30", "-crf", DRAFT ? "26" : "20", "-preset", "veryfast", "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "160k", "-movflags", "+faststart", master]);
  fs.unlinkSync(raw);
  ffmpeg(["-ss", "0.8", "-i", master, "-frames:v", "1", "-q:v", "3", path.join(odir, "thumb.jpg")]);
  const pr = probe(master);
  const sha = sha256File(master);
  const cost = +reelUsd(id).toFixed(4);
  const gens = [...generators];
  const oname = path.basename(odir);
  const render = { master_path: `renders/${oname}/master.mp4`, thumb_path: `renders/${oname}/thumb.jpg`, duration_s: +pr.duration_s.toFixed(2), width: pr.width, height: pr.height, sha256: sha, rendered_at: etNow(), generators: gens };
  writeJsonAtomic(path.join(odir, "render.json"), { ...render, ...(DRAFT ? { draft: true, scale: 0.5 } : {}), ...(CLIP ? { clip: { source: id, n: CLIP.n, beats: [CLIP.a, CLIP.b] } } : {}), attempts: renderMeta.attempts + 1, cost_usd: cost, probe: pr, free_ram_gb_at_start: +ram.toFixed(2), render_seconds: Math.round((Date.now() - t0) / 1000), fallbacks: beatOut.filter((o) => o.b.shot_type === "hero_clip" && o.kind !== "clip").map((o) => o.b.n) });

  if (updateSpec) {
    const s = readJson(specPath);
    s.beats.forEach((bb) => { const o = beatOut.find((x) => x.b.n === bb.n); bb.generator = o.generator; bb.asset_path = o.src ? `renders/${id}/${o.src}` : null; });
    if (DRAFT) {
      // a half-scale draft is a review copy and must never look postable: the spec stays gated
      s.status = "gated";
      s.status_history.push({ status: "gated", at: etNow(), by: "pipeline", note: `draft review render ${pr.duration_s.toFixed(1)}s at ${pr.width}x${pr.height} (not a final master)` });
    } else {
      s.render = render;
      s.cost = { ...(s.cost || {}), usd: Math.min(3, cost), spend_request_ids: spendIds };
      s.status = "rendered";
      s.status_history.push({ status: "rendered", at: etNow(), by: "pipeline", note: `${pr.duration_s.toFixed(1)}s, $${cost.toFixed(2)}` });
    }
    s.updated_at = etNow();
    writeJsonAtomic(specPath, s);
  }
  console.log(JSON.stringify({ ok: true, draft: DRAFT, master: render.master_path, duration_s: render.duration_s, size_mb: +(pr.size / 1048576).toFixed(2), cost_usd: cost, generators: gens }, null, 2));
} catch (e) {
  // A free-tier quota stop is not a failed render: everything built so far is cached by hash, so re-running resumes where it stopped.
  // Exit 5 (deferred) keeps the attempt counter and the spec status untouched; exit 1 would burn the 3-strike budget in minutes.
  if (/gemini tts 429|RESOURCE_EXHAUSTED|still generation failed/i.test(e.message)) {
    setStatus("gated", `quota stop, resume on next run: ${e.message}`.slice(0, 280));
    console.error(`QUOTA STOP: ${e.message.slice(0, 200)}\nAssets built so far are cached by hash; re-run the same command after the free-tier daily quota resets (nothing is regenerated or re-billed).`);
    process.exit(5);
  }
  const attempts = (renderMeta.attempts || 0) + 1;
  try { writeJsonAtomic(path.join(odir, "render.json"), { ...renderMeta, attempts, last_error: e.message.slice(0, 300) }); } catch {}
  const refusal = /SPEND GUARD/.test(e.message);
  setStatus(!refusal && attempts >= 3 ? "failed" : "gated", `${refusal ? "spend guard" : "render error"}: ${e.message}`);
  console.error(`FAILED: ${e.message}`);
  process.exit(refusal ? 4 : 1);
}
