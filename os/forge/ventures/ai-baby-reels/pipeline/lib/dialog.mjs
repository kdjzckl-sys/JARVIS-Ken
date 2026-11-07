// Dialog voicing: Kenneth 2026-11-07, "the reels should be like real people talk but its ai".
// Each line used to be voiced alone and padded to its planned beat length. Five L01 lines ran 33.3 s,
// against 15.1 s for the same five voiced as one exchange. So runs of consecutive spoken beats (at most
// 2 speakers, Gemini's multi-speaker limit) go out as ONE synthDialog call, and the result is cut back
// into one file per beat at the pauses between turns. If the cut does not look like the right number
// of turns, the caller voices those beats one by one instead (never a silent wrong cut).
import { spawnSync } from "node:child_process";
import { probe } from "./media.mjs";

export const MAX_TURNS = 8;

/** Group beats into runs: consecutive beats that need TTS, at most 2 distinct speakers, at most MAX_TURNS. */
export function dialogRuns(beats, needsTts) {
  const runs = [];
  let cur = [];
  const flush = () => { if (cur.length) runs.push(cur); cur = []; };
  for (const b of beats) {
    if (!needsTts(b)) { flush(); continue; }
    const sp = new Set([...cur.map((x) => x.speaker), b.speaker]);
    if (sp.size > 2 || cur.length >= MAX_TURNS) flush();
    cur.push(b);
  }
  flush();
  return runs;
}

/** Silences in a file, [{ start, end }], from ffmpeg silencedetect. */
export function silences(file, noiseDb = -38, minS = 0.1) {
  const r = spawnSync("ffmpeg", ["-hide_banner", "-nostats", "-i", file, "-af", `silencedetect=noise=${noiseDb}dB:d=${minS}`, "-f", "null", "-"], { encoding: "utf8" });
  const out = [];
  let s = null;
  for (const line of (r.stderr || "").split(/\r?\n/)) {
    const a = /silence_start: (-?[\d.]+)/.exec(line);
    if (a) s = Math.max(0, +a[1]);
    const b = /silence_end: ([\d.]+)/.exec(line);
    if (b && s !== null) { out.push({ start: s, end: +b[1] }); s = null; }
  }
  return out;
}

/**
 * Where to cut a dialog file into texts.length turns. Picks n-1 interior silences, in time order, by
 * dynamic programming: segment lengths should track each line's share of characters (log error), and
 * longer pauses are preferred (a turn change usually pauses longer than a comma does). Returns the cut
 * times (silence midpoints), or null when no choice looks like n turns.
 */
export function splitPoints(file, texts) {
  const n = texts.length;
  if (n < 2) return [];
  const total = probe(file).duration_s;
  const cand = silences(file).filter((x) => x.start > 0.12 && x.end < total - 0.12);
  const m = cand.length;
  if (m < n - 1) return null;
  const w = texts.map((t) => t.length + 8); // +8: every turn carries some pause and attack
  const W = w.reduce((a, c) => a + c, 0);
  const exp = w.map((x) => (x / W) * total);
  const mid = cand.map((x) => (x.start + x.end) / 2);
  const bonus = cand.map((x) => 0.6 * Math.min(1, x.end - x.start));
  // A turn with s sentences usually holds s-1 pauses inside it (checked on the 11-07 L01 sample: all 5
  // turns matched). Soft cost, because a comma can pause too and a quick reader can run sentences together.
  const pausesWanted = texts.map((t) => Math.max(0, (t.trim().match(/[.!?]+(\s|$)/g) || []).length - 1));
  const segCost = (len, i, pauses) => (len <= 0.3 ? Infinity : Math.log(len / exp[i]) ** 2 + 0.35 * Math.abs(pauses - pausesWanted[i]));
  // best[k][j]: cost with the k-th cut (0-based) at candidate j; candidates strictly between two cuts are pauses inside a turn
  const best = Array.from({ length: n - 1 }, () => new Array(m).fill(Infinity));
  const prev = Array.from({ length: n - 1 }, () => new Array(m).fill(-1));
  for (let j = 0; j < m; j++) best[0][j] = segCost(mid[j], 0, j) - bonus[j];
  for (let k = 1; k < n - 1; k++)
    for (let j = k; j < m; j++)
      for (let p = k - 1; p < j; p++) {
        const c = best[k - 1][p] + segCost(mid[j] - mid[p], k, j - p - 1) - bonus[j];
        if (c < best[k][j]) { best[k][j] = c; prev[k][j] = p; }
      }
  let end = -1, bestC = Infinity;
  for (let j = n - 2; j < m; j++) {
    const c = best[n - 2][j] + segCost(total - mid[j], n - 1, m - 1 - j);
    if (c < bestC) { bestC = c; end = j; }
  }
  if (end < 0 || !Number.isFinite(bestC)) return null;
  const idx = [];
  for (let k = n - 2, j = end; k >= 0; k--) { idx.unshift(j); j = prev[k][j]; }
  const cuts = idx.map((j) => mid[j]);
  const bounds = [0, ...cuts, total];
  for (let i = 0; i < n; i++) {
    const r = (bounds[i + 1] - bounds[i]) / exp[i];
    if (r < 0.4 || r > 2.5) return null; // speakers differ in pace, but not by this much: the cut is wrong
  }
  return cuts;
}

/** Cut file at `cuts` into outPaths (one per turn), 48 kHz stereo mp3 like the single-line files. */
export function cutSegments(file, cuts, outPaths) {
  const total = probe(file).duration_s;
  const bounds = [0, ...cuts, total];
  outPaths.forEach((out, i) => {
    const r = spawnSync("ffmpeg", ["-y", "-v", "error", "-i", file, "-ss", bounds[i].toFixed(3), "-to", bounds[i + 1].toFixed(3), "-ar", "48000", "-ac", "2", "-b:a", "128k", out], { encoding: "utf8" });
    if (r.status !== 0) throw new Error(`cut ${i + 1}/${outPaths.length}: ${(r.stderr || "").slice(0, 160)}`);
  });
}
