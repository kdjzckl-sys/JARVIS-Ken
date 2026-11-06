// Human release of an ambiguous-upload hold (Ultron P2). Run ONLY after checking the platform and finding the post is NOT there.
// If it IS there, use mark-posted.mjs instead. Appends a "cleared" ledger event and sets the platform back to pending.
// usage: node build/distribution/clear-hold.mjs <reel_id> <platform> --confirmed-not-posted
import fsp from "node:fs/promises";
import path from "node:path";
import { ROOT, PLATFORMS, atomicWriteJson, ledgerAdd, log } from "./lib.mjs";

const a = process.argv.slice(2);
const [id, platform] = a;
if (!/^abr-[0-9]{8}-L?[0-9]{2}$/.test(id || "") || !PLATFORMS.includes(platform) || !a.includes("--confirmed-not-posted")) {
  console.error("usage: clear-hold.mjs <reel_id> <platform> --confirmed-not-posted   (verify on the platform first; if the post exists use mark-posted.mjs)");
  process.exit(2);
}
const file = path.join(ROOT, "queue", `${id}.post.json`);
let m; try { m = JSON.parse(await fsp.readFile(file, "utf8")); } catch { console.error(`no queued manifest for ${id}`); process.exit(1); }
const p = m.platforms?.[platform];
if (!p) { console.error(`platform ${platform} not in manifest`); process.exit(1); }
if (p.status !== "held") { console.error(`platform status is "${p.status}", not held`); process.exit(1); }
await ledgerAdd({ reel_id: id, platform, event: "cleared", by: "human" });
Object.assign(p, { status: "pending", error: null, attempts: 0, container_id: platform === "instagram" ? null : p.container_id });
await atomicWriteJson(file, m);
await log({ lvl: "hold-cleared", reel: id, platform });
console.log(`${id} ${platform} -> pending (hold cleared)`);
