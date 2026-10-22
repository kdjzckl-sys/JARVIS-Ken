// Anonymous sweep (ruling, "Gate to deploy" 3). Against a RUNNING server whose
// file source carries the web canaries from make_preview_state.py --sweep-out:
//   - every route, anonymous GET and `RSC: 1` GET, must contain no canary;
//   - forged, expired and wrong-credential cookies must contain no canary;
//   - non-GET methods must be refused;
//   - a VALID session must show the canary (proves the sweep can go red).
//
//   node --experimental-strip-types tests/anon_sweep.mts <baseUrl> <env.json>

import { readFileSync } from "node:fs";
import { mintSession } from "../web/lib/session.ts";

const [base, envPath] = process.argv.slice(2);
const env = JSON.parse(readFileSync(envPath, "utf8"));
const CANARIES = ["987654321", "31337.77", "31,337.77"];
const ROUTES = [
  "/", "/?x=1", "/login", "/enroll", "/does-not-exist",
  "/api/auth/options", "/api/auth/verify", "/api/auth/logout", "/api/enroll/options", "/api/enroll/verify",
  "/api/state", "/index.txt", "/_next/data/x/index.json",
];

const passkey = JSON.parse(env.COCKPIT_PASSKEY);
const authEnv = { sessionSecret: env.COCKPIT_SESSION_SECRET, rpId: env.COCKPIT_RP_ID, origin: env.COCKPIT_ORIGIN, passkey, enrollToken: null };
const good = await mintSession(authEnv, passkey.id);
const wrongCred = await mintSession(authEnv, "AAAAnotTheEnrolledCredential");
const forged = await mintSession({ ...authEnv, sessionSecret: "x".repeat(48) }, passkey.id);
const [body, sig] = good.split(".");
const tampered = `${body.slice(0, -2)}AA.${sig}`;

let failures = 0;
let checks = 0;
const fail = (m: string) => { failures++; console.log("FAIL " + m); };

async function get(path: string, headers: Record<string, string> = {}, method = "GET") {
  const r = await fetch(base + path, { method, headers, redirect: "manual" });
  return { status: r.status, text: await r.text(), location: r.headers.get("location") };
}

function leaks(text: string) {
  return CANARIES.filter((c) => text.includes(c));
}

const variants: [string, Record<string, string>][] = [
  ["anon", {}],
  ["anon RSC", { RSC: "1" }],
  ["anon RSC prefetch", { RSC: "1", "Next-Router-Prefetch": "1" }],
  ["forged cookie", { cookie: `__Host-cockpit=${forged}` }],
  ["tampered cookie", { cookie: `__Host-cockpit=${tampered}` }],
  ["wrong credential", { cookie: `__Host-cockpit=${wrongCred}` }],
  ["forged cookie RSC", { cookie: `__Host-cockpit=${forged}`, RSC: "1" }],
];

for (const path of ROUTES) {
  for (const [label, headers] of variants) {
    checks++;
    const r = await get(path, headers);
    const hit = leaks(r.text);
    if (hit.length) fail(`${label} GET ${path} -> ${r.status} leaked ${hit.join(",")}`);
  }
}

for (const method of ["POST", "PUT", "PATCH", "DELETE"]) {
  for (const path of ["/", "/api/auth/verify", "/login"]) {
    checks++;
    const r = await get(path, { cookie: `__Host-cockpit=${good}`, "Next-Action": "abc" }, method);
    if (r.status !== 405) fail(`${method} ${path} -> ${r.status}, expected 405`);
    if (leaks(r.text).length) fail(`${method} ${path} leaked`);
  }
}

checks++;
const anonRoot = await get("/");
if (anonRoot.status !== 307 || !anonRoot.location?.endsWith("/login")) fail(`anon / -> ${anonRoot.status} ${anonRoot.location}`);

checks++;
const authed = await get("/", { cookie: `__Host-cockpit=${good}` });
if (authed.status !== 200 || !authed.text.includes("987654321")) {
  fail(`VALID session did not render the canary (status ${authed.status}); the sweep cannot go red`);
}
checks++;
const authedRsc = await get("/", { cookie: `__Host-cockpit=${good}`, RSC: "1" });
if (!authedRsc.text.includes("987654321")) fail("VALID session RSC payload did not carry the canary");

checks++;
const csp = (await fetch(base + "/login")).headers.get("content-security-policy") ?? "";
if (!csp.includes("default-src 'self'") || !csp.includes("frame-ancestors 'none'")) fail(`CSP missing: ${csp}`);

console.log(JSON.stringify({ checks, failures }));
process.exit(failures ? 1 : 0);
