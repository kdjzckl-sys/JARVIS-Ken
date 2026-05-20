#!/usr/bin/env node
/**
 * One-time Google OAuth bootstrap for the local jarvis-ui dev server.
 *
 * Usage (from apps/web/):
 *   1. Edit .env.local — put GOOGLE_CLIENT_ID + GOOGLE_CLIENT_SECRET in it.
 *   2. In your Google Cloud Console OAuth client, add this redirect URI:
 *        http://localhost:3030/oauth2/callback
 *   3. node scripts/bootstrap-google-oauth.mjs
 *   4. Browser opens to the Google consent screen → click Allow.
 *   5. Script writes GOOGLE_REFRESH_TOKEN back into .env.local. Done.
 *
 * After bootstrap you never run this again — the refresh token survives
 * indefinitely unless you revoke it.
 */
import { createServer } from "node:http";
import { exec } from "node:child_process";
import { promises as fs } from "node:fs";
import { google } from "googleapis";
import { fileURLToPath } from "node:url";
import path from "node:path";

const ENV_PATH = path.resolve(
  path.dirname(fileURLToPath(import.meta.url)),
  "..",
  ".env.local",
);
const REDIRECT_URI = "http://localhost:3030/oauth2/callback";
const SCOPES = ["https://www.googleapis.com/auth/calendar.readonly"];

async function loadEnvLocal() {
  let text = "";
  try {
    text = await fs.readFile(ENV_PATH, "utf8");
  } catch {
    throw new Error(
      `Could not read ${ENV_PATH}. Copy .env.local.example to .env.local and fill in GOOGLE_CLIENT_ID + GOOGLE_CLIENT_SECRET first.`,
    );
  }
  const env = {};
  for (const line of text.split(/\r?\n/)) {
    const m = line.match(/^\s*([A-Z0-9_]+)\s*=\s*(.*)\s*$/);
    if (m) env[m[1]] = m[2].replace(/^["']|["']$/g, "");
  }
  return { text, env };
}

async function writeRefreshToken(currentText, refreshToken) {
  const line = `GOOGLE_REFRESH_TOKEN=${refreshToken}`;
  let next;
  if (/^GOOGLE_REFRESH_TOKEN=/m.test(currentText)) {
    next = currentText.replace(/^GOOGLE_REFRESH_TOKEN=.*$/m, line);
  } else {
    next = currentText.replace(/\s*$/, "") + "\n" + line + "\n";
  }
  await fs.writeFile(ENV_PATH, next, "utf8");
}

async function main() {
  const { text, env } = await loadEnvLocal();
  const clientId = env.GOOGLE_CLIENT_ID;
  const clientSecret = env.GOOGLE_CLIENT_SECRET;
  if (!clientId || !clientSecret) {
    throw new Error(
      "GOOGLE_CLIENT_ID and GOOGLE_CLIENT_SECRET must be set in apps/web/.env.local before running this script.",
    );
  }

  const oauth2 = new google.auth.OAuth2(clientId, clientSecret, REDIRECT_URI);
  const url = oauth2.generateAuthUrl({
    access_type: "offline",
    prompt: "consent",
    scope: SCOPES,
  });

  console.log("\nOpen this URL in your browser if it doesn't auto-launch:\n");
  console.log(url);
  console.log("\nWaiting for the redirect on http://localhost:3030 ...\n");

  // Best-effort auto-open. Windows = start, mac = open, linux = xdg-open.
  const openCmd =
    process.platform === "win32"
      ? `start "" "${url}"`
      : process.platform === "darwin"
        ? `open "${url}"`
        : `xdg-open "${url}"`;
  exec(openCmd, () => {});

  const code = await new Promise((resolve, reject) => {
    const server = createServer((req, res) => {
      const u = new URL(req.url, "http://localhost:3030");
      if (u.pathname !== "/oauth2/callback") {
        res.writeHead(404);
        res.end("not found");
        return;
      }
      const c = u.searchParams.get("code");
      const err = u.searchParams.get("error");
      if (err) {
        res.writeHead(400, { "Content-Type": "text/plain" });
        res.end(`OAuth error: ${err}. Check the console.`);
        server.close();
        reject(new Error(err));
        return;
      }
      if (!c) {
        res.writeHead(400);
        res.end("no code");
        return;
      }
      res.writeHead(200, { "Content-Type": "text/html" });
      res.end(
        "<html><body style=\"font-family: ui-sans-serif; padding: 2rem;\"><h2>Connected.</h2><p>You can close this tab and return to the terminal.</p></body></html>",
      );
      server.close();
      resolve(c);
    });
    server.listen(3030);
    server.on("error", reject);
  });

  const { tokens } = await oauth2.getToken(code);
  if (!tokens.refresh_token) {
    throw new Error(
      "Google returned no refresh_token. This usually means you've already granted consent for this client — visit https://myaccount.google.com/permissions, revoke the app, then re-run this script.",
    );
  }

  await writeRefreshToken(text, tokens.refresh_token);
  console.log(`\n✓ Refresh token saved to ${ENV_PATH}`);
  console.log("✓ You can now start the dev server: npm run dev\n");
}

main().catch((err) => {
  console.error("\n✗ Bootstrap failed:", err.message);
  process.exit(1);
});
