// Kokoro smoke test + ear test. Writes ONLY outside the repo (KOKORO_HOME/samples).
//   node os/forge/ventures/ai-baby-reels/pipeline/vendors/kokoro/smoke.mjs [--voices am_michael,am_fenrir,am_puck]
// 1) routing: a typo engine throws; gemini stays the default (pickProvider untouched)
// 2) one host line per candidate voice -> samples/host-<voice>.mp3, with load/synth/RTF/peak RAM
import fs from "node:fs";
import path from "node:path";
import { synth, pickProvider, kokoroReady, KOKORO_HOME, loadVoices } from "../tts.mjs";

const args = process.argv.slice(2);
const vi = args.indexOf("--voices");
const voices = loadVoices();
const list = vi >= 0 ? args[vi + 1].split(",") : voices?.kokoro?.candidates?.host || ["am_michael"];
// Curly apostrophes + an em dash on purpose: LLM scripts are full of them (ultron P3-2).
const LINE = "Okay, so this one’s actually easy — you’ve got a column of invoice dates, and you want the late ones. One formula. Watch.";
const outDir = path.join(KOKORO_HOME, "samples");
let fails = 0;
const check = (ok, msg) => { console.log(`${ok ? "PASS" : "FAIL"} ${msg}`); if (!ok) fails++; };

check(pickProvider("host", voices) === "gemini-tts", `default provider for host is still gemini-tts (got ${pickProvider("host", voices)})`);
try { await synth({ speaker: "host", text: "x", outPath: path.join(outDir, "never.mp3"), engine: "kokro" }); check(false, "typo engine threw"); }
catch (e) { check(/unknown TTS engine/.test(e.message), `typo engine throws: ${e.message}`); }
check(kokoroReady(), `kokoro runtime installed at ${KOKORO_HOME}`);
if (!kokoroReady()) process.exit(1);

fs.mkdirSync(outDir, { recursive: true });
for (const v of list) {
  const outPath = path.join(outDir, `host-${v}.mp3`);
  try {
    const r = await synth({ speaker: "host", text: LINE, outPath, engine: "kokoro", settings: { kokoro_voice: v } });
    const s = r.engine_stats;
    check(r.provider === "kokoro" && r.voice_id === v && r.duration_s > 2 && fs.statSync(outPath).size > 10000,
      `${v}: ${r.duration_s.toFixed(2)}s mp3, model ${r.model}, load ${s.load_s}s, synth ${s.synth_s}s, RTF ${s.rtf}, peak ${s.peak_mb} MB -> ${outPath}`);
  } catch (e) {
    check(false, `${v}: ${e.message}`);
  }
}
try { await synth({ speaker: "host", text: LINE, outPath: path.join(outDir, "bad.mp3"), engine: "kokoro", settings: { kokoro_voice: "zz_nobody" } }); check(false, "unknown voice refused"); }
catch (e) { check(/not in the pinned voices file/.test(e.message), `unknown voice refused: ${e.message}`); }
try { await synth({ speaker: "host", text: "say [[h@'loU]] now", outPath: path.join(outDir, "bad.mp3"), engine: "kokoro" }); check(false, "phoneme input refused"); }
catch (e) { check(/allowlist/.test(e.message), `phoneme input refused: ${e.message}`); }
console.log(fails ? `${fails} FAIL` : "ALL PASS");
process.exit(fails ? 1 : 0);
