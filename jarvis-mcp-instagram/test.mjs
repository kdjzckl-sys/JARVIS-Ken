/**
 * test.mjs — offline checks for the two things that must not be wrong.
 *
 *   node test.mjs
 *
 * No network, no token, no Instagram account needed. Covers:
 *   1. The path allowlist (the security control): a file inside a media root is
 *      accepted; anything outside one is refused, including via `..` traversal.
 *   2. The public-URL guard: https only, no private/loopback hosts.
 *   3. The MCP handshake: the server boots over stdio and enumerates its tools.
 *   4. The send gate: with INSTAGRAM_ALLOW_POST unset, the publish tools are
 *      dry-run — this is asserted, not assumed.
 */
import { spawn } from "node:child_process";
import { fileURLToPath } from "node:url";
import path from "node:path";
import { resolveMediaPath, checkPublicUrl } from "./media-store.mjs";

const HERE = path.dirname(fileURLToPath(import.meta.url));
const REPO = path.resolve(HERE, "..");

let pass = 0;
let fail = 0;
const check = (name, cond, detail) => {
  if (cond) {
    pass++;
    console.log(`  PASS  ${name}`);
  } else {
    fail++;
    console.log(`  FAIL  ${name}${detail ? ` — ${detail}` : ""}`);
  }
};

// ── 1. Path allowlist ─────────────────────────────────────────────────────────
console.log("\npath allowlist");

const inside = path.join(REPO, "jarvis-reels", "out", "PointsReel.mp4");
const r1 = await resolveMediaPath(inside, { exts: [".mp4", ".mov"] });
check("accepts an mp4 inside jarvis-reels/out", r1.ok, r1.error);

const outside = "C:\\Windows\\System32\\drivers\\etc\\hosts";
const r2 = await resolveMediaPath(outside, { exts: [".mp4"] });
check("refuses a path outside every media root", !r2.ok && /outside the allowed media roots/.test(r2.error ?? ""), r2.error);

const traversal = path.join(REPO, "jarvis-reels", "out", "..", "..", "compass.md");
const r3 = await resolveMediaPath(traversal, { exts: [".mp4", ".md"] });
check("refuses a `..` traversal out of a media root", !r3.ok, r3.error ?? "unexpectedly accepted");

const wrongExt = path.join(REPO, "jarvis-reels", "out", "PointsReel.mp4");
const r4 = await resolveMediaPath(wrongExt, { exts: [".jpg", ".jpeg"] });
check("refuses the wrong extension (mp4 offered as an image)", !r4.ok, r4.error ?? "unexpectedly accepted");

const missing = path.join(REPO, "jarvis-reels", "out", "definitely-not-here.mp4");
const r5 = await resolveMediaPath(missing, { exts: [".mp4"] });
check("refuses a nonexistent file", !r5.ok, r5.error ?? "unexpectedly accepted");

// ── 2. Public-URL guard ───────────────────────────────────────────────────────
console.log("\npublic-url guard");

check("accepts a public https URL", checkPublicUrl("https://example.com/a.mp4").ok);
check("refuses http", !checkPublicUrl("http://example.com/a.mp4").ok);
check("refuses localhost", !checkPublicUrl("https://localhost/a.mp4").ok);
check("refuses 127.0.0.1", !checkPublicUrl("https://127.0.0.1/a.mp4").ok);
check("refuses a 192.168.x host", !checkPublicUrl("https://192.168.1.10/a.mp4").ok);
check("refuses link-local 169.254.x", !checkPublicUrl("https://169.254.169.254/a.mp4").ok);
check("refuses a 172.16-31.x host", !checkPublicUrl("https://172.20.0.5/a.mp4").ok);
check("accepts 172.32.x (outside the private range)", checkPublicUrl("https://172.32.0.5/a.mp4").ok);

// ── 3 + 4. MCP handshake and the send gate ────────────────────────────────────
console.log("\nmcp handshake");

const rpc = await new Promise((resolve) => {
  const child = spawn(process.execPath, [path.join(HERE, "index.mjs")], {
    stdio: ["pipe", "pipe", "pipe"],
    // Deliberately no token and no ALLOW_POST: we are asserting the fail-safe.
    env: { ...process.env, INSTAGRAM_ACCESS_TOKEN: "", INSTAGRAM_ALLOW_POST: "" },
  });

  let buf = "";
  const seen = [];
  child.stdout.on("data", (d) => {
    buf += d.toString();
    let nl;
    while ((nl = buf.indexOf("\n")) >= 0) {
      const line = buf.slice(0, nl).trim();
      buf = buf.slice(nl + 1);
      if (!line) continue;
      try {
        seen.push(JSON.parse(line));
      } catch {
        /* not a JSON-RPC frame */
      }
    }
  });

  const send = (o) => child.stdin.write(JSON.stringify(o) + "\n");

  send({
    jsonrpc: "2.0",
    id: 1,
    method: "initialize",
    params: { protocolVersion: "2024-11-05", capabilities: {}, clientInfo: { name: "test", version: "0" } },
  });

  setTimeout(() => {
    send({ jsonrpc: "2.0", method: "notifications/initialized" });
    send({ jsonrpc: "2.0", id: 2, method: "tools/list" });
    send({
      jsonrpc: "2.0",
      id: 3,
      method: "tools/call",
      params: { name: "instagram_publish_reel", arguments: { video_path: inside, caption: "test" } },
    });
  }, 400);

  setTimeout(() => {
    child.kill();
    resolve(seen);
  }, 2500);
});

const init = rpc.find((m) => m.id === 1);
check("server responds to initialize", Boolean(init?.result), JSON.stringify(init ?? {}).slice(0, 200));

const tools = rpc.find((m) => m.id === 2)?.result?.tools ?? [];
const names = tools.map((t) => t.name).sort();
const expected = [
  "instagram_list_media",
  "instagram_media_insights",
  "instagram_publish_image",
  "instagram_publish_reel",
  "instagram_publishing_limit",
  "instagram_whoami",
].sort();
check(`enumerates all 6 tools (${names.length} seen)`, JSON.stringify(names) === JSON.stringify(expected), names.join(","));
check("exposes NO delete/edit/DM tool", !names.some((n) => /delete|remove|message|dm|comment/i.test(n)), names.join(","));

console.log("\nsend gate");
const call = rpc.find((m) => m.id === 3);
const callText = call?.result?.content?.[0]?.text ?? "";
check("publish_reel is dry-run when INSTAGRAM_ALLOW_POST is unset", /"dry_run": true/.test(callText), callText.slice(0, 200));
check("dry run states nothing was uploaded", /nothing was uploaded/.test(callText), callText.slice(0, 200));

console.log(`\n${pass} passed, ${fail} failed\n`);
process.exit(fail === 0 ? 0 : 1);
