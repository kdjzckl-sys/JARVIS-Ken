// Starts the BUILT app (`next start`) on a spare port with the sweep env from
// make_preview_state.py --sweep-out, runs tests/anon_sweep.mts against it, and
// stops the server. Exit code = the sweep's.
//   node tests/run_sweep.mjs <sweepDir> [port]

import { spawn } from "node:child_process";
import { readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const web = join(here, "..", "web");
const [sweepDir, portArg] = process.argv.slice(2);
const port = Number(portArg ?? 3062);
const env = JSON.parse(readFileSync(join(sweepDir, "env.json"), "utf8"));
env.COCKPIT_ORIGIN = `http://localhost:${port}`;
const base = `http://localhost:${port}`;

const nextBin = join(web, "node_modules", "next", "dist", "bin", "next");
const server = spawn(process.execPath, [nextBin, "start", "-H", "127.0.0.1", "-p", String(port)], {
  cwd: web,
  env: { ...process.env, ...env, NODE_ENV: "production", NEXT_TELEMETRY_DISABLED: "1" },
  stdio: ["ignore", "pipe", "pipe"],
});
let log = "";
server.stdout.on("data", (d) => (log += d));
server.stderr.on("data", (d) => (log += d));

const stop = () => { try { server.kill(); } catch {} };
const deadline = Date.now() + 60_000;
let up = false;
while (Date.now() < deadline) {
  try {
    await fetch(base + "/login", { redirect: "manual" });
    up = true;
    break;
  } catch {
    await new Promise((r) => setTimeout(r, 500));
  }
}
if (!up) {
  stop();
  console.log("server did not start:\n" + log.slice(-2000));
  process.exit(2);
}

const envFile = join(sweepDir, "env.sweep.json");
const { writeFileSync } = await import("node:fs");
writeFileSync(envFile, JSON.stringify(env));
const sweep = spawn(process.execPath, ["--experimental-strip-types", "--no-warnings", join(here, "anon_sweep.mts"), base, envFile], { stdio: "inherit" });
const code = await new Promise((r) => sweep.on("exit", r));
stop();
process.exit(code ?? 1);
