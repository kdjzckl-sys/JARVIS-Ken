// Zag 1.46.0 vendor build for the Alt. Ego scratch spike.
// Run from anywhere:  node os/altego/ui-spike/zag-2026-10-16/tools/build.mjs
// Uses the esbuild already on this box (jarvis-mcp), read-only. Resolves
// @zag-js/* from ../npm/node_modules (installed with --ignore-scripts, lockfile
// carries sha512 integrity for all 16 packages).
import { execFileSync } from "node:child_process";
import { mkdirSync, readFileSync, writeFileSync, readdirSync } from "node:fs";
import { createHash } from "node:crypto";
import { gzipSync } from "node:zlib";
import path from "node:path";
import { fileURLToPath } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(here, "..");
const npmDir = path.join(root, "npm");
const out = path.join(root, "scratch", "build");
const esbuild = path.resolve(root, "../../../../jarvis-mcp/node_modules/esbuild/bin/esbuild");
mkdirSync(out, { recursive: true });

const entries = {
  all: 'export { VanillaMachine, normalizeProps, spreadProps, mergeProps } from "@zag-js/vanilla";\nexport * as dialog from "@zag-js/dialog";\nexport * as tabs from "@zag-js/tabs";\n',
  dialog: 'export { VanillaMachine, normalizeProps, spreadProps, mergeProps } from "@zag-js/vanilla";\nexport * as dialog from "@zag-js/dialog";\n',
  vanilla: 'export { VanillaMachine, normalizeProps, spreadProps, mergeProps } from "@zag-js/vanilla";\n',
  tabsonly: 'export * as tabs from "@zag-js/tabs";\n',
};

const ver = execFileSync(process.execPath, [esbuild, "--version"]).toString().trim();
const rows = [];
for (const [name, src] of Object.entries(entries)) {
  const entry = path.join(npmDir, `.entry-${name}.mjs`); // inside npm/ so bare imports resolve
  writeFileSync(entry, src);
  for (const min of [false, true]) {
    const file = path.join(out, `zag-${name}${min ? ".min" : ""}.mjs`);
    const args = [esbuild, entry, "--bundle", "--format=esm", "--target=es2020", "--platform=browser",
      "--legal-comments=inline", `--outfile=${file}`, "--log-level=warning"];
    if (min) args.push("--minify");
    execFileSync(process.execPath, args, { cwd: npmDir, stdio: ["ignore", "inherit", "inherit"] });
    const buf = readFileSync(file);
    rows.push({ file: path.basename(file), raw: buf.length, gzip: gzipSync(buf, { level: 9 }).length,
      sha256: createHash("sha256").update(buf).digest("hex") });
  }
}

// Import-map alternative: what copying the raw dist/*.mjs files would cost.
let distFiles = 0, distBytes = 0, distGz = 0;
const zagDir = path.join(npmDir, "node_modules", "@zag-js");
const needed = ["anatomy", "aria-hidden", "core", "dialog", "dismissable", "dom-query", "focus-trap",
  "interact-outside", "remove-scroll", "store", "tabs", "types", "utils", "vanilla"];
const walk = (d) => readdirSync(d, { withFileTypes: true }).flatMap((e) =>
  e.isDirectory() ? walk(path.join(d, e.name)) : [path.join(d, e.name)]);
for (const p of needed) {
  for (const f of walk(path.join(zagDir, p, "dist")).filter((f) => f.endsWith(".mjs"))) {
    const b = readFileSync(f); distFiles++; distBytes += b.length; distGz += gzipSync(b, { level: 9 }).length;
  }
}
const pc = path.join(npmDir, "node_modules", "proxy-compare", "dist");
for (const f of walk(pc).filter((f) => f.endsWith(".js") || f.endsWith(".mjs"))) {
  const b = readFileSync(f); distFiles++; distBytes += b.length; distGz += gzipSync(b, { level: 9 }).length;
}

const report = { esbuild: ver, target: "es2020", rows, importMapAlternative: { files: distFiles, raw: distBytes, gzipSumPerFile: distGz } };
writeFileSync(path.join(out, "sizes.json"), JSON.stringify(report, null, 2));
for (const r of rows) console.log(r.file.padEnd(24), "raw", String(r.raw).padStart(7), "gzip", String(r.gzip).padStart(6), r.sha256.slice(0, 16));
console.log("import-map copy of dist/*.mjs:", distFiles, "files", distBytes, "raw bytes", distGz, "gzip (per-file sum)");
console.log("esbuild", ver);
