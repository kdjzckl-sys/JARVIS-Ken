// Free stills via the repo's Cloudflare FLUX.1-schnell path (jarvis-reels/stills.mjs, same creds + cache as still-cli.mjs).
// This module only wraps it: prompt -> file on disk. The credentials stay inside stills.mjs.
//   makeStill(prompt, outPath) -> { path, cached:false|true } | throws
// FLUX schnell is text-only (no reference image, no seed): "anchor" consistency comes from the verbatim
// look prompts, not from image conditioning. See README "Consistency".
import fs from "node:fs";
import path from "node:path";
import { pathToFileURL } from "node:url";
import { REELS_DIR } from "./lib/common.mjs";
import { ffmpeg } from "./lib/media.mjs";

let _gen = null;
async function gen() {
  if (!_gen) _gen = (await import(pathToFileURL(path.join(REELS_DIR, "stills.mjs")).href)).generateStill;
  return _gen;
}

/** Writes outPath (extension decides png/jpg). Cloudflare returns 1024x1024; converted if needed. */
export async function makeStill(prompt, outPath, log = () => {}) {
  const generateStill = await gen();
  let uri = null;
  for (let i = 0; i < 2 && !uri; i++) uri = await generateStill(prompt, log);
  const m = uri && /^data:image\/(jpeg|png|webp);base64,(.*)$/s.exec(uri);
  if (!m) throw new Error("still generation failed (no Cloudflare creds, quota, or refused prompt)");
  fs.mkdirSync(path.dirname(outPath), { recursive: true });
  const srcExt = m[1] === "jpeg" ? "jpg" : m[1];
  if (outPath.toLowerCase().endsWith("." + srcExt)) {
    fs.writeFileSync(outPath, Buffer.from(m[2], "base64"));
  } else {
    const tmp = `${outPath}.src.${srcExt}`;
    fs.writeFileSync(tmp, Buffer.from(m[2], "base64"));
    ffmpeg(["-i", tmp, outPath]);
    fs.unlinkSync(tmp);
  }
  return { path: outPath };
}
