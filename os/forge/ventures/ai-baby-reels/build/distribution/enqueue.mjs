// approved -> queued (contracts/queue.md s3/s4). Builds queue/<id>.post.json from an APPROVED spec + its render.
// Bound to the spec: refuses unless spec.status=approved, reviewed_by is set (kenneth for the first 20 reels),
// spec.render.sha256 equals the master on disk, and made_for_kids is false. Never posts anything.
// usage: node build/distribution/enqueue.mjs <reel_id> [--dry-run] [--date YYYY-MM-DD --slot 09:00|18:00]
// Slot source: --date/--slot, else analytics/queue-order.json (growth reorder), else the id's own date + NN.
import fs from "node:fs";
import path from "node:path";
import { ROOT, atomicWriteJson, safeResolve, sha256File, bannedHits, etIso, specHash, route } from "./lib.mjs";

const a = process.argv.slice(2);
const id = a.find((x) => !x.startsWith("--") && /^abr-/.test(x));
const opt = (k) => { const i = a.indexOf(k); return i >= 0 ? a[i + 1] : null; };
const DRY = a.includes("--dry-run");
const ID_RE = /^abr-[0-9]{8}-L?[0-9]{2}$/;
const TAG = "#AIgenerated";
const FIRST = "AI-generated comedy. Characters are fictional.";
const die = (m, code = 2) => { console.error(`ENQUEUE REFUSED ${id || ""}: ${m}`); process.exit(code); };
if (!id || !ID_RE.test(id)) die("usage: enqueue.mjs <abr-YYYYMMDD-NN> [--dry-run] [--date D --slot HH:MM]");

const specPath = path.join(ROOT, "scripts", `${id}.json`);
let spec; try { spec = JSON.parse(fs.readFileSync(specPath, "utf8")); } catch { die(`no spec at scripts/${id}.json`); }
if (spec.id !== id) die("spec.id does not match filename");
if (spec.status !== "approved") die(`spec.status is "${spec.status}", must be "approved"`);
if (spec.made_for_kids !== false) die("made_for_kids must be false");
const rb = spec.compliance?.reviewed_by;
if (!["kenneth", "auto-gate"].includes(rb) || !spec.compliance?.reviewed_at) die("compliance.reviewed_by/reviewed_at not set");
// approval is bound to the spec: approve.mjs stored the hash; any edit since then voids it (Ultron P1)
const approvedHash = spec.compliance?.approved_spec_sha256;
if (!/^[0-9a-f]{64}$/.test(approvedHash || "")) die("compliance.approved_spec_sha256 missing: approve with approve.mjs, not by hand");
if (specHash(spec) !== approvedHash) die("spec changed since approval (hash mismatch): approval void, re-approve with approve.mjs");
// first 20 reels need kenneth: count reels already queued or posted
const countDir = (d) => { try { return fs.readdirSync(path.join(ROOT, d)).filter((f) => f.endsWith(".post.json")).length; } catch { return 0; } };
const prior = countDir("queue") + countDir("posted");
if (prior < 20 && rb !== "kenneth") die(`reel #${prior + 1} of the first 20 needs reviewed_by=kenneth (got ${rb})`);
const r = spec.render;
if (!r?.master_path || !r?.sha256) die("spec.render missing (not rendered)");
if (r.master_path !== `renders/${id}/master.mp4`) die("render.master_path must be renders/<id>/master.mp4");
const abs = (await safeResolve(r.master_path, ["renders"], { exts: [".mp4"] })).abs;
if ((await sha256File(abs)) !== r.sha256) die("sha256 of master != spec.render.sha256 (master changed after approval)");
if (r.height > r.width && r.duration_s > 60) die("9:16 master longer than 60 s");
const out = path.join(ROOT, "queue", `${id}.post.json`);
if (fs.existsSync(out) || fs.existsSync(path.join(ROOT, "posted", `${id}.post.json`))) die("manifest already exists (ids are never re-queued)");

// ---- schedule ----
let date = opt("--date"), slot = opt("--slot");
if (!date || !slot) {
  try {
    const q = JSON.parse(fs.readFileSync(path.join(ROOT, "analytics", "queue-order.json"), "utf8"));
    const row = (q.order || []).find((o) => o.reel_id === id);
    if (row) { date = row.slot_date; slot = row.slot_time_et; }
  } catch { /* no reorder file */ }
}
if (!date || !slot) {
  const m = /^abr-(\d{4})(\d{2})(\d{2})-(\d{2})$/.exec(id);
  if (!m) die("cannot derive slot from id; pass --date and --slot");
  date = `${m[1]}-${m[2]}-${m[3]}`; slot = m[4] === "01" ? "09:00" : m[4] === "02" ? "18:00" : null;
  if (!slot) die("NN beyond 02 has no default slot; pass --slot");
}
if (!/^\d{4}-\d{2}-\d{2}$/.test(date) || !["09:00", "18:00"].includes(slot)) die("bad --date/--slot");
const at = (hhmm) => `${date}T${hhmm}:00-05:00`; // EST (valid 2026-11-01 .. 2027-03-14)
const fbAt = slot === "09:00" ? "09:05" : "18:05";

// ---- copy ----
const tags = [...new Set([TAG, ...(spec.hashtags || [])])];
const descLines = String(spec.description || "").split("\n");
const body = [FIRST, ...descLines.filter((l, i) => !(i === 0 && /ai-generated/i.test(l)))].join("\n");
const withTags = (s) => (s.includes(TAG) ? s : `${s}\n${tags.join(" ")}`);
let ytTitle = `${spec.title} #shorts`;
if (ytTitle.length > 100) ytTitle = `${spec.title.slice(0, 100 - 8).trim()} #shorts`;
const ytDesc = withTags(`${body}${/#shorts/i.test(body) ? "" : " #shorts"}`);
const shortCap = withTags(`${FIRST} ${spec.hook?.text || spec.title} ${tags.join(" ")}`);
const hits = bannedHits([ytTitle, ytDesc, shortCap, ...tags]);
if (hits.length) die(`banned term(s): ${hits.join(", ")}`);

const viaUP = route() === "upload-post";
const p = (extra, when = at(slot)) => ({ enabled: true, schedule_at: when, status: "pending", attempts: 0, post_id: null, url: null, posted_at: null, error: null, ...extra });
const now = etIso(new Date());
const manifest = {
  manifest_version: "1.0", reel_id: id, spec_path: `scripts/${id}.json`, series: spec.series,
  media: { local_path: r.master_path, thumb_path: r.thumb_path || null, sha256: r.sha256, duration_s: r.duration_s, width: r.width, height: r.height, public_url: null, public_url_expires_at: null },
  made_for_kids: false,
  disclosure: { ai_generated: true, caption_tag: TAG, first_line: FIRST },
  approved_by: rb, approved_at: spec.compliance.reviewed_at,
  approval: { spec_sha256: approvedHash },
  route: viaUP ? "upload-post" : "direct",
  platforms: {
    youtube: p({ title: ytTitle, description: ytDesc, tags: (spec.topic_tags || []).slice(0, 10), category_id: "23", privacy: "public", self_declared_made_for_kids: false, contains_synthetic_media: true }),
    instagram: p({ caption: shortCap, share_to_feed: true, ai_label_api_set: false, ai_label_manual_due: true, container_id: null }),
    facebook: p({ description: shortCap, is_ai_generated: true }, at(fbAt)),
    tiktok: viaUP ? p({ route: "upload-post", caption: shortCap, aigc_toggle: true, made_for_kids: false })
      : p({ route: "manual", caption: shortCap, aigc_toggle: true, made_for_kids: false, status: "manual_due" }),
  },
};
if (DRY) { console.log(JSON.stringify({ dry_run: true, would_write: `queue/${id}.post.json`, manifest }, null, 2)); process.exit(0); }
fs.mkdirSync(path.join(ROOT, "queue"), { recursive: true });
await atomicWriteJson(out, manifest);
spec.status = "queued";
spec.status_history = [...(spec.status_history || []), { status: "queued", at: now, by: "distribution", note: `slot ${date} ${slot}` }];
spec.updated_at = now;
await atomicWriteJson(specPath, spec);
console.log(`QUEUED ${id} -> queue/${id}.post.json (${date} ${slot} ET; FB ${fbAt})`);
