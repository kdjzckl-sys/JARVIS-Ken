import { spawnSync } from "node:child_process";
import { X509Certificate } from "node:crypto";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import tls from "node:tls";
import { afterAll, describe, expect, it } from "vitest";
import { pgPoolConfig } from "@/lib/db/client";
import { CA_BUNDLE, ISRG_ROOTS, caBundleProblem, pemBlocks } from "../scripts/ca-bundle.mjs";

const X1_SHA256 = "96:BC:EC:06:26:49:76:F3:74:60:77:9A:CF:28:C5:A7:CF:E8:A3:C0:AA:E1:1A:8F:FC:EE:05:C0:BD:DF:08:C6";
const X2_SHA256 = "69:72:9B:8E:15:A8:6E:FC:17:7A:57:AF:B7:17:1D:FC:64:AD:D2:8C:2F:CA:8C:F1:50:7E:34:45:3C:CB:14:70";

// scripts/prod-env.mjs: fresh production secrets into a file outside the repo, names-only output,
// never an overwrite, never a name DEPLOY-READY section 2 bans.

const ROOT = process.cwd();
const TMP = fs.mkdtempSync(path.join(os.tmpdir(), "keel-prodenv-"));
const CONTACT = "founder.contact@example.com";
afterAll(() => fs.rmSync(TMP, { recursive: true, force: true }));

function run(...args: string[]) {
  const r = spawnSync(process.execPath, ["scripts/prod-env.mjs", ...args], { cwd: ROOT, encoding: "utf8", timeout: 30_000 });
  return { code: r.status, out: `${r.stdout ?? ""}${r.stderr ?? ""}` };
}
function parse(file: string): Map<string, string> {
  const m = new Map<string, string>();
  for (const line of fs.readFileSync(file, "utf8").split("\n")) {
    if (!line || line.startsWith("#")) continue;
    const i = line.indexOf("=");
    m.set(line.slice(0, i), line.slice(i + 1));
  }
  return m;
}

const EXPECTED = [
  "DATABASE_URL",
  "KEEL_DB_CA_PEM",
  "KEEL_APP_URL",
  "KEEL_GOOGLE_OAUTH_ENABLED",
  "GOOGLE_CLIENT_ID",
  "GOOGLE_CLIENT_SECRET",
  "KEEL_ALLOWED_EMAILS",
  "KEEL_TOKEN_KEYS",
  "KEEL_COOKIE_SECRET",
  "KEEL_FINGERPRINT_SECRET",
  "CRON_SECRET",
  "VAPID_PUBLIC_KEY",
  "VAPID_PRIVATE_KEY",
  "VAPID_SUBJECT",
  "KEEL_MODEL_PROVIDER",
  "ANTHROPIC_API_KEY",
];
const BANNED = /^(KEEL_DEV_LOGIN|KEEL_SEND_ENABLED|KEEL_PGLITE_DIR|KEEL_MIGRATIONS_DIR|KEEL_OLLAMA_\w+|KEEL_STUB_PRICE_PER_MTOK|KEEL_GOOGLE_OAUTH_TESTING|NEXT_PUBLIC_\w*)$/;

describe("scripts/prod-env.mjs", () => {
  const file = path.join(TMP, "keel-prod.env");
  let first: { code: number | null; out: string };

  it("writes exactly the production names, fresh values in the right formats, and prints no value", () => {
    first = run(`--contact=${CONTACT}`, `--out=${file}`);
    expect(first.code, first.out).toBe(0);
    const env = parse(file);
    expect([...env.keys()]).toEqual(EXPECTED);
    for (const k of env.keys()) expect(k).not.toMatch(BANNED);

    expect(env.get("KEEL_TOKEN_KEYS")).toMatch(/^1:[A-Za-z0-9+/]{43}=$/);
    expect(Buffer.from(env.get("KEEL_TOKEN_KEYS")!.slice(2), "base64")).toHaveLength(32);
    for (const k of ["KEEL_COOKIE_SECRET", "KEEL_FINGERPRINT_SECRET", "CRON_SECRET"]) expect(env.get(k), k).toMatch(/^[0-9a-f]{64}$/);
    expect(new Set(["KEEL_COOKIE_SECRET", "KEEL_FINGERPRINT_SECRET", "CRON_SECRET"].map((k) => env.get(k))).size).toBe(3);
    expect(env.get("VAPID_PUBLIC_KEY")).toMatch(/^[A-Za-z0-9_-]{87}$/);
    expect(env.get("VAPID_PRIVATE_KEY")).toMatch(/^[A-Za-z0-9_-]{43}$/);
    expect(env.get("VAPID_SUBJECT")).toBe(`mailto:${CONTACT}`);
    expect(env.get("KEEL_GOOGLE_OAUTH_ENABLED")).toBe("true");
    expect(env.get("KEEL_MODEL_PROVIDER")).toBe("anthropic");
    for (const k of ["DATABASE_URL", "KEEL_APP_URL", "GOOGLE_CLIENT_ID", "GOOGLE_CLIENT_SECRET", "KEEL_ALLOWED_EMAILS", "ANTHROPIC_API_KEY"]) {
      expect(env.get(k), k).toBe("");
    }

    // The CA: one line with literal \n, ISRG Root X1 then X2 by their published SHA-256s (P3-4), and the app accepts it.
    const caLine = env.get("KEEL_DB_CA_PEM")!;
    expect(caLine).not.toContain("\n");
    const blocks = pemBlocks(caLine.replace(/\\n/g, "\n"));
    expect(blocks.map((b) => new X509Certificate(b).fingerprint256)).toEqual([X1_SHA256, X2_SHA256]);
    expect(blocks.map((b) => new X509Certificate(b).subject.split("\n").at(-1))).toEqual(["CN=ISRG Root X1", "CN=ISRG Root X2"]);
    const cfg = pgPoolConfig("postgresql://keel_owner:pw@ep-x-pooler.us-east-1.aws.neon.tech/keel", {
      NODE_ENV: "production",
      KEEL_DB_CA_PEM: caLine,
    } as NodeJS.ProcessEnv);
    expect(cfg.ssl?.rejectUnauthorized).toBe(true);
    expect(cfg.ssl?.ca).toContain("-----BEGIN CERTIFICATE-----\nMIIFazCCA1Og");
    expect(cfg.ssl?.ca).toContain("-----BEGIN CERTIFICATE-----\nMIICGzCCAaGg");
    expect(pemBlocks(cfg.ssl!.ca)).toHaveLength(2);
    // node takes the concatenated bundle as one `ca` value, which is what pg passes to tls.connect.
    expect(() => tls.createSecureContext({ ca: cfg.ssl!.ca })).not.toThrow();

    // P3-3: the last thing it says is to mark the variables Sensitive and delete the file.
    expect(first.out).toMatch(/mark every variable Sensitive, and DELETE /);
    expect(first.out).toContain(file);

    // Names only: no generated value, no contact address, on stdout or stderr.
    for (const [k, v] of env) if (v.length >= 8 && k !== "KEEL_GOOGLE_OAUTH_ENABLED") expect(first.out, k).not.toContain(v);
    expect(first.out).not.toContain(CONTACT);
    expect(first.out).toContain("CRON_SECRET");
  });

  it("refuses to overwrite: a second run exits 1 and leaves the file byte for byte", () => {
    const before = fs.readFileSync(file, "utf8");
    const again = run(`--contact=${CONTACT}`, `--out=${file}`);
    expect(again.code).toBe(1);
    expect(again.out).toMatch(/already exists/);
    expect(fs.readFileSync(file, "utf8")).toBe(before);
  });

  it("refuses a path inside the repo, and runs without a contact address", () => {
    // A gitignored name, so even a broken refusal could never be committed by the auto-commit hook.
    const insideDir = path.join(ROOT, ".keel-data-prodenv-test");
    const inside = path.join(insideDir, "keel-prod.env");
    try {
      const r = run(`--contact=${CONTACT}`, `--out=${inside}`);
      expect(r.code).toBe(1);
      expect(r.out).toMatch(/inside the repo/);
      expect(fs.existsSync(inside)).toBe(false);
    } finally {
      fs.rmSync(insideDir, { recursive: true, force: true });
    }
    const other = path.join(TMP, "none.env");
    for (const bad of [[], ["--contact=not-an-address"], ["--contact=a@b.co\nKEEL_DEV_LOGIN=true"]]) {
      const r = run(...bad, `--out=${other}`);
      expect(r.code, JSON.stringify(bad)).toBe(1);
      expect(fs.existsSync(other)).toBe(false);
    }
  });
});

// ultron 2026-11-07 P3-4: two roots, so a Neon chain move to Let's Encrypt's ECDSA root is not an outage, and
// each one checked against its pin, so a wrong certificate in the bundle never reaches Vercel.
describe("the CA bundle (scripts/ca-bundle.mjs)", () => {
  const [x1, x2] = ISRG_ROOTS.map((r) => r.pem) as [string, string];
  const otherRoot = tls.rootCertificates.find((p) => !/CN=ISRG Root/.test(new X509Certificate(p).subject))!;

  it("is ISRG Root X1 then X2, each matching its published SHA-256", () => {
    expect(ISRG_ROOTS.map((r) => [r.cn, r.sha256])).toEqual([
      ["ISRG Root X1", X1_SHA256],
      ["ISRG Root X2", X2_SHA256],
    ]);
    expect(caBundleProblem(CA_BUNDLE)).toBeNull();
    expect(pemBlocks(CA_BUNDLE)).toEqual([x1, x2]);
    // Node's own Mozilla root list carries the same two certificates.
    const bundled = tls.rootCertificates.map((p) => new X509Certificate(p).fingerprint256);
    expect(bundled).toEqual(expect.arrayContaining([X1_SHA256, X2_SHA256]));
  });

  it("refuses a bundle with a wrong fingerprint, a missing or extra root, the wrong order or a damaged PEM", () => {
    expect(caBundleProblem(`${x1}\n${otherRoot}`)).toBe("ISRG Root X2: SHA-256 does not match its pin");
    expect(caBundleProblem(`${otherRoot}\n${x2}`)).toBe("ISRG Root X1: SHA-256 does not match its pin");
    expect(caBundleProblem(`${x1}\n${x1}`)).toBe("ISRG Root X2: SHA-256 does not match its pin");
    expect(caBundleProblem(`${x2}\n${x1}`)).toBe("ISRG Root X1: SHA-256 does not match its pin");
    expect(caBundleProblem(x1)).toBe("expected 2 certificates, found 1");
    expect(caBundleProblem(`${x1}\n${x2}\n${otherRoot}`)).toBe("expected 2 certificates, found 3");
    expect(caBundleProblem("")).toBe("expected 2 certificates, found 0");
    // One base64 character changed inside X2's signature: it parses, but it is not the pinned certificate.
    const i = x2.indexOf("FfLn");
    const flipped = `${x2.slice(0, i)}FfLo${x2.slice(i + 4)}`;
    expect(caBundleProblem(`${x1}\n${flipped}`)).toMatch(/^(ISRG Root X2: SHA-256 does not match its pin|certificate 2 \(ISRG Root X2\) does not parse)$/);
    // The right certificates against a wrong pin are refused too: the pin is what decides.
    const wrongPin = ISRG_ROOTS.map((r, k) => (k === 1 ? { ...r, sha256: X1_SHA256 } : r));
    expect(caBundleProblem(CA_BUNDLE, wrongPin)).toBe("ISRG Root X2: SHA-256 does not match its pin");
  });

  it("prod-env checks the bundle before it writes anything, and writes that bundle", () => {
    const src = fs.readFileSync(path.join(ROOT, "scripts", "prod-env.mjs"), "utf8");
    const check = src.indexOf("const caProblem = caBundleProblem(CA_BUNDLE);");
    expect(check).toBeGreaterThan(0);
    expect(src).toMatch(/if \(caProblem\) fail\(/);
    expect(check).toBeLessThan(src.indexOf("fs.writeFileSync(out"));
    expect(src).toContain('["KEEL_DB_CA_PEM", CA_BUNDLE.replace(/\\n/g, "\\\\n")],');
  });
});
