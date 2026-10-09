#!/usr/bin/env node
/**
 * still-cli.mjs — one commercial-safe still from the shell.
 *
 *   node jarvis-reels/still-cli.mjs "<prompt>" <out-file>
 *
 * Cloudflare Workers AI FLUX.1-schnell (Apache-2.0), same path and cache as the
 * render pipeline (stills.mjs). This is the generator pagani / midas / ferrari
 * call for start frames, replacing the Pollinations URL (licence-rejected
 * 2026-08-22). The agent never sees or handles the credentials.
 *
 * Output is a 1024x1024 square (Cloudflare accepts the prompt only: no seed, no
 * size), so compose for a centre crop. The file extension is corrected to the
 * real image type (.jpg/.png/.webp).
 *
 * Exit: 0 written · 1 generation failed (no creds, quota, refused prompt) · 2 usage.
 */
import fs from "node:fs";
import path from "node:path";
import { generateStill } from "./stills.mjs";

const [prompt, out] = process.argv.slice(2);
if (!prompt || !out) {
  console.error('usage: node jarvis-reels/still-cli.mjs "<prompt>" <out-file>');
  process.exit(2);
}

const uri = await generateStill(prompt, (m) => console.error(m));
if (!uri) {
  console.error("no still generated (see the line above); nothing written");
  process.exit(1);
}
const m = /^data:image\/(jpeg|png|webp);base64,(.*)$/s.exec(uri);
if (!m) {
  console.error("unexpected image payload; nothing written");
  process.exit(1);
}
const ext = m[1] === "jpeg" ? ".jpg" : `.${m[1]}`;
const parsed = path.parse(out);
const target = path.join(parsed.dir, parsed.name + ext);
fs.mkdirSync(path.dirname(path.resolve(target)), { recursive: true });
fs.writeFileSync(target, Buffer.from(m[2], "base64"));
console.log(target);
