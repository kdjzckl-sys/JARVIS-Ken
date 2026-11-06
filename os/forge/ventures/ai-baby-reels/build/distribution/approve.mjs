// rendered -> approved (contracts/queue.md s3). Records the approval AND the spec it was given for (Ultron P1).
// Any later edit to the spec (outside status/status_history/updated_at) changes specHash and voids the approval:
// enqueue.mjs and the poster both recompute it and refuse on mismatch.
// usage: node build/distribution/approve.mjs <reel_id> [--by kenneth|auto-gate] [--dry-run]
// Writes only scripts/<id>.json. Never posts, never touches a manifest.
import fs from "node:fs";
import path from "node:path";
import { ROOT, atomicWriteJson, etIso, specHash, safeResolve, sha256File } from "./lib.mjs";

const a = process.argv.slice(2);
const id = a.find((x) => /^abr-/.test(x));
const by = a.includes("--by") ? a[a.indexOf("--by") + 1] : "kenneth";
const DRY = a.includes("--dry-run");
const die = (m) => { console.error(`APPROVE REFUSED ${id || ""}: ${m}`); process.exit(2); };
if (!id || !/^abr-[0-9]{8}-L?[0-9]{2}$/.test(id)) die("usage: approve.mjs <abr-YYYYMMDD-NN> [--by kenneth|auto-gate] [--dry-run]");
if (!["kenneth", "auto-gate"].includes(by)) die("--by must be kenneth or auto-gate");

const specPath = path.join(ROOT, "scripts", `${id}.json`);
let spec; try { spec = JSON.parse(fs.readFileSync(specPath, "utf8")); } catch { die(`no spec at scripts/${id}.json`); }
if (spec.id !== id) die("spec.id does not match filename");
if (!["rendered", "approved"].includes(spec.status)) die(`spec.status is "${spec.status}", must be "rendered" (or "approved" to re-bind after a reviewed edit)`);
if (!spec.render?.master_path || !spec.render?.sha256) die("spec.render missing (not rendered)");
const abs = (await safeResolve(spec.render.master_path, ["renders"], { exts: [".mp4"] })).abs;
if ((await sha256File(abs)) !== spec.render.sha256) die("master on disk != spec.render.sha256");

const now = etIso(new Date());
spec.compliance = { ...spec.compliance, reviewed_by: by, reviewed_at: now };
const hash = specHash(spec); // computed AFTER reviewer fields are set, so they are covered too
spec.compliance.approved_spec_sha256 = hash;
if (spec.status !== "approved") {
  spec.status = "approved";
  (spec.status_history ||= []).push({ status: "approved", at: now, by, note: `bound to spec sha256 ${hash.slice(0, 12)}` });
}
spec.updated_at = now;
if (DRY) { console.log(JSON.stringify({ dry_run: true, id, by, approved_spec_sha256: hash }, null, 2)); process.exit(0); }
await atomicWriteJson(specPath, spec);
console.log(`APPROVED ${id} by ${by}, bound to spec sha256 ${hash}`);
