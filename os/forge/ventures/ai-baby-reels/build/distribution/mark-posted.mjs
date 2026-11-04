// Flip a manual platform (TikTok by hand) to posted. usage: node mark-posted.mjs <reel_id> <platform> <url>
import fsp from "node:fs/promises";
import path from "node:path";
import { ROOT, atomicWriteJson, etIso, log } from "./lib.mjs";
const [id, platform, url] = process.argv.slice(2);
if (!/^abr-[0-9]{8}-L?[0-9]{2}$/.test(id || "") || !platform || !/^https:\/\//.test(url || "")) { console.error("usage: mark-posted.mjs <reel_id> <platform> <https url>"); process.exit(2); }
let file = null;
for (const d of ["queue", "posted"]) { const f = path.join(ROOT, d, `${id}.post.json`); try { await fsp.access(f); file = f; break; } catch { /* next */ } }
if (!file) { console.error(`no manifest for ${id}`); process.exit(1); }
const m = JSON.parse(await fsp.readFile(file, "utf8"));
const p = m.platforms?.[platform];
if (!p) { console.error(`platform ${platform} not in manifest`); process.exit(1); }
const now = new Date();
Object.assign(p, { status: "posted", url, posted_at: etIso(now), post_id: p.post_id || url.split("/").filter(Boolean).pop(), error: null });
await atomicWriteJson(file, m);
await fsp.mkdir(path.join(ROOT, "logs"), { recursive: true });
await fsp.appendFile(path.join(ROOT, "logs", "poster-state.jsonl"), JSON.stringify({ ts: now.toISOString(), reel_id: id, platform, event: "posted", post_id: p.post_id, url, ts_et: p.posted_at, by: "manual" }) + "\n");
await log({ lvl: "manual-posted", reel: id, platform, url });
console.log(`${id} ${platform} -> posted`);
