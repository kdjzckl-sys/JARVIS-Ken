/**
 * Selftest for the Framer MCP server.
 *
 * Two halves:
 *   1. The pure helpers in lib/shape.mjs — the gates, the project-ref
 *      validator, redaction, truncation. These are the parts that fail
 *      silently and dangerously (a write gate that reads "1 " as live, a
 *      project ref that dials a host we did not intend).
 *   2. A real stdio handshake against index.mjs — boot the server, initialize,
 *      list tools, and call one write tool to prove it comes back as a dry run
 *      when the gate is closed.
 *
 * Runs with NO Framer API key and touches no Framer project. Every network
 * path stays unreached: the write tools short-circuit to a dry run before they
 * ever try to connect.
 *
 *   node selftest.mjs
 */

import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { StdioClientTransport } from "@modelcontextprotocol/sdk/client/stdio.js";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";

import {
  writeGate,
  publishGate,
  makeRedactor,
  parseProjectRef,
  truncate,
  clampLimit,
  slimNode,
  slimDiagnostics,
  dryRun,
  errorText,
} from "./lib/shape.mjs";

const here = dirname(fileURLToPath(import.meta.url));

let passed = 0;
let failed = 0;

function check(label, actual, expected) {
  const a = JSON.stringify(actual);
  const e = JSON.stringify(expected);
  if (a === e) {
    passed++;
    console.log(`  ok    ${label}`);
  } else {
    failed++;
    console.log(`  FAIL  ${label}\n        expected ${e}\n        actual   ${a}`);
  }
}

function truthy(label, actual) {
  if (actual) {
    passed++;
    console.log(`  ok    ${label}`);
  } else {
    failed++;
    console.log(`  FAIL  ${label} (got ${JSON.stringify(actual)})`);
  }
}

// ── 1. Gates ─────────────────────────────────────────────────────────────────

console.log("\nwrite gate — fails closed on anything but the exact string \"1\"");
check("\"1\" opens", writeGate("1"), true);
check("\"0\" stays closed", writeGate("0"), false);
check("\"true\" stays closed", writeGate("true"), false);
check("\"1 \" stays closed", writeGate("1 "), false);
check("undefined stays closed", writeGate(undefined), false);
check("number 1 stays closed", writeGate(1), false);

console.log("\npublish gate — needs BOTH flags");
check("write only", publishGate("1", "0"), false);
check("publish only", publishGate("0", "1"), false);
check("neither", publishGate(undefined, undefined), false);
check("both", publishGate("1", "1"), true);

// ── 2. Project ref validation ────────────────────────────────────────────────

console.log("\nproject ref — only framer.com, only /projects/");
check("bare id ok", parseProjectRef("Website--aabbccdd1122").ok, true);
check(
  "full url normalized",
  parseProjectRef("https://framer.com/projects/Website--aabbccdd1122").value,
  "https://framer.com/projects/Website--aabbccdd1122",
);
check("www ok", parseProjectRef("https://www.framer.com/projects/X--1").ok, true);
check("query stripped", parseProjectRef("https://framer.com/projects/X--1?foo=bar").value, "https://framer.com/projects/X--1");
check("other host rejected", parseProjectRef("https://evil.example/projects/X--1").ok, false);
check("http rejected", parseProjectRef("http://framer.com/projects/X--1").ok, false);
check("wrong path rejected", parseProjectRef("https://framer.com/admin/X--1").ok, false);
check("empty rejected", parseProjectRef("").ok, false);
check("garbage rejected", parseProjectRef("not a url").ok, false);

// ── 3. Redaction ─────────────────────────────────────────────────────────────

console.log("\nredaction — the key never leaves the process");
const redact = makeRedactor("ap_secret_123");
check(
  "key stripped from an echoed error",
  redact("auth failed for ap_secret_123 on socket"),
  "auth failed for [REDACTED] on socket",
);
check("no key configured is identity", makeRedactor("")("ap_secret_123"), "ap_secret_123");
truthy("errorText redacts", !errorText(new Error("bad key ap_secret_123"), redact).includes("ap_secret_123"));
check("errorText shapes an Error", errorText(new Error("boom"), (s) => s), "Error: boom");
check("errorText survives a non-Error", errorText({ code: 7 }, (s) => s), '{"code":7}');

// ── 4. Truncation and limits ─────────────────────────────────────────────────

console.log("\ntruncation and limits");
check("short string untouched", truncate("hello", 100), "hello");
truthy("long string is cut and labelled", truncate("x".repeat(500), 100).includes("truncated 400 more chars"));
check("limit default on garbage", clampLimit("abc", 25, 200), 25);
check("limit default on zero", clampLimit(0, 25, 200), 25);
check("limit clamped to max", clampLimit(9999, 25, 200), 200);
check("limit floored", clampLimit(7.9, 25, 200), 7);

// ── 5. Shaping ───────────────────────────────────────────────────────────────

console.log("\nshaping");
check(
  "node slimmed to the useful fields",
  slimNode({ id: "n1", name: "Hero", width: 1200, height: 600, locked: false, junk: "x".repeat(9999) }, "frame"),
  { id: "n1", kind: "frame", name: "Hero", width: 1200, height: 600 },
);
check("null node stays null", slimNode(null), null);
check(
  "diagnostics rank errors above warnings",
  slimDiagnostics([
    { category: "warning", text: "w", code: 1 },
    { category: "error", text: "e", code: 2 },
  ]).map((d) => d.code),
  [2, 1],
);
check("diagnostics capped", slimDiagnostics(Array.from({ length: 100 }, () => ({ category: "error", text: "e" })), 5).length, 5);
check("diagnostics tolerate a non-array", slimDiagnostics(undefined), []);

const receipt = dryRun("publish project", { note: "x" }, "set both flags");
check("dry run is flagged", receipt.dry_run, true);
check("dry run says how to execute", receipt.to_execute, "set both flags");

// ── 6. Live stdio handshake ──────────────────────────────────────────────────

console.log("\nstdio handshake — boot the real server with no key and gates closed");

const transport = new StdioClientTransport({
  command: process.execPath,
  args: [join(here, "index.mjs")],
  env: {
    ...process.env,
    FRAMER_API_KEY: "",
    FRAMER_PROJECT_URL: "",
    FRAMER_ALLOW_WRITE: "0",
    FRAMER_ALLOW_PUBLISH: "0",
  },
  stderr: "ignore",
});

const client = new Client({ name: "framer-selftest", version: "0.1.0" });

try {
  await client.connect(transport);

  const { tools } = await client.listTools();
  const names = tools.map((t) => t.name).sort();
  console.log(`  ..    ${names.length} tools registered`);

  truthy("read tools registered", names.includes("framer_project_info") && names.includes("framer_screenshot"));
  truthy("write tools registered", names.includes("framer_write_code_file") && names.includes("framer_agent"));
  truthy("publish tools registered", names.includes("framer_publish") && names.includes("framer_deploy"));
  truthy(
    "no delete tool is exposed",
    !names.some((n) => /remove|delete|destroy/i.test(n)),
  );
  truthy("every tool is namespaced", names.every((n) => n.startsWith("framer_")));

  // A write with the gate closed must never reach the network — it should come
  // back as a dry run even though no API key is configured.
  const write = await client.callTool({
    name: "framer_write_code_file",
    arguments: { name: "Selftest.tsx", source: "export default function S() { return null }" },
  });
  const writeBody = JSON.parse(write.content[0].text);
  check("blocked write is a dry run", writeBody.dry_run, true);
  check("blocked write names the action", writeBody.would, "create code file");
  truthy("blocked write says how to enable", writeBody.to_execute.includes("FRAMER_ALLOW_WRITE"));

  const publish = await client.callTool({ name: "framer_publish", arguments: {} });
  const publishBody = JSON.parse(publish.content[0].text);
  check("blocked publish is a dry run", publishBody.dry_run, true);
  truthy("blocked publish demands both flags", publishBody.to_execute.includes("FRAMER_ALLOW_PUBLISH"));

  // A read with no key must fail cleanly, not hang and not throw a stack trace.
  const read = await client.callTool({ name: "framer_project_info", arguments: {} });
  truthy("keyless read errors cleanly", read.isError === true);
  truthy("keyless read explains the fix", read.content[0].text.includes("FRAMER_API_KEY"));
} catch (err) {
  failed++;
  console.log(`  FAIL  stdio handshake threw: ${err?.message ?? err}`);
} finally {
  await client.close().catch(() => {});
}

// ── Result ───────────────────────────────────────────────────────────────────

console.log(`\n${passed} passed, ${failed} failed\n`);
process.exit(failed === 0 ? 0 : 1);
