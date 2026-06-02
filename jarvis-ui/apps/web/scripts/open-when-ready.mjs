#!/usr/bin/env node
// Polls http://localhost:3001 and opens Chrome the moment it answers.
// Fired in the background by `npm run dev:fresh` so the browser pops up
// once Next is actually serving (not against a still-booting socket).

import { spawn } from "node:child_process";

const url = process.env.JARVIS_UI_URL || "http://localhost:3001";
const maxAttempts = 120; // ~60s at 500ms — covers cold Next boots
const intervalMs = 500;

async function ping() {
  try {
    const res = await fetch(url, { signal: AbortSignal.timeout(1000) });
    return res.status < 500;
  } catch {
    return false;
  }
}

for (let i = 0; i < maxAttempts; i++) {
  if (await ping()) {
    // `start chrome <url>` on Windows; falls through to system handler
    // if Chrome isn't on PATH (rare — installer registers it).
    spawn("cmd", ["/c", "start", "chrome", url], {
      detached: true,
      stdio: "ignore",
    }).unref();
    process.exit(0);
  }
  await new Promise((r) => setTimeout(r, intervalMs));
}

console.error(`open-when-ready: timed out waiting for ${url}`);
process.exit(1);
