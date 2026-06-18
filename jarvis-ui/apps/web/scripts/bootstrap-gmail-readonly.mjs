#!/usr/bin/env node
/**
 * One-time Gmail OAuth bootstrap — READ-ONLY (gmail.readonly).
 *
 * For the /markets terminal's "WSJ ✉" newsletter source (lib/gmailNews.ts),
 * which only ever reads mail. This mints a strictly read-only refresh token
 * (cannot send / label / delete) into its OWN env var, kept separate from the
 * gmail.modify token that the hermes-mail draft feature uses.
 *
 * Reuses the SAME Google Cloud OAuth client as the Calendar/Gmail bootstrap
 * (GOOGLE_CLIENT_ID + GOOGLE_CLIENT_SECRET in apps/web/.env.local). One time, in
 * Google Cloud Console:
 *   1. Enable the Gmail API for the project.
 *   2. On the OAuth consent screen, add the scope below (gmail.readonly) and add
 *      yourself as a Test user.
 *   3. Ensure redirect URI http://localhost:3030/oauth2/callback is on the client.
 * Then:
 *   4. node scripts/bootstrap-gmail-readonly.mjs
 *   5. Browser opens to the Google consent screen -> click Allow.
 *   6. Script writes GMAIL_READONLY_REFRESH_TOKEN into .env.local. Done.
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
const SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"];
const TOKEN_VAR = "GMAIL_READONLY_REFRESH_TOKEN";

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

async function writeToken(currentText, token) {
  const line = `${TOKEN_VAR}=${token}`;
  let next;
  if (new RegExp(`^${TOKEN_VAR}=`, "m").test(currentText)) {
    next = currentText.replace(new RegExp(`^${TOKEN_VAR}=.*$`, "m"), line);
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
        '<html><body style="font-family: ui-sans-serif; padding: 2rem;"><h2>Gmail connected (read-only).</h2><p>You can close this tab and return to the terminal.</p></body></html>',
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
      "Google returned no refresh_token. You've likely already granted consent for this client+scope — visit https://myaccount.google.com/permissions, revoke the app, then re-run.",
    );
  }

  await writeToken(text, tokens.refresh_token);
  console.log(`\n[ok] ${TOKEN_VAR} saved to ${ENV_PATH}`);
}

main().catch((e) => {
  console.error("\n[fail]", e?.message ?? e);
  process.exit(1);
});
