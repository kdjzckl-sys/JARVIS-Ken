// Generates FRESH production secrets for Keel's Vercel project and writes them, with the fixed
// production values, to a file OUTSIDE the repo (default %USERPROFILE%/keel-prod.env). Kenneth
// fills the six empty lines, then pastes the file into Vercel > Settings > Environment Variables
// (Production only). It never overwrites an existing file and prints NAMES only, never a value.
//
//   node scripts/prod-env.mjs --contact=you@example.com [--out=C:/path/outside/the/repo/keel-prod.env]
//
// Never writes a name that DEPLOY-READY section 2 says must be absent from Vercel.
import { X509Certificate, randomBytes } from "node:crypto";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import webpush from "web-push";

// Neon's server certificates chain to Let's Encrypt's ISRG Root X1 (neon.com/docs/connect/connect-securely,
// read 2026-11-06). This is the self-signed root from https://letsencrypt.org/certs/isrgrootx1.pem; its
// SHA-256 matches crt.sh id 9314791. Checked again below before it is written.
const ISRG_ROOT_X1_SHA256 = "96:BC:EC:06:26:49:76:F3:74:60:77:9A:CF:28:C5:A7:CF:E8:A3:C0:AA:E1:1A:8F:FC:EE:05:C0:BD:DF:08:C6";
const ISRG_ROOT_X1_PEM = `-----BEGIN CERTIFICATE-----
MIIFazCCA1OgAwIBAgIRAIIQz7DSQONZRGPgu2OCiwAwDQYJKoZIhvcNAQELBQAw
TzELMAkGA1UEBhMCVVMxKTAnBgNVBAoTIEludGVybmV0IFNlY3VyaXR5IFJlc2Vh
cmNoIEdyb3VwMRUwEwYDVQQDEwxJU1JHIFJvb3QgWDEwHhcNMTUwNjA0MTEwNDM4
WhcNMzUwNjA0MTEwNDM4WjBPMQswCQYDVQQGEwJVUzEpMCcGA1UEChMgSW50ZXJu
ZXQgU2VjdXJpdHkgUmVzZWFyY2ggR3JvdXAxFTATBgNVBAMTDElTUkcgUm9vdCBY
MTCCAiIwDQYJKoZIhvcNAQEBBQADggIPADCCAgoCggIBAK3oJHP0FDfzm54rVygc
h77ct984kIxuPOZXoHj3dcKi/vVqbvYATyjb3miGbESTtrFj/RQSa78f0uoxmyF+
0TM8ukj13Xnfs7j/EvEhmkvBioZxaUpmZmyPfjxwv60pIgbz5MDmgK7iS4+3mX6U
A5/TR5d8mUgjU+g4rk8Kb4Mu0UlXjIB0ttov0DiNewNwIRt18jA8+o+u3dpjq+sW
T8KOEUt+zwvo/7V3LvSye0rgTBIlDHCNAymg4VMk7BPZ7hm/ELNKjD+Jo2FR3qyH
B5T0Y3HsLuJvW5iB4YlcNHlsdu87kGJ55tukmi8mxdAQ4Q7e2RCOFvu396j3x+UC
B5iPNgiV5+I3lg02dZ77DnKxHZu8A/lJBdiB3QW0KtZB6awBdpUKD9jf1b0SHzUv
KBds0pjBqAlkd25HN7rOrFleaJ1/ctaJxQZBKT5ZPt0m9STJEadao0xAH0ahmbWn
OlFuhjuefXKnEgV4We0+UXgVCwOPjdAvBbI+e0ocS3MFEvzG6uBQE3xDk3SzynTn
jh8BCNAw1FtxNrQHusEwMFxIt4I7mKZ9YIqioymCzLq9gwQbooMDQaHWBfEbwrbw
qHyGO0aoSCqI3Haadr8faqU9GY/rOPNk3sgrDQoo//fb4hVC1CLQJ13hef4Y53CI
rU7m2Ys6xt0nUW7/vGT1M0NPAgMBAAGjQjBAMA4GA1UdDwEB/wQEAwIBBjAPBgNV
HRMBAf8EBTADAQH/MB0GA1UdDgQWBBR5tFnme7bl5AFzgAiIyBpY9umbbjANBgkq
hkiG9w0BAQsFAAOCAgEAVR9YqbyyqFDQDLHYGmkgJykIrGF1XIpu+ILlaS/V9lZL
ubhzEFnTIZd+50xx+7LSYK05qAvqFyFWhfFQDlnrzuBZ6brJFe+GnY+EgPbk6ZGQ
3BebYhtF8GaV0nxvwuo77x/Py9auJ/GpsMiu/X1+mvoiBOv/2X/qkSsisRcOj/KK
NFtY2PwByVS5uCbMiogziUwthDyC3+6WVwW6LLv3xLfHTjuCvjHIInNzktHCgKQ5
ORAzI4JMPJ+GslWYHb4phowim57iaztXOoJwTdwJx4nLCgdNbOhdjsnvzqvHu7Ur
TkXWStAmzOVyyghqpZXjFaH3pO3JLF+l+/+sKAIuvtd7u+Nxe5AW0wdeRlN8NwdC
jNPElpzVmbUq4JUagEiuTDkHzsxHpFKVK7q4+63SM1N95R1NbdWhscdCb+ZAJzVc
oyi3B43njTOQ5yOf+1CceWxG1bQVs5ZufpsMljq4Ui0/1lvh+wjChP4kqKOJ2qxq
4RgqsahDYVvTH9w7jXbyLeiNdd8XM2w9U/t7y0Ff/9yi0GE44Za4rF2LN9d11TPA
mRGunUHBcnWEvgJBQl9nJEiU0Zsnvgc/ubhPgXRR4Xq37Z0j4r7g1SgEEzwxA57d
emyPxgcYxn/eR44/KJ4EBs+lVDR3veyJm+kXQ99b21/+jh5Xos1AnX5iItreGCc=
-----END CERTIFICATE-----`;

// DEPLOY-READY section 2: these must never be set on Vercel, so this file never carries them.
const FORBIDDEN = [
  "KEEL_DEV_LOGIN",
  "KEEL_SEND_ENABLED",
  "KEEL_PGLITE_DIR",
  "KEEL_MIGRATIONS_DIR",
  "KEEL_OLLAMA_BASE_URL",
  "KEEL_OLLAMA_MODEL",
  "KEEL_STUB_PRICE_PER_MTOK",
  "KEEL_GOOGLE_OAUTH_TESTING",
];

function fail(msg) {
  console.error(`prod-env: ${msg}`);
  process.exit(1);
}

let pkgName;
try {
  pkgName = JSON.parse(fs.readFileSync("package.json", "utf8")).name;
} catch {
  pkgName = undefined;
}
if (pkgName !== "keel-v1") fail(`run this from the keel folder: ${process.cwd()} is not the keel-v1 package.`);

const arg = (name) => {
  const a = process.argv.find((x) => x.startsWith(`--${name}=`));
  return a === undefined ? undefined : a.slice(name.length + 3);
};

const contact = arg("contact");
// One plain address: it lands in VAPID_SUBJECT and a push service may email it.
if (!contact || !/^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$/.test(contact)) {
  fail("--contact=<email> is required (it becomes VAPID_SUBJECT=mailto:<email>).");
}

const home = process.env.USERPROFILE || os.homedir();
const out = path.resolve(arg("out") ?? path.join(home, "keel-prod.env"));

// Outside the repo: the nearest folder above the package that holds .git, and the package itself.
function repoRoot(start) {
  for (let d = path.resolve(start); ; d = path.dirname(d)) {
    if (fs.existsSync(path.join(d, ".git"))) return d;
    if (path.dirname(d) === d) return null;
  }
}
const inside = (child, parent) => {
  const rel = path.relative(parent, child);
  return rel === "" || (!rel.startsWith("..") && !path.isAbsolute(rel));
};
for (const root of [process.cwd(), repoRoot(process.cwd())].filter(Boolean)) {
  if (inside(out, root)) fail(`refusing to write inside the repo (${root}). Pick a path outside it.`);
}
if (fs.existsSync(out)) fail(`${out} already exists; refusing to overwrite it. Move it away first.`);

const ca = new X509Certificate(ISRG_ROOT_X1_PEM);
if (ca.fingerprint256 !== ISRG_ROOT_X1_SHA256 || !ca.subject.includes("CN=ISRG Root X1")) {
  fail("the embedded ISRG Root X1 does not match its pinned SHA-256; not writing anything.");
}

const vapid = webpush.generateVAPIDKeys();
const hex32 = () => randomBytes(32).toString("hex");

/** [name, value]. Empty value = only Kenneth has it. */
const entries = [
  ["DATABASE_URL", ""],
  ["KEEL_DB_CA_PEM", ISRG_ROOT_X1_PEM.replace(/\n/g, "\\n")],
  ["KEEL_APP_URL", ""],
  ["KEEL_GOOGLE_OAUTH_ENABLED", "true"],
  ["GOOGLE_CLIENT_ID", ""],
  ["GOOGLE_CLIENT_SECRET", ""],
  ["KEEL_ALLOWED_EMAILS", ""],
  ["KEEL_TOKEN_KEYS", `1:${randomBytes(32).toString("base64")}`],
  ["KEEL_COOKIE_SECRET", hex32()],
  ["KEEL_FINGERPRINT_SECRET", hex32()],
  ["CRON_SECRET", hex32()],
  ["VAPID_PUBLIC_KEY", vapid.publicKey],
  ["VAPID_PRIVATE_KEY", vapid.privateKey],
  ["VAPID_SUBJECT", `mailto:${contact}`],
  ["KEEL_MODEL_PROVIDER", "anthropic"],
  ["ANTHROPIC_API_KEY", ""],
];
for (const [name] of entries) {
  if (FORBIDDEN.includes(name) || name.startsWith("NEXT_PUBLIC_")) fail(`internal: ${name} must never be written.`);
}

const lines = [
  "# Keel production environment, generated by scripts/prod-env.mjs. FRESH values, never the local ones.",
  "# Fill the empty lines, paste into Vercel > Settings > Environment Variables (Production only), then",
  "# keep this file off the repo and off any sync folder. CRON_SECRET also goes into the keel-cron Worker.",
  "# DATABASE_URL: Neon's POOLED string (host ends -pooler) with ?sslmode=require&channel_binding=require",
  "# REMOVED: TLS is set in code and the app refuses any ssl* or channel_binding parameter.",
  ...entries.map(([k, v]) => `${k}=${v}`),
  "",
];
fs.writeFileSync(out, lines.join("\n"), { mode: 0o600, flag: "wx" });
try {
  fs.chmodSync(out, 0o600);
} catch {
  /* Windows: the file inherits the user profile's ACL */
}

console.log(`prod-env: wrote ${entries.length} names to ${out}`);
console.log(`generated: ${["KEEL_TOKEN_KEYS", "KEEL_COOKIE_SECRET", "KEEL_FINGERPRINT_SECRET", "CRON_SECRET", "VAPID_PUBLIC_KEY", "VAPID_PRIVATE_KEY"].join(", ")}`);
console.log(`fixed: KEEL_DB_CA_PEM (ISRG Root X1), KEEL_GOOGLE_OAUTH_ENABLED, VAPID_SUBJECT, KEEL_MODEL_PROVIDER`);
console.log(`fill in: ${entries.filter(([, v]) => v === "").map(([k]) => k).join(", ")}`);
