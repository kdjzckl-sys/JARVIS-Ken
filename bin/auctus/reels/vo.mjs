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
// Engine: unset = the vendor's default (Gemini). "kokoro" = the open-source on-box voice (ANVIL, ultron-gated 11-15).
// The engine is part of the cache key, so a reel switched engines re-voices every scene and never mixes voices.
// The key for the default engine keeps its old shape, so existing Gemini caches stay valid.
const engine = spec.voice_engine || null;
const save = () => fs.writeFileSync(manPath, JSON.stringify(man, null, 2));

let synth = null;
let failed = 0;
if (engine === "kokoro") {
  const { kokoroReady } = await import(pathToFileURL(VENDOR).href);
  if (!kokoroReady()) {
    console.log("vo: voice_engine \"kokoro\" is not installed yet (ANVIL: install held; C: needs 1.6 GB free). Nothing voiced.");
    process.exit(1);
  }
}
for (let i = 0; i < spec.scenes.length; i++) {
  const n = i + 1;
  const sc = spec.scenes[i];
  const key = `s${n}`;
  const outPath = path.join(outDir, `${key}.mp3`);
  const hash = crypto.createHash("sha1").update(engine ? `${engine}|${voice}|${sc.vo}` : `${voice}|${sc.vo}`).digest("hex").slice(0, 12);
  const forced = redo.includes(n);
  if (!forced && fs.existsSync(outPath) && man[key]?.hash === hash) {
    console.log(`${key} cached`);
    continue;
  }
  // vo_file takes are Gemini clips: reuse them only on the default engine, or the reel mixes voices.
  if (!forced && !engine && sc.vo_file && fs.existsSync(resolve(sc.vo_file))) {
    fs.copyFileSync(resolve(sc.vo_file), outPath);
    man[key] = { hash, source: "vo_file", file: sc.vo_file };
    console.log(`${key} reused ${sc.vo_file}`);
    save();
    continue;
  }
  if (!synth) ({ synth } = await import(pathToFileURL(VENDOR).href));
  try {
    const settings = { talk: voice };
    if (engine === "kokoro" && spec.kokoro_voice) settings.kokoro_voice = spec.kokoro_voice;
    const r = await synth({ speaker: voice, text: sc.vo, outPath, settings, ...(engine ? { engine } : {}) });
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
