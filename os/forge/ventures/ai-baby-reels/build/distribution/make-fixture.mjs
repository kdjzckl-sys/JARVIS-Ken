// Builds a self-contained fixture root (NOT the real queue): fixtures/root/{renders,queue,scripts}.
// usage: node make-fixture.mjs   (needs ffmpeg on PATH; else falls back to jarvis-reels/out/*.mp4)
import fs from "node:fs";
import path from "node:path";
import crypto from "node:crypto";
import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";
const HERE = path.dirname(fileURLToPath(import.meta.url));
const R = path.join(HERE, "fixtures", "root");
const ID = "abr-20261107-99";
const dir = path.join(R, "renders", ID);
fs.mkdirSync(dir, { recursive: true }); fs.mkdirSync(path.join(R, "queue"), { recursive: true }); fs.mkdirSync(path.join(R, "scripts"), { recursive: true });
const mp4 = path.join(dir, "master.mp4"), thumb = path.join(dir, "thumb.jpg");
let w = 270, h = 480, dur = 3;
const ff = spawnSync("ffmpeg", ["-y", "-loglevel", "error", "-f", "lavfi", "-i", `color=c=0x203040:s=${w}x${h}:r=30:d=${dur}`, "-f", "lavfi", "-i", `sine=frequency=440:duration=${dur}`, "-c:v", "libx264", "-profile:v", "high", "-pix_fmt", "yuv420p", "-c:a", "aac", "-ar", "48000", "-ac", "2", "-shortest", "-movflags", "+faststart", mp4], { encoding: "utf8" });
if (ff.status !== 0) {
  const out = path.resolve(HERE, "..", "..", "..", "..", "..", "..", "jarvis-reels", "out");
  const src = fs.readdirSync(out).find((f) => f.endsWith(".mp4"));
  if (!src) throw new Error("no ffmpeg and no jarvis-reels/out mp4: " + ff.stderr);
  fs.copyFileSync(path.join(out, src), mp4);
} else { spawnSync("ffmpeg", ["-y", "-loglevel", "error", "-i", mp4, "-frames:v", "1", thumb]); }
const sha = crypto.createHash("sha256").update(fs.readFileSync(mp4)).digest("hex");
const first = "AI-generated comedy. Characters are fictional.";
const mk = (extra) => ({ enabled: true, schedule_at: "2026-11-07T09:00:00-05:00", status: "pending", attempts: 0, post_id: null, url: null, posted_at: null, error: null, ...extra });
const m = {
  manifest_version: "1.0", reel_id: ID, spec_path: `scripts/${ID}.json`, series: "nap-time-pod",
  media: { local_path: `renders/${ID}/master.mp4`, thumb_path: fs.existsSync(thumb) ? `renders/${ID}/thumb.jpg` : null, sha256: sha, duration_s: dur, width: w, height: h, public_url: null, public_url_expires_at: null },
  made_for_kids: false, disclosure: { ai_generated: true, caption_tag: "#AIgenerated", first_line: first },
  approved_by: "kenneth", approved_at: "2026-11-06T20:10:00-05:00",
  platforms: {
    youtube: mk({ title: "Baby CEO explains rent #shorts", description: `${first}\nFixture reel for the poster dry-run.\n#AIgenerated #shorts`, tags: ["ai comedy", "baby ceo"], category_id: "23", privacy: "public", self_declared_made_for_kids: false, contains_synthetic_media: true }),
    instagram: mk({ caption: `${first} Baby CEO explains rent. #AIgenerated #comedy`, share_to_feed: true, ai_label_api_set: false, ai_label_manual_due: true, container_id: null }),
    facebook: mk({ description: `${first} Baby CEO explains rent. #AIgenerated`, is_ai_generated: true, schedule_at: "2026-11-07T09:05:00-05:00" }),
    tiktok: mk({ route: "manual", caption: `${first} Baby CEO explains rent. #AIgenerated #comedy`, aigc_toggle: true, made_for_kids: false, status: "manual_due" }),
  },
};
// Minimal approved spec; the poster only needs id + compliance + the hash binding (it does not schema-validate here).
const spec = { id: ID, series: "nap-time-pod", title: "Baby CEO explains rent", status: "queued", status_history: [{ status: "queued", at: "2026-11-06T20:11:00-05:00", by: "distribution" }], updated_at: "2026-11-06T20:11:00-05:00",
  compliance: { reviewed_by: "kenneth", reviewed_at: "2026-11-06T20:10:00-05:00" }, render: { master_path: `renders/${ID}/master.mp4`, sha256: sha } };
const { specHash } = await import("./lib.mjs");
spec.compliance.approved_spec_sha256 = specHash(spec);
fs.writeFileSync(path.join(R, "scripts", `${ID}.json`), JSON.stringify(spec, null, 2) + "\n");
m.approval = { spec_sha256: spec.compliance.approved_spec_sha256 };
fs.writeFileSync(path.join(R, "queue", `${ID}.post.json`), JSON.stringify(m, null, 2) + "\n");
console.log(`fixture ready: ${R}  (${w}x${h}, sha ${sha.slice(0, 12)}...)`);
