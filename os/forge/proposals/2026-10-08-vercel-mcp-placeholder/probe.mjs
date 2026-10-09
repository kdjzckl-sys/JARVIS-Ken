import { spawn } from "node:child_process";
const [dir, tool, argsJson] = process.argv.slice(2);
const env = { ...process.env, VERCEL_TOKEN: process.env.PROBE_TOKEN,
  VERCEL_TEAM_SLUG: "${VERCEL_TEAM_SLUG}", VERCEL_PROJECT_ID: "${VERCEL_PROJECT_ID}", VERCEL_ALLOW_WRITE: "${VERCEL_ALLOW_WRITE}" };
delete env.VERCEL_TEAM_ID;
const p = spawn(process.execPath, [dir + "/index.mjs"], { env, cwd: dir });
let out = "", err = "";
p.stdout.on("data", d => out += d); p.stderr.on("data", d => err += d);
const send = m => p.stdin.write(JSON.stringify(m) + "\n");
send({ jsonrpc: "2.0", id: 1, method: "initialize", params: { protocolVersion: "2025-06-18", capabilities: {}, clientInfo: { name: "probe", version: "0" } } });
send({ jsonrpc: "2.0", method: "notifications/initialized" });
send({ jsonrpc: "2.0", id: 2, method: "tools/call", params: { name: tool, arguments: JSON.parse(argsJson || "{}") } });
setTimeout(() => { p.kill();
  const line = out.split("\n").find(l => l.includes('"id":2')) || "(no reply)";
  let txt = line; try { txt = JSON.parse(line).result.content[0].text; } catch {}
  console.log("STDERR:", err.replace(process.env.PROBE_TOKEN || "zzz", "[T]").trim());
  console.log("REPLY:", txt.slice(0, 900)); }, 12000);
