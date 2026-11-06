// Safety self-test. Copies fixtures/root to a temp root per case, mutates the manifest/spec, runs run.mjs, asserts.
// usage: node selftest.mjs   (no network: dry-run plans only; live cases have no creds, so every adapter stops before any request)
// Every case gets its own %LOCALAPPDATA% (<root>/_local) so secrets.env and the ledger are isolated from the real box.
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { spawnSync } from "node:child_process";
import { fileURLToPath, pathToFileURL } from "node:url";
const HERE = path.dirname(fileURLToPath(import.meta.url));
const FIX = path.join(HERE, "fixtures", "root");
const ID = "abr-20261107-99";
const NOW = "2026-11-07T09:10:00-05:00";
let pass = 0, fail = 0;
const localDir = (root) => path.join(root, "_local", "jarvis", "ai-baby-reels");
const ledgerFile = (root) => path.join(localDir(root), "poster-state.jsonl");
const manifestFile = (root) => path.join(root, "queue", `${ID}.post.json`);
const specFile = (root) => path.join(root, "scripts", `${ID}.json`);
const readJ = (f) => JSON.parse(fs.readFileSync(f, "utf8"));
function mkRoot(mutate, pre) {
  const r = fs.mkdtempSync(path.join(os.tmpdir(), "naptime-st-"));
  fs.cpSync(FIX, r, { recursive: true });
  const m = readJ(manifestFile(r));
  mutate?.(m, r);
  fs.writeFileSync(manifestFile(r), JSON.stringify(m, null, 2));
  pre?.(r);
  return r;
}
const putSecrets = (root, o) => { fs.mkdirSync(localDir(root), { recursive: true }); fs.writeFileSync(path.join(localDir(root), "secrets.env"), Object.entries(o).map(([k, v]) => `${k}=${v}`).join("\n") + "\n"); };
const putLedger = (root, evs) => { fs.mkdirSync(localDir(root), { recursive: true }); fs.writeFileSync(ledgerFile(root), evs.map((e) => JSON.stringify(e)).join("\n") + "\n"); };
function run(root, args, env = {}) {
  const e = { ...process.env, NAPTIME_ROOT: root, NAPTIME_QUIET: "1", LOCALAPPDATA: path.join(root, "_local"), ...env };
  const p = spawnSync("node", [path.join(HERE, "run.mjs"), ...args], { env: e, encoding: "utf8" });
  let j = null; try { j = JSON.parse(p.stdout); } catch { /* keep null */ }
  return { j, p };
}
function t(name, cond, extra = "") { if (cond) { pass++; console.log(`PASS ${name}`); } else { fail++; console.log(`FAIL ${name} ${extra}`); } }
const reel = (r) => r.j?.reels?.[0];
const ALL3 = ["youtube", "instagram", "facebook"];
const due = (m) => { for (const p of Object.values(m.platforms)) p.schedule_at = "2020-01-01T09:00:00-05:00"; };

// ---------- dry-run basics (default route = upload-post) ----------
{ const r = run(mkRoot(), ["--dry-run", "--now", NOW]); t("baseline dry-run plans all of yt/ig/fb", ALL3.every((p) => reel(r)?.platforms[p]?.action === "WOULD POST"), JSON.stringify(reel(r)?.refused)); }
{ const root = mkRoot(); run(root, ["--dry-run", "--now", NOW]); const m = readJ(manifestFile(root)); t("dry-run never writes the manifest", m.platforms.youtube.status === "pending" && m.platforms.youtube.attempts === 0); }
{ const root = mkRoot(); run(root, ["--dry-run", "--now", NOW]); t("dry-run never writes the ledger", !fs.existsSync(ledgerFile(root))); }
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

// ---------- ledger (now in %LOCALAPPDATA%) ----------
{ const r = run(mkRoot(null, (root) => putLedger(root, [1, 2].map((i) => ({ ts: "2026-11-07T13:00:00.000Z", reel_id: "abr-20261107-0" + i, platform: "facebook", event: "posted" })))), ["--dry-run", "--now", NOW]); t("daily cap (2/day) blocks the third post (ledger in LOCALAPPDATA)", /daily cap/.test(reel(r)?.platforms.facebook.action)); }
{ const r = run(mkRoot(null, (root) => putLedger(root, [{ ts: "2026-11-07T13:00:00.000Z", reel_id: ID, platform: "youtube", event: "posted", post_id: "X" }])), ["--dry-run", "--now", NOW]); t("idempotent: ledger says posted, not re-planned", /already posted/.test(reel(r)?.platforms.youtube.action)); }
{ const r = run(mkRoot(null, (root) => { fs.mkdirSync(path.join(root, "logs"), { recursive: true }); fs.writeFileSync(path.join(root, "logs", "poster-state.jsonl"), JSON.stringify({ ts: "2026-11-07T13:00:00.000Z", reel_id: ID, platform: "youtube", event: "posted", post_id: "X" }) + "\n"); }), ["--dry-run", "--now", NOW]); t("a ledger planted inside the repo tree is ignored", reel(r)?.platforms.youtube.action === "WOULD POST"); }

// ---------- live gate: switches only from secrets.env ----------
{
  const root = mkRoot(due);
  const a = run(root, [], { NAPTIME_ALLOW_POST: "1", NAPTIME_ENABLE_YOUTUBE: "1", NAPTIME_ENABLE_INSTAGRAM: "1", NAPTIME_ENABLE_FACEBOOK: "1" });
  t("live switches in process env are IGNORED (stays DRY-RUN)", a.j?.mode === "DRY-RUN" && ALL3.every((p) => reel(a)?.platforms[p]?.mode === "DRY-RUN"), JSON.stringify(a.j?.mode));
  t("env-thrown switch leaves ledger and manifest untouched", !fs.existsSync(ledgerFile(root)) && readJ(manifestFile(root)).platforms.youtube.attempts === 0);
}
{ const root = mkRoot(due); putSecrets(root, { NAPTIME_ALLOW_POST: "1" }); const a = run(root, []); t("ALLOW_POST alone (secrets.env) stays DRY-RUN", a.j?.mode === "DRY-RUN" && reel(a)?.platforms.youtube.mode === "DRY-RUN", JSON.stringify(a.j?.mode)); }
{
  const root = mkRoot(due); putSecrets(root, { NAPTIME_ALLOW_POST: "1", NAPTIME_ENABLE_YOUTUBE: "1" });
  const a = run(root, []);
  const m = readJ(manifestFile(root));
  t("LIVE youtube via upload-post, no creds: left pending, attempts 0, error names the missing creds", reel(a)?.platforms.youtube.mode === "LIVE" && m.platforms.youtube.status === "pending" && m.platforms.youtube.attempts === 0 && /missing creds.*UPLOADPOST/.test(m.platforms.youtube.error || ""), JSON.stringify(reel(a)?.platforms.youtube));
  t("other platforms stay DRY when only youtube flag set", reel(a)?.platforms.facebook.mode === "DRY-RUN");
  t("lock released after live run", !fs.existsSync(path.join(root, "queue", ".poster.lock")));
}

// ---------- P1: approval bound to the spec ----------
{ const root = mkRoot(null, (r) => { const s = readJ(specFile(r)); s.title = "Baby CEO explains rent, now with a twist"; fs.writeFileSync(specFile(r), JSON.stringify(s)); }); const r = run(root, ["--dry-run", "--now", NOW]); t("P1 spec edited after approval voids it (reel refused)", /spec changed since approval/.test(reel(r)?.refused.join()), JSON.stringify(reel(r)?.refused)); }
{ const root = mkRoot(null, (r) => { const s = readJ(specFile(r)); s.status = "posted"; s.status_history.push({ status: "posted", at: "x", by: "y" }); s.updated_at = "2026-11-08T00:00:00-05:00"; fs.writeFileSync(specFile(r), JSON.stringify(s)); }); const r = run(root, ["--dry-run", "--now", NOW]); t("P1 lifecycle-only spec changes (status/history/updated_at) keep the approval", ALL3.every((p) => reel(r)?.platforms[p]?.action === "WOULD POST"), JSON.stringify(reel(r)?.refused)); }
{ const root = mkRoot(null, (r) => { const s = readJ(specFile(r)); s.compliance.reviewed_by = "auto-gate"; fs.writeFileSync(specFile(r), JSON.stringify(s)); }); const r = run(root, ["--dry-run", "--now", NOW]); t("P1 changing the reviewer voids the approval", /spec changed since approval/.test(reel(r)?.refused.join())); }
{ const r = run(mkRoot((m) => { delete m.approval; }), ["--dry-run", "--now", NOW]); t("P1 manifest with no approval hash refused", /approval\.spec_sha256 missing/.test(reel(r)?.refused.join())); }
{ const r = run(mkRoot((m) => { m.approval.spec_sha256 = "a".repeat(64); }), ["--dry-run", "--now", NOW]); t("P1 forged manifest hash refused", /approval hash/.test(reel(r)?.refused.join()), JSON.stringify(reel(r)?.refused)); }
{ const r = run(mkRoot(null, (root) => fs.rmSync(specFile(root))), ["--dry-run", "--now", NOW]); t("P1 missing spec refuses the reel", reel(r)?.refused.length > 0); }
{ const r = run(mkRoot((m) => { m.spec_path = "../outside.json"; }), ["--dry-run", "--now", NOW]); t("P1 spec_path traversal refused", reel(r)?.refused.length > 0); }

// ---------- P2: ambiguous final step holds, never re-posts ----------
{
  const root = mkRoot(due); putSecrets(root, { NAPTIME_ALLOW_POST: "1", NAPTIME_ENABLE_YOUTUBE: "1" });
  putLedger(root, [{ ts: "2026-11-07T14:00:00.000Z", reel_id: ID, platform: "youtube", event: "ambiguous", error: "timeout" }]);
  const a = run(root, []); const m = readJ(manifestFile(root));
  t("P2 ledger 'ambiguous' event holds the platform instead of re-posting", /HELD/.test(reel(a)?.platforms.youtube.action) && m.platforms.youtube.status === "held", JSON.stringify(reel(a)?.platforms.youtube));
}
{
  const root = mkRoot((m) => { due(m); m.platforms.youtube.status = "posting"; m.platforms.youtube.attempts = 1; }); putSecrets(root, { NAPTIME_ALLOW_POST: "1", NAPTIME_ENABLE_YOUTUBE: "1" });
  putLedger(root, [{ ts: "2026-11-07T14:00:00.000Z", reel_id: ID, platform: "youtube", event: "start" }, { ts: "2026-11-07T14:00:05.000Z", reel_id: ID, platform: "youtube", event: "final_begin" }]);
  const a = run(root, []); const m = readJ(manifestFile(root));
  const led = fs.readFileSync(ledgerFile(root), "utf8");
  t("P2 run that died inside the final step is held and ledgered as ambiguous", m.platforms.youtube.status === "held" && /"event":"ambiguous"/.test(led), JSON.stringify(reel(a)?.platforms.youtube));
}
{
  const root = mkRoot(due); putSecrets(root, { NAPTIME_ALLOW_POST: "1", NAPTIME_ENABLE_YOUTUBE: "1" });
  putLedger(root, [{ ts: "2026-11-07T14:00:00.000Z", reel_id: ID, platform: "youtube", event: "ambiguous" }, { ts: "2026-11-07T15:00:00.000Z", reel_id: ID, platform: "youtube", event: "cleared" }]);
  const a = run(root, []);
  t("P2 a later 'cleared' event releases the hold", !/HELD/.test(reel(a)?.platforms.youtube.action || ""), JSON.stringify(reel(a)?.platforms.youtube));
}
{ // adapter-level classification with a fake transport (no network at all)
  const A = await import(pathToFileURL(path.join(HERE, "adapters.mjs")).href);
  const media = { abs: path.join(FIX, "renders", ID, "master.mp4"), size: fs.statSync(path.join(FIX, "renders", ID, "master.mp4")).size, thumb: null };
  const m = readJ(manifestFile(FIX)); const p = m.platforms.youtube;
  const mk = (resp) => ({ dry: true, platform: "youtube", planned: [], sleep: async () => {}, http: async () => resp });
  const rsp = (status, json = {}) => ({ ok: status >= 200 && status < 300 && !json.error, status, json, headers: new Headers() });
  const timeout = await A.uploadPost(mk(rsp(0, { error: { message: "timeout" } })), m, p, media, {});
  const e500 = await A.uploadPost(mk(rsp(503, { error: { message: "boom" } })), m, p, media, {});
  const e400 = await A.uploadPost(mk(rsp(400, { error: { message: "bad title" } })), m, p, media, {});
  const refuse = await A.uploadPost(mk(rsp(200, { success: false, results: { youtube: { success: false, error: "dup" } } })), m, p, media, {});
  const okr = await A.uploadPost(mk(rsp(200, { success: true, results: { youtube: { success: true, id: "V1", url: "https://youtu.be/V1" } } })), m, p, media, {});
  t("P2 upload-post timeout/transport error is ambiguous", timeout.ok === false && timeout.ambiguous === true);
  t("P2 upload-post 5xx is ambiguous", e500.ambiguous === true);
  t("P2 upload-post 4xx is a definite failure (retryable, not ambiguous)", e400.ok === false && e400.ambiguous === false);
  t("P2 upload-post explicit success:false is definite", refuse.ok === false && refuse.ambiguous === false);
  t("upload-post success maps post_id and url", okr.ok === true && okr.post_id === "V1" && okr.url === "https://youtu.be/V1");
  t("P2 unknownOutcome(): 0 and 5xx only", A.unknownOutcome({ status: 0 }) && A.unknownOutcome({ status: 502 }) && !A.unknownOutcome({ status: 403 }));
}

// ---------- upload-post adapter (dry-run only; no account, no network) ----------
{
  const r = run(mkRoot(), ["--dry-run", "--now", NOW]);
  const y = reel(r)?.platforms.youtube, ig = reel(r)?.platforms.instagram, tt = reel(r)?.platforms.tiktok;
  const q = y?.planned_requests?.[0];
  t("upload-post plans one multipart request per platform to the upload-post host", y?.planned_requests?.length === 1 && /^https:\/\/api\.upload-post\.com\//.test(q?.url) && q?.body?.file?.field === "video", JSON.stringify(q));
  t("upload-post request carries is_ai_generated=true and the Apikey header is redacted", q?.body?.fields?.is_ai_generated === "true" && /Apikey \*\*\*|Apikey <UPLOADPOST/.test(q?.headers?.Authorization || "") === true, JSON.stringify(q?.headers));
  t("upload-post sends no secrets in the planned body", !/UPLOADPOST_API_KEY/.test(JSON.stringify(q?.body)));
  t("instagram + tiktok also go through upload-post (no direct adapter, no blob host)", ig?.action === "WOULD POST" && ig.planned_requests.length === 1 && !/blob/.test(JSON.stringify(ig.planned_requests)) && tt?.action === "WOULD POST" && /upload-post/.test(tt.planned_requests[0].label), JSON.stringify([ig?.action, tt?.action]));
  t("upload-post dry-run plan marks creds UNSET, never prints them", y?.creds?.UPLOADPOST_API_KEY === "UNSET");
}
{ // direct adapters stay dormant but intact behind NAPTIME_ROUTE=direct (secrets.env only)
  const root = mkRoot(); putSecrets(root, { NAPTIME_ROUTE: "direct" });
  const r = run(root, ["--dry-run", "--now", NOW]);
  t("NAPTIME_ROUTE=direct revives the direct YouTube adapter (dormant fallback intact)", /googleapis\.com/.test(JSON.stringify(reel(r)?.platforms.youtube.planned_requests)) && reel(r)?.platforms.tiktok.action === "WOULD write outbox", JSON.stringify(reel(r)?.platforms.tiktok));
  const e = mkRoot(); const r2 = run(e, ["--dry-run", "--now", NOW], { NAPTIME_ROUTE: "direct" });
  t("NAPTIME_ROUTE in process env is ignored (route stays upload-post)", /upload-post/.test(JSON.stringify(reel(r2)?.platforms.youtube.planned_requests)));
}
console.log(`\n${pass} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
