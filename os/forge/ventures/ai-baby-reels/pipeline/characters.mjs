// Character anchors: 5 candidates per baby (free FLUX stills), one picked and frozen with sha256.
//   node pipeline/characters.mjs                 -> generate missing candidates + contact sheets; anchor = candidate 1 unless picked
//   node pipeline/characters.mjs --pick barry=3  -> freeze candidate 3 as barry's anchor
//   node pipeline/characters.mjs --only gus      -> limit to one character
import fs from "node:fs";
import path from "node:path";
import { ROOT, visualPrompt, sha256File } from "./lib/common.mjs";
import { ffmpeg } from "./lib/media.mjs";
import { makeStill } from "./stills.mjs";
import { patchRegistry, loadRegistry } from "./lib/registry.mjs";

const BABIES = ["barry", "margot", "gus", "lolo"];
// Same verbatim look prompt every time; only the pose line varies, so candidates differ without changing the look.
const POSES = [
  "full upper body portrait, facing camera, calm neutral expression, plain soft studio background",
  "full upper body portrait, three-quarter view, deadpan expression, plain soft studio background",
  "full upper body portrait, facing camera, slight smirk, plain soft studio background",
  "waist-up, seated pose, facing camera, plain soft studio background",
  "full upper body portrait, looking slightly off camera, plain soft studio background",
];

const args = process.argv.slice(2);
const only = args.includes("--only") ? args[args.indexOf("--only") + 1] : null;
const picks = Object.fromEntries(args.filter((a) => /^\w+=\d$/.test(a)).map((a) => a.split("=")));
const pickArgIdx = args.indexOf("--pick");
if (pickArgIdx >= 0) { const [k, v] = args[pickArgIdx + 1].split("="); picks[k] = v; }

for (const id of BABIES) {
  if (only && only !== id) continue;
  const dir = path.join(ROOT, "characters", id);
  const cdir = path.join(dir, "candidates");
  fs.mkdirSync(cdir, { recursive: true });
  const files = [];
  for (let i = 0; i < POSES.length; i++) {
    const f = path.join(cdir, `c${i + 1}.png`);
    files.push(f);
    if (fs.existsSync(f)) continue;
    try {
      await makeStill(visualPrompt([id], POSES[i]), f);
      console.log(`${id} candidate ${i + 1} ok`);
    } catch (e) {
      console.log(`${id} candidate ${i + 1} FAILED: ${e.message}`);
    }
  }
  const have = files.filter((f) => fs.existsSync(f));
  if (have.length) {
    const sheet = path.join(cdir, "sheet.jpg");
    const inputs = have.flatMap((f) => ["-i", f]);
    const fc = have.map((_, i) => `[${i}:v]scale=300:300[v${i}]`).join(";") + ";" + have.map((_, i) => `[v${i}]`).join("") + `hstack=inputs=${have.length}`;
    ffmpeg([...inputs, "-filter_complex", fc, "-frames:v", "1", sheet]);
  }
  const reg = loadRegistry()[id];
  const n = picks[id] ? Number(picks[id]) : null;
  if ((n || !reg.anchor) && have.length) {
    const src = files[(n || 1) - 1];
    if (!fs.existsSync(src)) { console.log(`${id}: candidate ${n} missing`); continue; }
    const anchor = path.join(dir, "anchor.png");
    fs.copyFileSync(src, anchor);
    patchRegistry(id, { anchor: `characters/${id}/anchor.png`, anchor_sha256: sha256File(anchor) });
    console.log(`${id}: anchor = candidate ${n || 1}`);
  }
}
