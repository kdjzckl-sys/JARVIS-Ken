// Safety self-test. Copies fixtures/root to a temp root per case, mutates the manifest, runs run.mjs, asserts.
// usage: node selftest.mjs   (no network: live cases have no creds, so every adapter stops before any request)
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";
const HERE = path.dirname(fileURLToPath(import.meta.url));
const FIX = path.join(HERE, "fixtures", "root");
const ID = "abr-20261107-99";
const NOW = "2026-11-07T09:10:00-05:00";
let pass = 0, fail = 0;
function mkRoot(mutate, pre) {
  const r = fs.mkdtempSync(path.join(os.tmpdir(), "naptime-st-"));
  fs.cpSync(FIX, r, { recursive: true });
  const f = path.join(r, "queue", `${ID}.post.json`);
  const m = JSON.parse(fs.readFileSync(f, "utf8"));
  mutate?.(m, r);
  fs.writeFileSync(f, JSON.stringify(m, null, 2));
  pre?.(r);
  return r;
}
function run(root, args, env = {}) {
  const e = { ...process.env, NAPTIME_ROOT: root, NAPTIME_QUIET: "1", NAPTIME_ALLOW_POST: "", ...env };
  const p = spawnSync("node", [path.join(HERE, "run.mjs"), ...args], { env: e, encoding: "utf8" });
  let j = null; try { j = JSON.parse(p.stdout); } catch { /* keep null */ }
  return { j, p };
}
function t(name, cond, extra = "") { if (cond) { pass++; console.log(`PASS ${name}`); } else { fail++; console.log(`FAIL ${name} ${extra}`); } }
const reel = (r) => r.j?.reels?.[0];

{ const r = run(mkRoot(), ["--dry-run", "--now", NOW]); t("baseline dry-run plans all of yt/ig/fb", ["youtube", "instagram", "facebook"].every((p) => reel(r)?.platforms[p]?.action === "WOULD POST")); }
{ const root = mkRoot(); const r = run(root, ["--dry-run", "--now", NOW]); const m = JSON.parse(fs.readFileSync(path.join(root, "queue", `${ID}.post.json`), "utf8")); t("dry-run never writes the manifest", m.platforms.youtube.status === "pending" && m.platforms.youtube.attempts === 0); }
{ const r = run(mkRoot(), ["--now", NOW]); t("--now without --dry-run is refused", r.p.status === 2); }
{ const r = run(mkRoot(), ["--dry-run", "--now", "2026-11-07T08:00:00-05:00"]); t("not-yet-due platforms are skipped", /not due/.test(reel(r)?.platforms.youtube.action)); }
{ const r = run(mkRoot((m) => { m.platforms.youtube.title = "Baby CEO hurt by rent #shorts"; }), ["--dry-run", "--now", NOW]); t("banned term refuses that platform only", reel(r)?.platforms.youtube.action === "REFUSED" && reel(r)?.platforms.facebook.action === "WOULD POST"); }
{ const r = run(mkRoot((m) => { m.platforms.facebook.description = "No tag here"; }), ["--dry-run", "--now", NOW]); t("missing #AIgenerated refused", reel(r)?.platforms.facebook.action === "REFUSED"); }
{ const r = run(mkRoot((m) => { m.platforms.youtube.self_declared_made_for_kids = true; }), ["--dry-run", "--now", NOW]); t("made_for_kids true refused", reel(r)?.platforms.youtube.action === "REFUSED"); }
{ const r = run(mkRoot((m) => { m.made_for_kids = true; }), ["--dry-run", "--now", NOW]); t("top-level made_for_kids true refuses reel", reel(r)?.refused.length > 0); }
{ const r = run(mkRoot((m) => { m.media.sha256 = "0".repeat(64); }), ["--dry-run", "--now", NOW]); t("sha256 mismatch refuses reel", /sha256/.test(reel(r)?.refused.join())); }
{ const r = run(mkRoot((m) => { m.media.local_path = "../../../../package.json"; }), ["--dry-run", "--now", NOW]); t("path traversal refused", reel(r)?.refused.length > 0); }
{ const r = run(mkRoot((m) => { m.media.local_path = `queue/${ID}.post.json`; }), ["--dry-run", "--now", NOW]); t("path outside renders/ refused", reel(r)?.refused.length > 0); }
{ const r = run(mkRoot((m) => { m.approved_by = null; }), ["--dry-run", "--now", NOW]); t("unapproved refused", /not approved/.test(reel(r)?.refused.join())); }
{ const r = run(mkRoot(null, (root) => fs.writeFileSync(path.join(root, "queue", "PAUSE"), "")), ["--dry-run", "--now", NOW]); t("queue/PAUSE stops everything", r.j?.paused === true && r.j.reels.length === 0); }
{ const r = run(mkRoot(null, (root) => fs.writeFileSync(path.join(root, "queue", "PAUSE.youtube"), "")), ["--dry-run", "--now", NOW]); t("PAUSE.youtube skips only youtube", /PAUSE\.youtube/.test(reel(r)?.platforms.youtube.action) && reel(r)?.platforms.facebook.action === "WOULD POST"); }
{ const r = run(mkRoot(null, (root) => { fs.mkdirSync(path.join(root, "logs"), { recursive: true }); const ts = "2026-11-07T13:00:00.000Z"; fs.writeFileSync(path.join(root, "logs", "poster-state.jsonl"), [1, 2].map((i) => JSON.stringify({ ts, reel_id: "abr-20261107-0" + i, platform: "facebook", event: "posted" })).join("\n") + "\n"); }), ["--dry-run", "--now", NOW]); t("daily cap (2/day) blocks the third post", /daily cap/.test(reel(r)?.platforms.facebook.action)); }
{ const r = run(mkRoot(null, (root) => { fs.mkdirSync(path.join(root, "logs"), { recursive: true }); fs.writeFileSync(path.join(root, "logs", "poster-state.jsonl"), JSON.stringify({ ts: "2026-11-07T13:00:00.000Z", reel_id: ID, platform: "youtube", event: "posted", post_id: "X" }) + "\n"); }), ["--dry-run", "--now", NOW]); t("idempotent: ledger says posted, not re-planned", /already posted/.test(reel(r)?.platforms.youtube.action)); }
{ // live gate: ALLOW_POST alone is still dry; flags + no creds => stays pending, zero network, attempts not burned
  const root = mkRoot((m) => { for (const p of Object.values(m.platforms)) p.schedule_at = "2020-01-01T09:00:00-05:00"; });
  const a = run(root, [], { NAPTIME_ALLOW_POST: "1" });
  t("ALLOW_POST without a platform flag stays DRY-RUN", a.j?.mode === "DRY-RUN" && reel(a)?.platforms.youtube.mode === "DRY-RUN", JSON.stringify(a.j?.mode));
}
{
  const root = mkRoot((m) => { for (const p of Object.values(m.platforms)) p.schedule_at = "2020-01-01T09:00:00-05:00"; });
  const a = run(root, [], { NAPTIME_ALLOW_POST: "1", NAPTIME_ENABLE_YOUTUBE: "1", LOCALAPPDATA: path.join(root, "nolocal") });
  const m = JSON.parse(fs.readFileSync(path.join(root, "queue", `${ID}.post.json`), "utf8"));
  t("LIVE youtube, no creds: left pending, attempts 0, error names the missing creds", reel(a)?.platforms.youtube.mode === "LIVE" && m.platforms.youtube.status === "pending" && m.platforms.youtube.attempts === 0 && /missing creds/.test(m.platforms.youtube.error || ""), JSON.stringify(reel(a)?.platforms.youtube));
  t("other platforms stay DRY when only youtube flag set", reel(a)?.platforms.facebook.mode === "DRY-RUN");
  t("lock released after live run", !fs.existsSync(path.join(root, "queue", ".poster.lock")));
}
console.log(`\n${pass} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
