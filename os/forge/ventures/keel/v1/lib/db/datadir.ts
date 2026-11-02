import fs from "node:fs";
import path from "node:path";

// Local data lives ONLY inside the keel package, where its .gitignore covers it (ultron V11-13).
// The JARVIS repo root ignores none of it, and an auto-commit hook there commits untracked files on
// a timer. So a server or CLI started from the wrong folder would put real mail (headers, bodies
// inside the 24 h window, drafts, profile facts) into git history, which can't be undone without a
// history rewrite. Every path that writes or reads local state resolves through here and refuses
// rather than guessing.

export const KEEL_PACKAGE_NAME = "keel-v1";

// Mirrors the keel .gitignore: `.keel-data/`, `.keel-data-*/` and `.keel-data*.lock`.
const DATA_DIR_NAME = /^\.keel-data(-[A-Za-z0-9_-]+)?$/;

/** The keel package root (= cwd), or throw: Keel runs only from its own folder, via its npm scripts. */
export function keelPackageRoot(cwd: string = process.cwd()): string {
  let name: unknown;
  try {
    name = (JSON.parse(fs.readFileSync(path.join(cwd, "package.json"), "utf8")) as { name?: unknown }).name;
  } catch {
    name = undefined;
  }
  if (name !== KEEL_PACKAGE_NAME) {
    throw new Error(`Keel must run from its own folder (use its npm scripts): ${cwd} is not the ${KEEL_PACKAGE_NAME} package.`);
  }
  return cwd;
}

/**
 * The PGlite data dir: `.keel-data` or `.keel-data-<name>`, directly inside the keel package.
 * Anything else (a path outside the package, a nested path, another name) is refused, because the
 * keel .gitignore would not cover it.
 */
export function resolvePgliteDir(raw: string, cwd: string = process.cwd()): string {
  const root = keelPackageRoot(cwd);
  const dir = path.resolve(root, raw);
  const rel = path.relative(root, dir);
  if (rel !== path.basename(dir) || !DATA_DIR_NAME.test(rel)) {
    throw new Error(`KEEL_PGLITE_DIR must be .keel-data or .keel-data-<name> directly inside the keel folder (got ${raw}).`);
  }
  return dir;
}
