/**
 * render.mjs — spec JSON → MP4. The single entry point the agents / cron call.
 *
 *   node render.mjs <spec.json> [out.mp4]
 *
 * Validation is light here (file + shape); Remotion does the strict zod check
 * against the composition schema at render time, so a malformed spec fails
 * loudly before any frames are produced.
 */
import { spawnSync } from "node:child_process";
import { readFileSync, writeFileSync, mkdirSync, existsSync, rmSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { resolveStills } from "./stills.mjs";

const here = path.dirname(fileURLToPath(import.meta.url));
const [specArg, outArg] = process.argv.slice(2);

if (!specArg) {
  console.error("usage: node render.mjs <spec.json> [out.mp4]");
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
for (const field of ["brand", "hook", "cards", "outro"]) {
  if (spec[field] == null) {
    console.error(`spec missing required field: ${field}`);
    process.exit(2);
  }
}

const base = path.basename(specPath).replace(/\.json$/i, "");
const out = path.resolve(outArg ?? path.join(here, "out", `${base}.mp4`));
mkdirSync(path.dirname(out), { recursive: true });

// Bake any imagePrompt backgrounds into the spec before rendering (network
// happens here, never during the render pass).
const resolved = await resolveStills(spec, (m) => console.error(m));
const tmpDir = path.join(here, "out", ".tmp");
mkdirSync(tmpDir, { recursive: true });
const propsPath = path.join(tmpDir, `${base}.resolved.json`);
writeFileSync(propsPath, JSON.stringify(resolved));

console.error(`[reels] rendering ${spec.brand} reel → ${out}`);
const res = spawnSync(
  "npx",
  ["remotion", "render", "src/index.ts", "PointsReel", out, `--props=${propsPath}`],
  { cwd: here, stdio: "inherit", shell: true },
);

try { rmSync(propsPath, { force: true }); } catch {}

if (res.status === 0) {
  console.error(`[reels] done → ${out}`);
} else {
  console.error(`[reels] render failed (exit ${res.status})`);
}
process.exit(res.status ?? 1);
