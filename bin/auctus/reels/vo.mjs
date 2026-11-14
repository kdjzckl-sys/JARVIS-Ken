// Voice each scene of an Auctus reel spec on the house "host" talk voice.
// Imports the ai-baby-reels TTS vendor read-only (forge owns it). Writes only into the reel's render folder.
// Usage: node bin/auctus/reels/vo.mjs <spec.json> <outDir> [--redo 2,3]
// Cache: a scene is re-voiced only when its text changes (sha1 in vo.json) or it is named in --redo.
import fs from "node:fs";
import path from "node:path";
import crypto from "node:crypto";
import { pathToFileURL, fileURLToPath } from "node:url";

const HERE = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(HERE, "../../..");
const VENDOR = path.join(ROOT, "os/forge/ventures/ai-baby-reels/pipeline/vendors/tts.mjs");

const args = process.argv.slice(2);
const [specPath, outDir] = args;
const ri = args.indexOf("--redo");
const redo = ri >= 0 && args[ri + 1] ? args[ri + 1].split(",").map(Number) : [];
if (!specPath || !outDir) {
  console.error("usage: node bin/auctus/reels/vo.mjs <spec.json> <outDir> [--redo 2,3]");
  process.exit(2);
}

const spec = JSON.parse(fs.readFileSync(specPath, "utf8"));
const resolve = (p) => {
  const x = String(p).replace(/%([^%]+)%/g, (_, k) => process.env[k] ?? "");
  return path.isAbsolute(x) ? x : path.join(ROOT, x);
};
fs.mkdirSync(outDir, { recursive: true });
const manPath = path.join(outDir, "vo.json");
const man = fs.existsSync(manPath) ? JSON.parse(fs.readFileSync(manPath, "utf8")) : {};
const voice = spec.voice || "host";
const save = () => fs.writeFileSync(manPath, JSON.stringify(man, null, 2));

let synth = null;
let failed = 0;
for (let i = 0; i < spec.scenes.length; i++) {
  const n = i + 1;
  const sc = spec.scenes[i];
  const key = `s${n}`;
  const outPath = path.join(outDir, `${key}.mp3`);
  const hash = crypto.createHash("sha1").update(`${voice}|${sc.vo}`).digest("hex").slice(0, 12);
  const forced = redo.includes(n);
  if (!forced && fs.existsSync(outPath) && man[key]?.hash === hash) {
    console.log(`${key} cached`);
    continue;
  }
  if (!forced && sc.vo_file && fs.existsSync(resolve(sc.vo_file))) {
    fs.copyFileSync(resolve(sc.vo_file), outPath);
    man[key] = { hash, source: "vo_file", file: sc.vo_file };
    console.log(`${key} reused ${sc.vo_file}`);
    save();
    continue;
  }
  if (!synth) ({ synth } = await import(pathToFileURL(VENDOR).href));
  try {
    const r = await synth({ speaker: voice, text: sc.vo, outPath, settings: { talk: voice } });
    man[key] = {
      hash, source: "tts", provider: r.provider, model: r.model, voice_id: r.voice_id,
      usd: r.usd ?? 0, duration_s: r.duration_s, at: new Date().toISOString(),
    };
    console.log(`${key} voiced ${r.duration_s.toFixed(2)}s ${r.provider} ${r.model} ${r.voice_id}`);
  } catch (e) {
    failed++;
    console.log(`${key} FAIL ${String(e?.message || e).slice(0, 240)}`);
  }
  save();
}
save();
process.exit(failed ? 1 : 0);
