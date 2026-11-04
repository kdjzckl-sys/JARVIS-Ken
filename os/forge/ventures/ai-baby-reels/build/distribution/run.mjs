// Poster loop tick (every 5 min in the contract). DRY-RUN unless NAPTIME_ALLOW_POST=1 AND NAPTIME_ENABLE_<PLATFORM>=1.
// usage: node run.mjs [--dry-run] [--now ISO] [--manifest queue/<id>.post.json] [--platform youtube,facebook] [--window MIN]
import { runTick } from "./post.mjs";
const a = process.argv.slice(2);
const arg = (k) => { const i = a.indexOf(k); return i >= 0 ? a[i + 1] : null; };
const forceDry = a.includes("--dry-run");
const now = arg("--now") ? new Date(arg("--now")) : new Date();
if (arg("--now") && !forceDry) { console.error("--now is only allowed with --dry-run"); process.exit(2); }
const report = await runTick({ now, forceDry, windowMin: Number(arg("--window") || 0), only: arg("--platform")?.split(","), manifest: arg("--manifest") });
console.log(JSON.stringify(report, null, 2));
process.exit(0);
