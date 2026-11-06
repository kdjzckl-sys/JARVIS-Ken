import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { describe, expect, it } from "vitest";
import { KEEL_PACKAGE_NAME, keelPackageRoot, resolvePgliteDir } from "@/lib/db/datadir";

// ultron V11-13 / T6: local data (PGlite pages: mail headers, bodies inside the 24 h window, drafts,
// profile facts) lives only where the keel .gitignore covers it. The JARVIS root ignores none of it
// and auto-commits untracked files, so a mis-rooted launch must refuse, not write.

const root = process.cwd();

describe("local data stays inside the keel package (V11-13)", () => {
  it("refuses any working directory that isn't the keel package", () => {
    const tmp = fs.mkdtempSync(path.join(os.tmpdir(), "keel-cwd-"));
    try {
      expect(() => keelPackageRoot(tmp)).toThrow(/not the keel-v1 package/);
      fs.writeFileSync(path.join(tmp, "package.json"), JSON.stringify({ name: "jarvis" }));
      expect(() => keelPackageRoot(tmp)).toThrow(/not the keel-v1 package/);
      expect(() => resolvePgliteDir(".keel-data", tmp)).toThrow(/not the keel-v1 package/);
    } finally {
      fs.rmSync(tmp, { recursive: true, force: true });
    }
    expect(keelPackageRoot(root)).toBe(root);
    expect(KEEL_PACKAGE_NAME).toBe(JSON.parse(fs.readFileSync(path.join(root, "package.json"), "utf8")).name);
  });

  it("accepts only .keel-data or .keel-data-<name> directly inside the package", () => {
    expect(resolvePgliteDir(".keel-data", root)).toBe(path.join(root, ".keel-data"));
    expect(resolvePgliteDir(".keel-data-test", root)).toBe(path.join(root, ".keel-data-test"));
    for (const bad of ["../.keel-data", "../../../../.keel-data", "data", "sub/.keel-data", ".keel-datax", ".keel-data/inner", path.join(os.tmpdir(), ".keel-data")]) {
      expect(() => resolvePgliteDir(bad, root), bad).toThrow(/KEEL_PGLITE_DIR/);
    }
  });

  it("every name it accepts, and its lock, is covered by the keel .gitignore", () => {
    const gi = fs.readFileSync(path.join(root, ".gitignore"), "utf8").split(/\r?\n/);
    for (const rule of [".keel-data/", ".keel-data-*/", ".keel-data*.lock", ".env*.local"]) expect(gi).toContain(rule);
  });

  // ultron R-3: the belt in the JARVIS root .gitignore, for if the package guard ever regresses.
  // Skipped only where there is no JARVIS root above the package (the mutation runner's temp copy).
  const jarvisGitignore = path.resolve(root, "..", "..", "..", "..", "..", ".gitignore");
  it.skipIf(!fs.existsSync(path.join(path.dirname(jarvisGitignore), "compass.md")))(
    "the JARVIS root .gitignore also ignores every .keel-data dir and lock, anywhere in the tree (R-3)",
    () => {
      const gi = fs.readFileSync(jarvisGitignore, "utf8").split(/\r?\n/);
      expect(gi).toContain("**/.keel-data*/");
      expect(gi).toContain("**/.keel-data*.lock");
    },
  );
});
