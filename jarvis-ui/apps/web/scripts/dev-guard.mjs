#!/usr/bin/env node
/**
 * dev-guard — runs as `predev`, immediately before `next dev`.
 *
 * SCOPE: `.next-dev` ONLY — the tree `next dev` builds into (see
 * next.config.ts, which splits dev off `.next` so the two servers stop
 * clobbering each other). This guard must never touch `.next`: that is the
 * production build `next start` serves from, and wiping it costs a ~6-minute
 * rebuild on the next cockpit boot. Everything below reads "the dev tree".
 *
 * THE BUG IT EXISTS FOR: when the cockpit dies uncleanly (OOM, a hard kill, the
 * box sleeping mid-compile) it leaves a TORN dev tree — manifests missing,
 * truncated, or half-written. The next `next dev` boots against that wreckage
 * and serves 500s, most visibly from `/api/status`, which reads as "the cockpit
 * is broken" rather than "the build tree is torn". Wiping `.next-dev` fixes it
 * in seconds, but only if someone remembers. Wired as `predev`, nobody has to.
 *
 * THE BUG IT MUST NOT BECOME: wiping a HEALTHY `.next-dev` on every start costs a
 * full cold recompile, which is worse than the failure it prevents. So the
 * guard is conservative — it wipes only on positive evidence of tearing, and
 * says so out loud when it finds none.
 *
 * GIT REFS ARE DETECT-ONLY. The same crash class is documented to zero-length
 * `.git/refs/heads/main`. This reports that loudly and exits non-zero, and it
 * does NOT repair it: a script that rewrites git refs unattended is a worse
 * failure than the one it fixes. A human decides.
 *
 * Node builtins only, no dependencies. Idempotent, and a few stat calls fast.
 */
import { rm, readdir, readFile, stat } from "node:fs/promises";
import { createConnection } from "node:net";
import { existsSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, join, resolve } from "node:path";

const here = dirname(fileURLToPath(import.meta.url));
const webRoot = resolve(here, "..");
/** Must match the dev `distDir` in next.config.ts. Never `.next` — see header. */
const DEV_DIST_DIR = ".next-dev";
const nextDir = join(webRoot, DEV_DIST_DIR);
/** Escape hatch: a corrupt ref must not lock Kenneth out of his own cockpit. */
const FORCE = process.env.JARVIS_DEV_GUARD_FORCE === "1";

/**
 * The port `next dev` will actually bind, read from the SAME place that decides
 * it — the `-p` flag in package.json's dev script.
 *
 * This used to read `process.env.PORT || 3001`, which is the wrong source twice
 * over: Next's `-p` flag takes precedence over `PORT`, so an ambient `PORT` in
 * the environment would make the guard probe a port nothing is listening on,
 * conclude no server is running, and `rm -rf .next` out from under a live
 * cockpit. A safety check must not be bypassable by an env var it does not own.
 * One number, one source.
 */
async function resolveDevPort() {
  try {
    const pkg = JSON.parse(await readFile(join(webRoot, "package.json"), "utf8"));
    const m = /(?:^|\s)-p\s+(\d{2,5})(?:\s|$)/.exec(pkg?.scripts?.dev ?? "");
    if (m) return Number(m[1]);
  } catch {
    // fall through to the documented default
  }
  return 3001;
}

const say = (msg) => console.log(`[dev-guard] ${msg}`);
const warn = (msg) => console.warn(`[dev-guard] ${msg}`);

/**
 * Top-level manifests `next dev` needs to serve at all. Any one of these
 * missing, empty, or unparseable means the tree cannot be booted from.
 */
const REQUIRED_MANIFESTS = [
  "build-manifest.json",
  "app-build-manifest.json",
  "react-loadable-manifest.json",
  "routes-manifest.json",
  "prerender-manifest.json",
  "package.json",
];

/** JSON manifests that are optional by Next version, but must be valid if present. */
const OPTIONAL_JSON = [
  "server/app-paths-manifest.json",
  "server/pages-manifest.json",
  "server/middleware-manifest.json",
  "server/next-font-manifest.json",
  "server/server-reference-manifest.json",
];

/** Size in bytes, or -1 when the path is absent/unreadable. */
async function sizeOf(abs) {
  try {
    const s = await stat(abs);
    return s.isFile() ? s.size : -1;
  } catch {
    return -1;
  }
}

/** Resolve to true if something is already accepting connections on `port`. */
function portIsLive(port) {
  return new Promise((done) => {
    const sock = createConnection({ host: "127.0.0.1", port });
    const settle = (v) => {
      sock.destroy();
      done(v);
    };
    sock.setTimeout(400);
    sock.once("connect", () => settle(true));
    sock.once("timeout", () => settle(false));
    sock.once("error", () => settle(false));
  });
}

/**
 * Zero-length git refs — the documented sibling of the torn-.next crash.
 * Detect and report only; never repair. Returns a list of repo-relative paths.
 */
async function corruptGitRefs() {
  // Walk up for the repo root. A `.git` FILE (worktree/submodule pointer) is
  // skipped rather than guessed at.
  let dir = webRoot;
  let gitDir = null;
  for (let i = 0; i < 8; i++) {
    const candidate = join(dir, ".git");
    if (existsSync(candidate)) {
      const s = await stat(candidate).catch(() => null);
      if (s?.isDirectory()) gitDir = candidate;
      break;
    }
    const up = dirname(dir);
    if (up === dir) break;
    dir = up;
  }
  if (!gitDir) return [];

  const bad = [];
  if ((await sizeOf(join(gitDir, "HEAD"))) === 0) bad.push(".git/HEAD");

  const headsRoot = join(gitDir, "refs", "heads");
  const walk = async (abs, rel) => {
    let entries;
    try {
      entries = await readdir(abs, { withFileTypes: true });
    } catch {
      return;
    }
    for (const e of entries) {
      const childAbs = join(abs, e.name);
      const childRel = `${rel}/${e.name}`;
      if (e.isDirectory()) await walk(childAbs, childRel);
      // A loose ref is a 40-char sha plus a newline. Zero bytes is corruption,
      // not an empty branch — an empty branch has no ref file at all.
      else if ((await sizeOf(childAbs)) === 0) bad.push(childRel);
    }
  };
  await walk(headsRoot, ".git/refs/heads");
  return bad;
}

/**
 * Why `.next` is torn, or null when it looks healthy. First positive signal
 * wins — the reason is for the human reading the log, not an exhaustive audit.
 */
async function tornReason() {
  if (!existsSync(nextDir)) return null; // cold start; nothing to clean

  for (const name of REQUIRED_MANIFESTS) {
    const abs = join(nextDir, name);
    const size = await sizeOf(abs);
    if (size < 0) return `${DEV_DIST_DIR}/${name} is missing`;
    if (size === 0)
      return `${DEV_DIST_DIR}/${name} is zero-length (write caught mid-flight)`;
    try {
      JSON.parse(await readFile(abs, "utf8"));
    } catch {
      return `${DEV_DIST_DIR}/${name} is present but unparseable JSON`;
    }
  }

  for (const rel of OPTIONAL_JSON) {
    const abs = join(nextDir, rel);
    const size = await sizeOf(abs);
    if (size < 0) continue; // legitimately absent on this Next version
    if (size === 0) return `${DEV_DIST_DIR}/${rel} is zero-length`;
    try {
      JSON.parse(await readFile(abs, "utf8"));
    } catch {
      return `${DEV_DIST_DIR}/${rel} is present but unparseable JSON`;
    }
  }

  // Any zero-length file in the two directories Next writes during a build is
  // a partially-written tree, whatever its name.
  for (const rel of ["", "server"]) {
    const abs = rel ? join(nextDir, rel) : nextDir;
    let entries;
    try {
      entries = await readdir(abs, { withFileTypes: true });
    } catch {
      continue;
    }
    for (const e of entries) {
      if (!e.isFile()) continue;
      if ((await sizeOf(join(abs, e.name))) === 0) {
        return `${DEV_DIST_DIR}/${rel ? `${rel}/` : ""}${e.name} is zero-length`;
      }
    }
  }

  // Stale lock. Defensive: the Next version in this repo was not observed to
  // write a lock file into `.next`, so this branch normally never fires — but a
  // lock left behind by a killed process is exactly the state that strands a
  // dev server, and it costs one readdir to rule out. Only reachable when no
  // dev server is live (checked by the caller), so a lock here has no owner.
  for (const rel of ["", "cache"]) {
    const abs = rel ? join(nextDir, rel) : nextDir;
    let entries;
    try {
      entries = await readdir(abs, { withFileTypes: true });
    } catch {
      continue;
    }
    for (const e of entries) {
      if (e.isFile() && /(^\.lock$|\.lock$|^dev-lock$)/.test(e.name)) {
        return `stale lock ${`${DEV_DIST_DIR}/${rel ? `${rel}/` : ""}${e.name}`} with no dev server running`;
      }
    }
  }

  return null;
}

async function main() {
  // 1. Git refs — report, never repair.
  const badRefs = await corruptGitRefs();
  if (badRefs.length) {
    warn("");
    warn("  ZERO-LENGTH GIT REF DETECTED — NOT REPAIRING, THIS NEEDS A HUMAN");
    for (const r of badRefs) warn(`    ${r}`);
    warn("");
    warn("  This is the same unclean-death class that tears .next, but a ref is");
    warn("  not safe to rewrite unattended. Recover the sha yourself, e.g.:");
    warn("    git reflog            # find the last good commit");
    warn("    git update-ref refs/heads/main <sha>");
    warn("");
    warn("  Refusing to start dev. To start anyway: JARVIS_DEV_GUARD_FORCE=1 npm run dev");
    if (!FORCE) process.exit(1);
    warn("  JARVIS_DEV_GUARD_FORCE=1 set — continuing despite the corrupt ref.");
  }

  // 2. Never touch .next out from under a live server.
  const devPort = await resolveDevPort();
  if (await portIsLive(devPort)) {
    say(
      `a server is already listening on :${devPort} — leaving ${DEV_DIST_DIR} alone.`,
    );
    return;
  }

  // 3. Torn .next?
  const reason = await tornReason();
  if (!reason) {
    say(
      existsSync(nextDir)
        ? `${DEV_DIST_DIR} looks healthy — keeping it (a needless wipe costs a full recompile).`
        : `no ${DEV_DIST_DIR} yet — nothing to clean.`,
    );
    return;
  }

  say(`TORN ${DEV_DIST_DIR}: ${reason}`);
  say(
    `wiping ${DEV_DIST_DIR} so dev boots clean (this costs one cold recompile; the prod build in .next is untouched).`,
  );
  await rm(nextDir, { recursive: true, force: true });
  say("wiped.");
}

main().catch((e) => {
  // A bug in the guard must not be able to block the cockpit from starting.
  // The .next check is best-effort; the git-ref exit above is the only
  // deliberate blocker.
  warn(`guard failed, continuing to dev anyway: ${e?.message ?? e}`);
});
