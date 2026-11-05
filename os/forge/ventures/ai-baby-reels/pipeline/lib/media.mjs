// ffmpeg / ffprobe helpers. Light processes only (no Remotion here).
import { spawnSync } from "node:child_process";
import fs from "node:fs";

function run(bin, args, opts = {}) {
  const r = spawnSync(bin, args, { encoding: "utf8", maxBuffer: 64 * 1024 * 1024, windowsHide: true, ...opts });
  if (r.error) throw new Error(`${bin} not runnable: ${r.error.message}`);
  return r;
}

export function ffmpeg(args) {
  const r = run("ffmpeg", ["-hide_banner", "-loglevel", "error", "-y", ...args]);
  if (r.status !== 0) throw new Error(`ffmpeg failed: ${(r.stderr || "").slice(-400)}`);
}

export function probe(file) {
  const r = run("ffprobe", ["-v", "error", "-print_format", "json", "-show_format", "-show_streams", file]);
  if (r.status !== 0) throw new Error(`ffprobe failed: ${(r.stderr || "").slice(-300)}`);
  const j = JSON.parse(r.stdout);
  const v = (j.streams || []).find((s) => s.codec_type === "video");
  const a = (j.streams || []).find((s) => s.codec_type === "audio");
  return {
    duration_s: Number(j.format?.duration) || 0,
    width: v?.width ?? null,
    height: v?.height ?? null,
    vcodec: v?.codec_name ?? null,
    vprofile: v?.profile ?? null,
    fps: v?.r_frame_rate ?? null,
    acodec: a?.codec_name ?? null,
    sample_rate: a ? Number(a.sample_rate) : null,
    channels: a?.channels ?? null,
    size: Number(j.format?.size) || 0,
  };
}

/** Raw 16-bit mono PCM (Gemini TTS L16) -> mp3. */
const SIL = "silenceremove=start_periods=1:start_threshold=-50dB:detection=peak";
/** Trim leading and trailing silence so caption timing can be derived from clip length. */
export const TRIM = `${SIL},areverse,${SIL},areverse`;
export function pcmToMp3(pcmBuf, rate, out, trim = true) {
  const tmp = `${out}.pcm`;
  fs.writeFileSync(tmp, pcmBuf);
  try {
    ffmpeg(["-f", "s16le", "-ar", String(rate), "-ac", "1", "-i", tmp, ...(trim ? ["-af", TRIM] : []), "-ar", "48000", "-ac", "2", "-b:a", "128k", out]);
  } finally {
    try { fs.unlinkSync(tmp); } catch {}
  }
}

/** Any audio buffer on disk -> 48k stereo mp3. */
export function toMp3(inFile, out, trim = true) {
  ffmpeg(["-i", inFile, ...(trim ? ["-af", TRIM] : []), "-ar", "48000", "-ac", "2", "-b:a", "128k", out]);
}
