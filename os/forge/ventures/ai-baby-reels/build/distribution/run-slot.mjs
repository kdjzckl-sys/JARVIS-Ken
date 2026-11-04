// Scheduled entry point: posts the next APPROVED reel for the 09:00 or 18:00 ET slot (one reel per slot).
// usage: node run-slot.mjs 09:00|18:00 [--dry-run] [--now ISO]
import { runTick } from "./post.mjs";
const a = process.argv.slice(2);
const slot = (a[0] || "").replace(/^(\d{2})(\d{2})$/, "$1:$2");
if (!["09:00", "18:00"].includes(slot)) { console.error("slot must be 09:00 or 18:00"); process.exit(2); }
const forceDry = a.includes("--dry-run");
const i = a.indexOf("--now");
if (i >= 0 && !forceDry) { console.error("--now is only allowed with --dry-run"); process.exit(2); }
const now = i >= 0 ? new Date(a[i + 1]) : new Date();
// 15-min window so the FB +5 min offset rides in the same run as the 09:00 / 18:00 fire time
const report = await runTick({ now, forceDry, slot, windowMin: 15 });
console.log(JSON.stringify(report, null, 2));
