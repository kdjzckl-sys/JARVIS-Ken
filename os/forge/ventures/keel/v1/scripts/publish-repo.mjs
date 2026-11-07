// Publishes Keel's tracked source into its OWN deploy repo, never JARVIS-Ken (brief decision 4:
// Vercel's GitHub app must never read the JARVIS repo, which holds the compass, CRM and client data).
//
//   node scripts/publish-repo.mjs                       dry run (default): what it would copy, commit, push
//   node scripts/publish-repo.mjs --apply               copy + commit, and push only if `origin` already exists
//   node scripts/publish-repo.mjs --target=C:/path      working copy (default C:/Users/lionelke/Downloads/keel-deploy)
//
// What it copies: ONLY `git ls-files os/forge/ventures/keel/v1` (tracked files), at the repo root, minus
// the agent briefs (internal JARVIS notes). Nothing untracked: no .env.local, no .keel-data, no node_modules.
// What it refuses: any file whose path or content looks like a secret (below), a working copy inside
// JARVIS, and an `origin` that is not kdjzckl-sys/keel-app. kdjzckl-sys/keel is a DIFFERENT, older
// project and is refused by name. It never creates a remote or a repo on GitHub, and never force-pushes.
import { execFileSync } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
import { pathToFileURL } from "node:url";

export const SUBDIR = "os/forge/ventures/keel/v1";
export const EXPECTED_REMOTE = "kdjzckl-sys/keel-app";
export const REFUSED_REMOTES = ["kdjzckl-sys/keel"];
export const DEFAULT_TARGET = "C:/Users/lionelke/Downloads/keel-deploy";

/** Agent briefs: JARVIS-internal planning notes, not part of the app. */
const INTERNAL = /^(BRIEF\.md|(STARK|ULTRON)-[A-Z0-9-]*BRIEF\.md)$/;

/** Path rules: env files other than the example, and the local database. */
export function secretPath(rel) {
  const parts = rel.split("/");
  const base = parts[parts.length - 1];
  if (parts.some((p) => p.startsWith(".keel-data"))) return "local database (.keel-data)";
  if (base.startsWith(".env") && base !== ".env.example") return "env file";
  return null;
}

const CONTENT_RULES = [
  ["Anthropic key (sk-ant-)", /sk-ant-[A-Za-z0-9_-]{8,}/],
  ["PEM private key", /-----BEGIN (?:[A-Z]+ )?PRIVATE KEY-----/],
  ["GitHub token (ghp_)", /ghp_[A-Za-z0-9]{20,}/],
  ["Google API key (AIza)", /AIza[0-9A-Za-z_-]{35}/],
];

/** The secret patterns a file's content trips, by name (never the match). */
export function secretContent(text) {
  return CONTENT_RULES.filter(([, re]) => re.test(text)).map(([name]) => name);
}

/** owner/repo from a GitHub remote URL (https or ssh), lower-case, no .git; null if not GitHub. */
export function parseRemote(url) {
  const m = /github\.com[:/]+([^/\s]+)\/([^/\s]+?)(?:\.git)?\/?$/i.exec(String(url).trim());
  return m ? `${m[1]}/${m[2]}`.toLowerCase() : null;
}

/** "ok", or why this origin is refused. kdjzckl-sys/keel is named first: it is the wrong project. */
export function checkRemote(url) {
  const slug = parseRemote(url);
  if (slug && REFUSED_REMOTES.includes(slug)) return `refused: ${slug} is a different project. Keel deploys from ${EXPECTED_REMOTE} only.`;
  if (slug !== EXPECTED_REMOTE) return `refused: origin is not ${EXPECTED_REMOTE}.`;
  return "ok";
}

/** True when `child` is `parent` or inside it. */
export function isInside(child, parent) {
  const rel = path.relative(path.resolve(parent), path.resolve(child));
  return rel === "" || (!rel.startsWith("..") && !path.isAbsolute(rel));
}

/** The tracked files to publish, as paths relative to the keel folder, plus what was left out. */
export function planFiles(tracked) {
  const prefix = `${SUBDIR}/`;
  const files = [];
  const internal = [];
  for (const t of tracked) {
    if (!t.startsWith(prefix)) continue;
    const rel = t.slice(prefix.length);
    if (INTERNAL.test(rel)) internal.push(rel);
    else files.push(rel);
  }
  return { files: files.sort(), internal: internal.sort() };
}

/** Every file that trips a rule: [rel, reason]. Reads each file once. */
export function scanFiles(root, files) {
  const hits = [];
  for (const rel of files) {
    const p = secretPath(rel);
    if (p) {
      hits.push([rel, p]);
      continue;
    }
    const names = secretContent(fs.readFileSync(path.join(root, rel), "latin1"));
    if (names.length) hits.push([rel, names.join(", ")]);
  }
  return hits;
}

function git(cwd, args) {
  return execFileSync("git", args, { cwd, encoding: "utf8", stdio: ["ignore", "pipe", "pipe"] });
}

function originOf(target) {
  if (!fs.existsSync(path.join(target, ".git"))) return null;
  try {
    return git(target, ["remote", "get-url", "origin"]).trim() || null;
  } catch {
    return null;
  }
}

function listCopied(dir, base = dir, out = []) {
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    if (e.name === ".git" && dir === base) continue;
    const p = path.join(dir, e.name);
    if (e.isDirectory()) listCopied(p, base, out);
    else out.push(path.relative(base, p).split(path.sep).join("/"));
  }
  return out;
}

function main() {
  const argv = process.argv.slice(2);
  const apply = argv.includes("--apply");
  const targetArg = argv.find((a) => a.startsWith("--target="));
  const target = path.resolve(targetArg ? targetArg.slice("--target=".length) : DEFAULT_TARGET);
  const say = (s) => console.log(`publish-repo: ${s}`);
  const stop = (s) => {
    console.error(`publish-repo: ${s}`);
    process.exit(1);
  };

  const top = git(process.cwd(), ["rev-parse", "--show-toplevel"]).trim();
  const keel = path.join(top, ...SUBDIR.split("/"));
  if (isInside(target, top)) stop(`the working copy must be outside the JARVIS repo (${top}).`);

  const tracked = git(top, ["ls-files", "-z", "--", SUBDIR]).split("\0").filter(Boolean);
  const { files, internal } = planFiles(tracked);
  if (files.length === 0) stop(`no tracked files under ${SUBDIR}.`);
  const missing = files.filter((f) => !fs.existsSync(path.join(keel, f)));
  if (missing.length) stop(`${missing.length} tracked file(s) are missing on disk (first: ${missing[0]}). Commit or restore them first.`);
  const hits = scanFiles(keel, files);
  if (hits.length) {
    for (const [rel, why] of hits) console.error(`  ${rel}: ${why}`);
    stop(`${hits.length} file(s) look like secrets; nothing copied.`);
  }
  const bytes = files.reduce((n, f) => n + fs.statSync(path.join(keel, f)).size, 0);

  const exists = fs.existsSync(target);
  const isRepo = exists && fs.existsSync(path.join(target, ".git"));
  const origin = originOf(target);
  const remoteVerdict = origin === null ? null : checkRemote(origin);
  if (remoteVerdict && remoteVerdict !== "ok") stop(remoteVerdict);
  const stale = isRepo ? listCopied(target).filter((f) => !files.includes(f)) : [];

  say(`${apply ? "APPLY" : "DRY RUN (nothing written; --apply to write)"}`);
  say(`source: ${SUBDIR} at ${top}`);
  say(`${files.length} tracked files, ${(bytes / 1024).toFixed(0)} KiB; secret scan clean (paths + sk-ant-, private keys, ghp_, AIza)`);
  say(`left out (agent briefs): ${internal.length ? internal.join(", ") : "none"}`);
  say(`target: ${target} (${!exists ? "does not exist: would be created" : isRepo ? "existing git working copy" : "exists, not a git repo: would git init"})`);
  if (stale.length) say(`would delete ${stale.length} file(s) no longer tracked (first: ${stale[0]})`);
  say(isRepo ? "would commit the changes" : "would git init (branch main) and make the first commit");
  say(
    origin === null
      ? `no origin: would NOT push. Kenneth adds it once: git -C "${target}" remote add origin https://github.com/${EXPECTED_REMOTE}.git`
      : `origin is ${EXPECTED_REMOTE}: would push main (never --force)`,
  );
  if (!apply) return;

  fs.mkdirSync(target, { recursive: true });
  for (const f of stale) fs.rmSync(path.join(target, f));
  for (const f of files) {
    const to = path.join(target, f);
    fs.mkdirSync(path.dirname(to), { recursive: true });
    fs.copyFileSync(path.join(keel, f), to);
  }
  if (!isRepo) git(target, ["init", "-b", "main"]);
  git(target, ["add", "-A"]);
  const head = git(top, ["rev-parse", "--short", "HEAD"]).trim();
  const status = git(target, ["status", "--porcelain"]).trim();
  if (status) {
    git(target, ["commit", "-m", `keel: publish ${SUBDIR} at JARVIS ${head}`]);
    say("committed");
  } else say("nothing changed; no commit");
  if (origin !== null && checkRemote(origin) === "ok") {
    git(target, ["push", "origin", "HEAD:main"]);
    say(`pushed to ${EXPECTED_REMOTE}`);
  } else say("not pushed (no origin)");
}

if (process.argv[1] && import.meta.url === pathToFileURL(path.resolve(process.argv[1])).href) main();
