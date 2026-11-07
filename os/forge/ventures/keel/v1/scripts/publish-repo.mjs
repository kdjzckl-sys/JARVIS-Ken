// Publishes Keel's tracked source into its OWN deploy repo, never JARVIS-Ken (brief decision 4:
// Vercel's GitHub app must never read the JARVIS repo, which holds the compass, CRM and client data).
//
//   node scripts/publish-repo.mjs                       dry run (default): what it would copy, commit, push
//   node scripts/publish-repo.mjs --apply               copy + commit, and push only if `origin` already exists
//   node scripts/publish-repo.mjs --target=C:/path      working copy (default C:/Users/lionelke/Downloads/keel-deploy)
//
// What it copies: ONLY `git ls-files os/forge/ventures/keel/v1` (tracked files), at the repo root, minus
// the agent briefs (internal JARVIS notes). Nothing untracked: no .env.local, no .keel-data, no node_modules.
// What it refuses (ultron 2026-11-07 P2-1):
//   * any file whose path or content looks like a secret (below);
//   * a working copy inside JARVIS, or one that exists, is not a git repo and is not empty (its files would
//     be committed unscanned);
//   * any URL git would use for `origin` that is not kdjzckl-sys/keel-app: the fetch URL AND every push URL,
//     as `git remote get-url` reports them (it expands insteadOf and pushInsteadOf). kdjzckl-sys/keel is a
//     DIFFERENT, older project and is refused by name;
//   * a commit whose index is not exactly the tracked file list.
// It never creates a remote or a repo on GitHub, and never force-pushes.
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

/** Path rules: env files other than the example, Worker secrets, wrangler state, the local database. */
export function secretPath(rel) {
  const parts = rel.split("/").map((p) => p.toLowerCase());
  const base = parts[parts.length - 1];
  if (parts.some((p) => p.startsWith(".keel-data"))) return "local database (.keel-data)";
  if (parts.includes(".wrangler")) return "wrangler state (.wrangler)";
  if (base.startsWith(".env") && base !== ".env.example") return "env file";
  if (base.endsWith(".env")) return "env file (*.env)";
  if (base.startsWith(".dev.vars")) return "Worker secrets file (.dev.vars)";
  return null;
}

const CONTENT_RULES = [
  ["Anthropic key (sk-ant-)", /sk-ant-[A-Za-z0-9_-]{8,}/],
  ["PEM private key", /-----BEGIN (?:[A-Z]+ )?PRIVATE KEY-----/],
  ["GitHub token (ghp_)", /ghp_[A-Za-z0-9]{20,}/],
  ["Google API key (AIza)", /AIza[0-9A-Za-z_-]{35}/],
  ["Google OAuth client secret (GOCSPX-)", /GOCSPX-[A-Za-z0-9_-]{10,}/],
  ["Postgres URL with a password", /postgres(?:ql)?:\/\/[^\s:@/'"`]+:[^\s@/'"`]{4,}@/i],
  ["Neon password (npg_)", /npg_[A-Za-z0-9]{8,}/],
];

/** The secret patterns a file's content trips, by name (never the match). */
export function secretContent(text) {
  return CONTENT_RULES.filter(([, re]) => re.test(text)).map(([name]) => name);
}

/**
 * owner/repo from a GitHub remote URL, lower-case, no .git; null for anything else. Parsed, not searched:
 * only the three GitHub forms, anchored at the host, so `https://evil.example/github.com/x/y` is null.
 */
export function parseRemote(url) {
  const m = /^(?:https:\/\/github\.com\/|git@github\.com:|ssh:\/\/git@github\.com\/)([A-Za-z0-9-]+)\/([A-Za-z0-9._-]+?)(?:\.git)?\/?$/i.exec(String(url).trim());
  return m ? `${m[1]}/${m[2]}`.toLowerCase() : null;
}

/** "ok", or why this origin URL is refused. kdjzckl-sys/keel is named first: it is the wrong project. */
export function checkRemote(url) {
  const slug = parseRemote(url);
  if (slug && REFUSED_REMOTES.includes(slug)) return `refused: ${slug} is a different project. Keel deploys from ${EXPECTED_REMOTE} only.`;
  if (slug !== EXPECTED_REMOTE) return `refused: origin is not ${EXPECTED_REMOTE}.`;
  return "ok";
}

/** "ok" only when there is at least one URL and every one passes; otherwise the first refusal. */
export function checkRemotes(urls) {
  if (urls.length === 0) return "refused: origin has no URL.";
  for (const u of urls) {
    const v = checkRemote(u);
    if (v !== "ok") return v;
  }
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

/** A refusal: nothing was pushed, and the message says whether anything was committed. */
export class PublishStop extends Error {}

function git(cwd, args) {
  return execFileSync("git", args, { cwd, encoding: "utf8", stdio: ["ignore", "pipe", "pipe"] });
}

/**
 * Every URL git will use for `origin` in the target: the fetch URL, then each push URL. `get-url` expands
 * insteadOf and pushInsteadOf, and `--push --all` lists every remote.origin.pushurl (or the fetch URLs when
 * none is set), which is exactly what `git push origin` sends to. [] when there is no repo or no origin.
 */
export function originUrls(target, run = git) {
  if (!fs.existsSync(path.join(target, ".git"))) return [];
  let fetchUrl;
  try {
    fetchUrl = run(target, ["remote", "get-url", "origin"]).trim();
  } catch {
    return []; // no origin
  }
  const pushUrls = run(target, ["remote", "get-url", "--push", "--all", "origin"])
    .split(/\r?\n/)
    .map((s) => s.trim())
    .filter(Boolean);
  return [fetchUrl, ...pushUrls];
}

/** What the target folder is, and why it can't be used (null when it can). */
export function inspectTarget(target) {
  const exists = fs.existsSync(target);
  if (exists && !fs.statSync(target).isDirectory()) return { exists, isRepo: false, problem: `${target} exists and is not a folder.` };
  const isRepo = exists && fs.existsSync(path.join(target, ".git"));
  const entries = exists && !isRepo ? fs.readdirSync(target) : [];
  if (entries.length > 0) {
    return {
      exists,
      isRepo,
      problem: `${target} exists, is not a git repo and is not empty (${entries.length} entr${entries.length === 1 ? "y" : "ies"}, first: ${entries[0]}); pick an empty folder.`,
    };
  }
  return { exists, isRepo, problem: null };
}

/** null when the index is exactly `files`; otherwise what is extra or missing. */
export function indexProblem(staged, files) {
  const want = new Set(files);
  const have = new Set(staged);
  const extra = staged.filter((f) => !want.has(f));
  const missing = files.filter((f) => !have.has(f));
  if (extra.length) return `${extra.length} file(s) staged that are not tracked keel files (first: ${extra[0]})`;
  if (missing.length) return `${missing.length} tracked keel file(s) not staged (first: ${missing[0]}; an ignore rule in the target?)`;
  return null;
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

/**
 * Everything after the source scan: check the target and every origin URL, then (with apply) copy, stage,
 * check the index, commit, re-check the URLs and push. Throws PublishStop on any refusal. `run` is git.
 */
export function publishTo({ keel, files, target, apply, head, run = git, say = () => {} }) {
  const t = inspectTarget(target);
  if (t.problem) throw new PublishStop(t.problem);
  const urls = originUrls(target, run);
  if (urls.length) {
    const v = checkRemotes(urls);
    if (v !== "ok") throw new PublishStop(v);
  }
  const stale = t.isRepo ? listCopied(target).filter((f) => !files.includes(f)) : [];

  say(`target: ${target} (${!t.exists ? "does not exist: would be created" : t.isRepo ? "existing git working copy" : "exists, empty, not a git repo: would git init"})`);
  if (stale.length) say(`would delete ${stale.length} file(s) no longer tracked (first: ${stale[0]})`);
  say(t.isRepo ? "would commit the changes" : "would git init (branch main) and make the first commit");
  say(
    urls.length === 0
      ? `no origin: would NOT push. Kenneth adds it once: git -C "${target}" remote add origin https://github.com/${EXPECTED_REMOTE}.git`
      : `origin is ${EXPECTED_REMOTE} (${urls.length} URL(s) checked, fetch + push): would push main (never --force)`,
  );
  if (!apply) return { committed: false, pushed: false };

  fs.mkdirSync(target, { recursive: true });
  for (const f of stale) fs.rmSync(path.join(target, f));
  for (const f of files) {
    const to = path.join(target, f);
    fs.mkdirSync(path.dirname(to), { recursive: true });
    fs.copyFileSync(path.join(keel, f), to);
  }
  if (!t.isRepo) run(target, ["init", "-b", "main"]);
  run(target, ["add", "-A"]);
  const staged = run(target, ["ls-files", "-z"]).split("\0").filter(Boolean);
  const bad = indexProblem(staged, files);
  if (bad) throw new PublishStop(`${bad}; nothing committed.`);
  let committed = false;
  if (run(target, ["status", "--porcelain"]).trim()) {
    run(target, ["commit", "-m", `keel: publish ${SUBDIR} at JARVIS ${head}`]);
    committed = true;
    say("committed");
  } else say("nothing changed; no commit");
  if (urls.length === 0) {
    say("not pushed (no origin)");
    return { committed, pushed: false };
  }
  // Read again right before the push: the commit ran the target's own hooks, which can rewrite its config.
  const again = originUrls(target, run);
  const v = checkRemotes(again);
  if (v !== "ok") throw new PublishStop(`${v} ${committed ? "Committed locally" : "Nothing new committed"}, NOT pushed.`);
  run(target, ["push", "origin", "HEAD:main"]);
  say(`pushed to ${EXPECTED_REMOTE}`);
  return { committed, pushed: true };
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

  say(`${apply ? "APPLY" : "DRY RUN (nothing written; --apply to write)"}`);
  say(`source: ${SUBDIR} at ${top}`);
  say(
    `${files.length} tracked files, ${(bytes / 1024).toFixed(0)} KiB; secret scan clean (paths: env files, .dev.vars, .wrangler, .keel-data; content: ${CONTENT_RULES.length} rules)`,
  );
  say(`left out (agent briefs): ${internal.length ? internal.join(", ") : "none"}`);
  const head = git(top, ["rev-parse", "--short", "HEAD"]).trim();
  try {
    publishTo({ keel, files, target, apply, head, say });
  } catch (err) {
    if (err instanceof PublishStop) stop(err.message);
    throw err;
  }
}

if (process.argv[1] && import.meta.url === pathToFileURL(path.resolve(process.argv[1])).href) main();
