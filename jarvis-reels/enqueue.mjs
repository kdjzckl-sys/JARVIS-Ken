/**
 * enqueue.mjs — take an agent-drafted reel spec, render it, and drop it into the
 * review queue the cockpit pane reads. This is the deterministic glue between
 * the drafting agents (#3) and the review pane (#4): the agent only has to emit
 * a valid spec.json; this script does the queue folder, the render, and the
 * status.json.
 *
 *   node enqueue.mjs <spec.json> [--platforms=linkedin,instagram] [--title="..."]
 *
 * Result: areas/reels/queue/<id>/{spec.json, reel.mp4, status.json}
 */
import { spawnSync } from "node:child_process";
import { readFileSync, writeFileSync, mkdirSync, existsSync, renameSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import crypto from "node:crypto";

const here = path.dirname(fileURLToPath(import.meta.url));
const repoRoot = path.resolve(here, "..");
const QUEUE = process.env.REELS_DIR
  ? path.resolve(process.env.REELS_DIR)
  : path.join(repoRoot, "areas", "reels", "queue");

const args = process.argv.slice(2);
const specArg = args.find((a) => !a.startsWith("--"));
const platformsArg = (args.find((a) => a.startsWith("--platforms=")) ?? "").split("=")[1];
const titleArg = (args.find((a) => a.startsWith("--title=")) ?? "").split("=").slice(1).join("=");

if (!specArg) {
  console.error('usage: node enqueue.mjs <spec.json> [--platforms=linkedin,instagram] [--title="..."]');
  process.exit(2);
}
const specPath = path.resolve(specArg);
if (!existsSync(specPath)) {
  console.error(`spec not found: ${specPath}`);
  process.exit(2);
}

let spec;
try {
  spec = JSON.parse(readFileSync(specPath, "utf8"));
} catch (e) {
  console.error(`spec is not valid JSON: ${e.message}`);
  process.exit(2);
}
for (const f of ["brand", "hook", "outro"]) {
  if (spec[f] == null) { console.error(`spec missing required field: ${f}`); process.exit(2); }
}
if (!["auctus", "altego"].includes(spec.brand)) {
  console.error(`spec.brand must be "auctus" or "altego" (got ${JSON.stringify(spec.brand)})`);
  process.exit(2);
}
// Template-specific payload (defaults to "points"). render.mjs re-checks this,
// but validating here means a bad spec never even creates a queue folder.
const template = spec.template ?? "points";
const failTpl = (msg) => { console.error(`spec invalid for template "${template}": ${msg}`); process.exit(2); };
if (template === "points") {
  if (!Array.isArray(spec.cards) || spec.cards.length < 1) failTpl("needs a non-empty `cards` array");
} else if (template === "stat") {
  if (!spec.stat?.value || !spec.stat?.label) failTpl("needs `stat.value` and `stat.label`");
} else if (template === "quote") {
  if (!spec.quote?.text) failTpl("needs `quote.text`");
} else {
  failTpl("unknown template (use points | stat | quote)");
}

function slugify(s) {
  return String(s).toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "").split("-").slice(0, 6).join("-");
}
const shortHash = crypto.createHash("sha256").update(JSON.stringify(spec)).digest("hex").slice(0, 6);
const slug = slugify(spec.hook) || "reel";
const id = `${spec.brand}-${slug}-${shortHash}`;

const dir = path.join(QUEUE, id);
mkdirSync(dir, { recursive: true });
const queuedSpec = path.join(dir, "spec.json");
writeFileSync(queuedSpec, JSON.stringify(spec, null, 2));

// Render straight into the queue folder.
const mp4 = path.join(dir, "reel.mp4");
console.error(`[enqueue] rendering ${id} …`);
const res = spawnSync("node", [path.join(here, "render.mjs"), queuedSpec, mp4], {
  cwd: here,
  stdio: "inherit",
});

const now = new Date().toISOString();
const status = {
  id,
  slug,
  title: titleArg || spec.hook,
  brand: spec.brand,
  template,
  platforms: platformsArg ? platformsArg.split(",").map((s) => s.trim()).filter(Boolean) : ["linkedin", "instagram"],
  status: res.status === 0 ? "rendered" : "render_failed",
  caption: spec.caption ?? "",
  hashtags: spec.hashtags ?? [],
  createdAt: now,
  updatedAt: now,
};
// Atomic write of status.json.
const tmp = path.join(dir, ".status.json.tmp");
writeFileSync(tmp, JSON.stringify(status, null, 2));
renameSync(tmp, path.join(dir, "status.json"));

if (res.status === 0) {
  console.error(`[enqueue] queued → areas/reels/queue/${id}/ (status: rendered)`);
  console.log(id);
} else {
  console.error(`[enqueue] render failed — queued with status "render_failed"`);
  process.exit(1);
}
