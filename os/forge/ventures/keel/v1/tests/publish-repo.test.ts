import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { afterAll, describe, expect, it } from "vitest";
import {
  DEFAULT_TARGET,
  EXPECTED_REMOTE,
  SUBDIR,
  checkRemote,
  isInside,
  parseRemote,
  planFiles,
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
