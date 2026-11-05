// Day-1 vendor acceptance test (<= $10 total, logged as abr-test-NN).
//   node pipeline/acceptance.mjs [--dry-run]
// One ~5-6 s lip-synced hero clip of Barry with an anchor reference + a TTS line, from the first reachable
// video vendor. Writes renders/_acceptance/result.json either way.
import fs from "node:fs";
import path from "node:path";
import { ROOT, visualPrompt, writeJsonAtomic, etNow } from "./lib/common.mjs";
import { guardedSpend } from "./lib/spend.mjs";
import { vendorOrder, markVendor } from "./vendors/video.mjs";
import { synth } from "./vendors/tts.mjs";
import { probe } from "./lib/media.mjs";

const dry = process.argv.includes("--dry-run");
const dir = path.join(ROOT, "renders", "_acceptance");
fs.mkdirSync(dir, { recursive: true });
const LINE = "Circle back after my nap. That is a Q3 problem.";
const prompt = visualPrompt(["barry"], "medium shot at a tiny executive desk in a toddler-sized corporate office, holding a baby bottle like a coffee mug, deadpan, speaking to camera, static camera");
const anchor = path.join(ROOT, "characters", "barry", "anchor.png");
const result = { at: etNow(), line: LINE, vendors: [], clip: null, judged: null };

const audioPath = path.join(dir, "barry-line.mp3");
if (!dry) {
  const t = await synth({ speaker: "barry", text: LINE, outPath: audioPath });
  result.tts = { provider: t.provider, model: t.model, voice_id: t.voice_id, duration_s: +t.duration_s.toFixed(2) };
}
const durS = result.tts?.duration_s ? Math.min(6, Math.max(5, Math.ceil(result.tts.duration_s + 0.5))) : 6;

for (const v of vendorOrder()) {
  const rec = { vendor: v.id, est_usd: v.estimateUsd(durS) };
  const c = v.configured();
  if (!c.ok) { rec.outcome = `skipped: ${c.reason}`; result.vendors.push(rec); continue; }
  if (dry) { rec.outcome = "dry-run (would call)"; result.vendors.push(rec); continue; }
  try {
    const out = path.join(dir, `hero-${v.id.replace(/[^a-z0-9.-]/gi, "_")}.mp4`);
    const r = await guardedSpend(
      { reelId: "abr-test-01", vendor: v.id.split("/")[0], model: v.model, purpose: "acceptance_test", estUsd: rec.est_usd },
      () => v.generate({ reelId: "abr-test-01", n: 1, prompt, dialog: LINE, imagePath: anchor, audioPath, durS, outPath: out }),
    );
    rec.outcome = "ok"; rec.usd = r.usd; rec.probe = probe(out);
    result.clip = out;
    result.vendors.push(rec);
    break;
  } catch (e) {
    rec.outcome = `failed: ${e.message.slice(0, 240)}`;
    if (e.noBilling) markVendor(v.id, true, "no billing: Gemini free tier limit 0 for this model");
    result.vendors.push(rec);
  }
}
writeJsonAtomic(path.join(dir, "result.json"), result);
console.log(JSON.stringify(result, null, 2));
