#!/usr/bin/env node
/**
 * Copy @ricky0123/vad-web runtime assets (worklet + ONNX models) from
 * node_modules into public/ so the browser can fetch them by default URL.
 * Wired as a postinstall script; safe to run by hand any time.
 */
import { copyFile, mkdir, access, readdir } from "node:fs/promises";
import { fileURLToPath } from "node:url";
import { dirname, resolve } from "node:path";

const here = dirname(fileURLToPath(import.meta.url));
const webRoot = resolve(here, "..");
const repoRoot = resolve(webRoot, "..", "..");
const vadDist = resolve(repoRoot, "node_modules", "@ricky0123", "vad-web", "dist");
const ortDist = resolve(repoRoot, "node_modules", "onnxruntime-web", "dist");
const publicDir = resolve(webRoot, "public");

const vadAssets = [
  "vad.worklet.bundle.min.js",
  "silero_vad_legacy.onnx",
  "silero_vad_v5.onnx",
];

try {
  await access(vadDist);
} catch {
  // vad-web not installed — nothing to do (e.g., during a partial install).
  process.exit(0);
}

await mkdir(publicDir, { recursive: true });

for (const file of vadAssets) {
  const src = resolve(vadDist, file);
  const dst = resolve(publicDir, file);
  try {
    await copyFile(src, dst);
    console.log(`[vad-assets] copied ${file}`);
  } catch (err) {
    console.warn(`[vad-assets] skipped ${file}: ${err.message}`);
  }
}

// onnxruntime-web ships its WASM runtime as separate files that get loaded
// at runtime via dynamic import. Webpack can't statically bundle them, so
// they have to be served from /public. Copy every ort-wasm-* file we find.
try {
  await access(ortDist);
  const entries = await readdir(ortDist);
  const ortAssets = entries.filter((f) => f.startsWith("ort-wasm-"));
  for (const file of ortAssets) {
    const src = resolve(ortDist, file);
    const dst = resolve(publicDir, file);
    try {
      await copyFile(src, dst);
      console.log(`[vad-assets] copied ${file}`);
    } catch (err) {
      console.warn(`[vad-assets] skipped ${file}: ${err.message}`);
    }
  }
} catch {
  // onnxruntime-web absent — VAD will still fail at runtime, but that's
  // a vad-web install problem, not ours.
}
