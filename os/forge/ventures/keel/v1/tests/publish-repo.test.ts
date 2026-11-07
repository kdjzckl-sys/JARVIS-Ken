import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { afterAll, describe, expect, it } from "vitest";
import {
  DEFAULT_TARGET,
  EXPECTED_REMOTE,
  type GitRun,
  PublishStop,
  SUBDIR,
  checkRemote,
  checkRemotes,
  indexProblem,
  inspectTarget,
  isInside,
  originUrls,
  parseRemote,
  planFiles,
  publishTo,
  scanFiles,
  secretContent,
  secretPath,
} from "../scripts/publish-repo.mjs";

// scripts/publish-repo.mjs: Keel ships from its own repo (kdjzckl-sys/keel-app), never from JARVIS and
// never to kdjzckl-sys/keel (a different project). Fixtures that look like secrets are built by
// concatenation, so this file never trips the scanner it tests.

const TMP = fs.mkdtempSync(path.join(os.tmpdir(), "keel-publish-"));
afterAll(() => fs.rmSync(TMP, { recursive: true, force: true }));

describe("the remote", () => {
  it("only kdjzckl-sys/keel-app, in any URL form; kdjzckl-sys/keel is refused by name", () => {
    expect(EXPECTED_REMOTE).toBe("kdjzckl-sys/keel-app");
    for (const ok of [
      "https://github.com/kdjzckl-sys/keel-app.git",
      "https://github.com/kdjzckl-sys/keel-app",
      "git@github.com:kdjzckl-sys/keel-app.git",
      "https://github.com/KDJZCKL-SYS/Keel-App.git/",
    ]) {
      expect(checkRemote(ok), ok).toBe("ok");
    }
    for (const wrong of ["https://github.com/kdjzckl-sys/keel.git", "git@github.com:kdjzckl-sys/keel.git", "https://github.com/kdjzckl-sys/keel"]) {
      expect(parseRemote(wrong)).toBe("kdjzckl-sys/keel");
      expect(checkRemote(wrong), wrong).toMatch(/^refused: kdjzckl-sys\/keel is a different project/);
    }
    for (const other of [
      "https://github.com/kdjzckl-sys/JARVIS-Ken.git",
      "https://github.com/someone/keel-app.git",
      "https://github.com/kdjzckl-sys/keel-app-old.git",
      "https://gitlab.com/kdjzckl-sys/keel-app.git",
      "",
    ]) {
      expect(checkRemote(other), other).toMatch(/^refused/);
    }
  });

  // ultron P2-1 (1): the match is parsed and anchored at the host, never a substring search.
  it("refuses a lookalike that only contains github.com/kdjzckl-sys/keel-app somewhere in it", () => {
    expect(checkRemote("ssh://git@github.com/kdjzckl-sys/keel-app.git")).toBe("ok");
    for (const evil of [
      "https://evil.example/github.com/kdjzckl-sys/keel-app",
      "https://notgithub.com/kdjzckl-sys/keel-app.git",
      "file:///C:/tmp/github.com/kdjzckl-sys/keel-app",
      "C:/tmp/github.com/kdjzckl-sys/keel-app",
      "git@evil.example:github.com/kdjzckl-sys/keel-app.git",
      "https://github.com.evil.example/kdjzckl-sys/keel-app.git",
      "https://user:token@github.com/kdjzckl-sys/keel-app.git",
      "https://github.com/kdjzckl-sys/keel-app.git\nhttps://evil.example/x",
    ]) {
      expect(parseRemote(evil), evil).toBeNull();
      expect(checkRemote(evil), evil).toBe(`refused: origin is not ${EXPECTED_REMOTE}.`);
    }
  });

  it("checkRemotes passes only when there is a URL and every one passes", () => {
    const ok = "https://github.com/kdjzckl-sys/keel-app.git";
    expect(checkRemotes([ok, ok, "git@github.com:kdjzckl-sys/keel-app.git"])).toBe("ok");
    expect(checkRemotes([])).toMatch(/^refused/);
    expect(checkRemotes([ok, "https://github.com/kdjzckl-sys/keel.git"])).toMatch(/kdjzckl-sys\/keel is a different project/);
    expect(checkRemotes(["https://evil.example/github.com/kdjzckl-sys/keel-app", ok])).toMatch(/^refused: origin is not/);
  });
});

// A git that answers like the real one for the commands publishTo runs, and records every call.
function fakeGit(o: { fetch?: string | null; push?: string[] | (() => string[]); staged?: (files: string[]) => string[]; dirty?: boolean } = {}) {
  const calls: string[] = [];
  const run: GitRun = (_cwd, args) => {
    const k = args.join(" ");
    calls.push(k);
    if (k === "remote get-url origin") {
      if (o.fetch === null || o.fetch === undefined) throw new Error("error: No such remote 'origin'");
      return `${o.fetch}\n`;
    }
    if (k === "remote get-url --push --all origin") {
      const p = typeof o.push === "function" ? o.push() : (o.push ?? [o.fetch!]);
      return `${p.join("\n")}\n`;
    }
    if (k === "ls-files -z") return `${(o.staged ?? ((f) => f))(FILES).join("\0")}\0`;
    if (k === "status --porcelain") return o.dirty === false ? "" : " M package.json\n";
    return "";
  };
  return { calls, run };
}

const FILES = ["app/page.tsx", "package.json"];
const KEEL_SRC = path.join(TMP, "src");
fs.mkdirSync(path.join(KEEL_SRC, "app"), { recursive: true });
fs.writeFileSync(path.join(KEEL_SRC, "app", "page.tsx"), "export default function P() { return null; }\n");
fs.writeFileSync(path.join(KEEL_SRC, "package.json"), '{"name":"keel-v1"}\n');
let n = 0;
/** A fresh target path under TMP: "none" (absent), "empty", "repo" (has .git) or "dirty" (stray file, no .git). */
function target(kind: "none" | "empty" | "repo" | "dirty"): string {
  const t = path.join(TMP, `target-${kind}-${n++}`);
  if (kind === "none") return t;
  fs.mkdirSync(t);
  if (kind === "repo") fs.mkdirSync(path.join(t, ".git"));
  if (kind === "dirty") fs.writeFileSync(path.join(t, "notes-with-a-key.txt"), "unscanned\n");
  return t;
}
const KEEL_APP = "https://github.com/kdjzckl-sys/keel-app.git";
const publish = (t: string, g: ReturnType<typeof fakeGit>, apply = true) =>
  publishTo({ keel: KEEL_SRC, files: FILES, target: t, apply, head: "abc1234", run: g.run });
const stopOf = (fn: () => unknown): PublishStop => {
  try {
    fn();
  } catch (err) {
    if (err instanceof PublishStop) return err;
    throw err;
  }
  throw new Error("expected a PublishStop");
};

describe("every URL git will push to (ultron P2-1 (1))", () => {
  it("originUrls reads the fetch URL and every push URL, through get-url (which expands insteadOf and pushInsteadOf)", () => {
    const g = fakeGit({ fetch: KEEL_APP, push: [KEEL_APP, "https://github.com/kdjzckl-sys/keel.git"] });
    expect(originUrls(target("repo"), g.run)).toEqual([KEEL_APP, KEEL_APP, "https://github.com/kdjzckl-sys/keel.git"]);
    expect(g.calls).toEqual(["remote get-url origin", "remote get-url --push --all origin"]);
    // No repo, or no origin: no URL, so nothing is ever pushed.
    expect(originUrls(target("empty"), fakeGit({ fetch: KEEL_APP }).run)).toEqual([]);
    expect(originUrls(target("repo"), fakeGit({ fetch: null }).run)).toEqual([]);
  });

  it("a pushurl (or pushInsteadOf) to kdjzckl-sys/keel behind a keel-app fetch URL: refused before anything is written", () => {
    for (const apply of [false, true]) {
      const t = target("repo");
      const g = fakeGit({ fetch: KEEL_APP, push: ["https://github.com/kdjzckl-sys/keel.git"] });
      expect(stopOf(() => publish(t, g, apply)).message).toMatch(/^refused: kdjzckl-sys\/keel is a different project/);
      expect(g.calls.filter((c) => /^(add|commit|push|init)\b/.test(c))).toEqual([]);
      expect(fs.readdirSync(t)).toEqual([".git"]);
    }
  });

  it("a second push URL to a lookalike host is refused too", () => {
    const t = target("repo");
    const g = fakeGit({ fetch: KEEL_APP, push: [KEEL_APP, "https://evil.example/github.com/kdjzckl-sys/keel-app"] });
    expect(stopOf(() => publish(t, g)).message).toMatch(/^refused: origin is not/);
    expect(g.calls.some((c) => c.startsWith("push"))).toBe(false);
  });

  it("all URLs keel-app: copies, commits, re-reads the URLs, pushes main once, never --force", () => {
    const t = target("repo");
    const g = fakeGit({ fetch: KEEL_APP, push: [KEEL_APP, "git@github.com:kdjzckl-sys/keel-app.git"] });
    expect(publish(t, g)).toEqual({ committed: true, pushed: true });
    expect(g.calls.filter((c) => c === "remote get-url --push --all origin")).toHaveLength(2);
    expect(g.calls.filter((c) => c.startsWith("push"))).toEqual(["push origin HEAD:main"]);
    expect(g.calls.join("\n")).not.toMatch(/--force|-f\b|\+HEAD/);
    expect(fs.readFileSync(path.join(t, "package.json"), "utf8")).toContain("keel-v1");
  });

  it("a push URL that changes between the check and the push (a commit hook): committed locally, not pushed", () => {
    const t = target("repo");
    let reads = 0;
    const g = fakeGit({ fetch: KEEL_APP, push: () => (++reads === 1 ? [KEEL_APP] : ["https://github.com/kdjzckl-sys/keel.git"]) });
    expect(stopOf(() => publish(t, g)).message).toMatch(/different project.*Committed locally, NOT pushed\./);
    expect(g.calls.some((c) => c.startsWith("push"))).toBe(false);
  });

  it("no origin: commits and does not push", () => {
    const g = fakeGit({ fetch: null });
    expect(publish(target("none"), g)).toEqual({ committed: true, pushed: false });
    expect(g.calls.some((c) => c.startsWith("push"))).toBe(false);
    expect(g.calls).toContain("init -b main");
  });
});

describe("the target folder (ultron P2-1 (2))", () => {
  it("one that exists, is not a repo and is not empty is refused, in a dry run too, and nothing is copied or staged", () => {
    for (const apply of [false, true]) {
      const t = target("dirty");
      const g = fakeGit({ fetch: null });
      expect(stopOf(() => publish(t, g, apply)).message).toMatch(/exists, is not a git repo and is not empty \(1 entry, first: notes-with-a-key\.txt\)/);
      expect(g.calls).toEqual([]);
      expect(fs.readdirSync(t)).toEqual(["notes-with-a-key.txt"]);
    }
  });

  it("a missing folder or an empty one is fine; a file where the folder should be is refused", () => {
    expect(inspectTarget(target("none"))).toEqual({ exists: false, isRepo: false, problem: null });
    expect(inspectTarget(target("empty"))).toEqual({ exists: true, isRepo: false, problem: null });
    expect(inspectTarget(target("repo"))).toEqual({ exists: true, isRepo: true, problem: null });
    const file = path.join(TMP, `a-file-${n++}`);
    fs.writeFileSync(file, "x");
    expect(inspectTarget(file).problem).toMatch(/is not a folder/);
    const g = fakeGit({ fetch: null });
    expect(publish(target("empty"), g)).toEqual({ committed: true, pushed: false });
  });
});

describe("the index before the commit (ultron P2-1 (2))", () => {
  it("indexProblem: exact match passes; an extra or a missing file names the first one", () => {
    expect(indexProblem(["b", "a"], ["a", "b"])).toBeNull();
    expect(indexProblem(["a", "b", "keel-prod.env"], ["a", "b"])).toBe("1 file(s) staged that are not tracked keel files (first: keel-prod.env)");
    expect(indexProblem(["a"], ["a", "b"])).toMatch(/^1 tracked keel file\(s\) not staged \(first: b;/);
  });

  it("a stray file staged next to the keel files: nothing committed, nothing pushed", () => {
    const t = target("repo");
    const g = fakeGit({ fetch: KEEL_APP, staged: (f) => [...f, "keel-prod.env"] });
    expect(stopOf(() => publish(t, g)).message).toBe("1 file(s) staged that are not tracked keel files (first: keel-prod.env); nothing committed.");
    expect(g.calls.some((c) => c.startsWith("commit") || c.startsWith("push"))).toBe(false);
  });

  it("a keel file the target's ignore rules dropped: nothing committed", () => {
    const g = fakeGit({ fetch: null, staged: (f) => f.slice(1) });
    expect(stopOf(() => publish(target("none"), g)).message).toMatch(/not staged \(first: app\/page\.tsx;.*nothing committed\.$/);
    expect(g.calls.some((c) => c.startsWith("commit"))).toBe(false);
  });
});

describe("what gets copied", () => {
  it("tracked files under the keel folder only, at the repo root, minus the agent briefs", () => {
    const { files, internal } = planFiles([
      `${SUBDIR}/package.json`,
      `${SUBDIR}/app/page.tsx`,
      `${SUBDIR}/DEPLOY-READY.md`,
      `${SUBDIR}/STARK-DEPLOY-PREP-BRIEF.md`,
      `${SUBDIR}/ULTRON-GATE-BRIEF.md`,
      `${SUBDIR}/BRIEF.md`,
      "compass.md",
      "os/forge/ventures/keel/brand/BRAND.md",
      "os/forge/ventures/keel/v1-old/x.ts",
    ]);
    expect(files).toEqual(["DEPLOY-READY.md", "app/page.tsx", "package.json"]);
    expect(internal).toEqual(["BRIEF.md", "STARK-DEPLOY-PREP-BRIEF.md", "ULTRON-GATE-BRIEF.md"]);
  });

  it("the working copy must sit outside JARVIS (the default does)", () => {
    expect(isInside("C:/Users/lionelke/Downloads/JARVIS/keel-deploy", "C:/Users/lionelke/Downloads/JARVIS")).toBe(true);
    expect(isInside("C:/Users/lionelke/Downloads/JARVIS", "C:/Users/lionelke/Downloads/JARVIS")).toBe(true);
    expect(isInside(DEFAULT_TARGET, "C:/Users/lionelke/Downloads/JARVIS")).toBe(false);
    expect(isInside("C:/Users/lionelke/Downloads/JARVIS-other", "C:/Users/lionelke/Downloads/JARVIS")).toBe(false);
  });
});

describe("the secret scan", () => {
  it("refuses env files (except .env.example) and the local database by path", () => {
    for (const p of [".env", ".env.local", "app/.env.production", ".keel-data/base/1", "x/.keel-data-2/y", ".keel-data.lock"]) {
      expect(secretPath(p), p).not.toBeNull();
    }
    for (const p of [".env.example", "lib/config.ts", "docs/env.md", "app/environment.ts"]) expect(secretPath(p), p).toBeNull();
  });

  // ultron P2-1 (3): the files this pass's own steps create.
  it("refuses *.env (keel-prod.env), .dev.vars* and anything under .wrangler/, in any case", () => {
    expect(secretPath("keel-prod.env")).toBe("env file (*.env)");
    expect(secretPath("deploy/KEEL-PROD.ENV")).toBe("env file (*.env)");
    expect(secretPath("deploy/cron-worker/.dev.vars")).toBe("Worker secrets file (.dev.vars)");
    expect(secretPath("deploy/cron-worker/.dev.vars.production")).toBe("Worker secrets file (.dev.vars)");
    expect(secretPath(".wrangler/x")).toBe("wrangler state (.wrangler)");
    expect(secretPath("deploy/cron-worker/.wrangler/state/v3/d1/db.sqlite")).toBe("wrangler state (.wrangler)");
    expect(secretPath(".env.production")).toBe("env file");
    for (const p of ["deploy/cron-worker/wrangler.toml", "deploy/cron-worker/README.md", "docs/dev.vars.md", "lib/envelope.ts", "x.environment"]) {
      expect(secretPath(p), p).toBeNull();
    }
  });

  it("refuses the four key shapes by content and names the rule, never the match", () => {
    const fakes: Array<[string, string]> = [
      ["sk-" + "ant-api03-" + "x".repeat(24), "Anthropic key (sk-ant-)"],
      ["-----BEGIN " + "PRIVATE KEY-----\nMIIE", "PEM private key"],
      ["-----BEGIN RSA " + "PRIVATE KEY-----", "PEM private key"],
      ["-----BEGIN OPENSSH " + "PRIVATE KEY-----", "PEM private key"],
      ["gh" + "p_" + "A".repeat(36), "GitHub token (ghp_)"],
      ["AI" + "za" + "B".repeat(35), "Google API key (AIza)"],
    ];
    for (const [text, rule] of fakes) expect(secretContent(`const k = "${text}";`), rule).toEqual([rule]);
    // A public certificate is not a private key.
    expect(secretContent("-----BEGIN CERTIFICATE-----\nMIIF")).toEqual([]);
    expect(secretContent("ANTHROPIC_API_KEY= // sk-ant- prefix only")).toEqual([]);
  });

  // ultron P2-1 (3): the Google secret and the Neon password, the two values keel-prod.env carries that no rule caught.
  it("refuses GOCSPX-, a postgres URL with a password, and npg_; passes the same words without a value", () => {
    const fakes: Array<[string, string]> = [
      ["GOCSPX" + "-" + "a1B2c3D4e5F6g7H8i9J0kLmN", "Google OAuth client secret (GOCSPX-)"],
      ["postgres" + "ql://keel_owner:" + "s3cretpass" + "@ep-x-pooler.us-east-1.aws.neon.tech/keel", "Postgres URL with a password"],
      ["postgres" + "://u:" + "abcd" + "@localhost:5432/db", "Postgres URL with a password"],
      ["POSTGRES" + "QL://u:" + "abcd1234" + "@h/db", "Postgres URL with a password"],
      ["np" + "g_" + "AbCdEf123456", "Neon password (npg_)"],
    ];
    for (const [text, rule] of fakes) expect(secretContent(`DATABASE_URL="${text}"`), rule).toEqual([rule]);
    // The Neon string Kenneth pastes carries both the URL password and the npg_ value: two rules, both named.
    expect(secretContent("postgresql://keel_owner:" + "np" + "g_AbCdEf123456" + "@ep-x.neon.tech/keel")).toEqual([
      "Postgres URL with a password",
      "Neon password (npg_)",
    ]);
    for (const clean of [
      "GOCSPX- is the prefix of a Google client secret",
      "postgresql://keel_owner@ep-x-pooler.us-east-1.aws.neon.tech/keel",
      "postgres://localhost:5432/keel",
      "postgresql://keel_owner:pw@ep-x-pooler.us-east-1.aws.neon.tech/keel",
      "a Neon password starts npg_",
      "DATABASE_URL=",
    ]) {
      expect(secretContent(clean), clean).toEqual([]);
    }
  });

  it("keel/v1/.gitignore ignores the files this pass creates and keeps .env.example tracked", () => {
    const lines = fs.readFileSync(path.join(process.cwd(), ".gitignore"), "utf8").split(/\r?\n/).map((l) => l.trim());
    for (const l of [".env.*", "!.env.example", "*.env", ".dev.vars*", ".wrangler/"]) expect(lines, l).toContain(l);
    // A negation only works after the rule it undoes.
    expect(lines.indexOf("!.env.example")).toBeGreaterThan(lines.indexOf(".env.*"));
  });

  it("scanFiles reports each offending file with its reason, and passes clean ones", () => {
    fs.mkdirSync(path.join(TMP, "lib"), { recursive: true });
    fs.writeFileSync(path.join(TMP, "lib", "ok.ts"), "export const x = 1;\n");
    fs.writeFileSync(path.join(TMP, "lib", "leak.ts"), `export const k = "${"sk-" + "ant-" + "y".repeat(20)}";\n`);
    fs.writeFileSync(path.join(TMP, ".env.local"), "X=1\n");
    const hits = scanFiles(TMP, ["lib/ok.ts", "lib/leak.ts", ".env.local"]);
    expect(hits).toEqual([
      ["lib/leak.ts", "Anthropic key (sk-ant-)"],
      [".env.local", "env file"],
    ]);
  });
});
