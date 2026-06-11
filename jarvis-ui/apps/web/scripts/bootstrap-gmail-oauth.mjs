#!/usr/bin/env node
/**
 * One-time Gmail OAuth bootstrap for hermes-mail Path 2 (write capability).
 *
 * Reuses the SAME Google Cloud OAuth client as the Calendar bootstrap
 * (GOOGLE_CLIENT_ID + GOOGLE_CLIENT_SECRET in apps/web/.env.local) — you do NOT
 * need a new project. You DO need to, one time, in Google Cloud Console:
 *   1. Enable the Gmail API for the project.
 *   2. On the OAuth consent screen, add the scope below (gmail.modify) and add
 *      yourself as a Test user (so an unverified app can consent).
 * Then:
 *   3. Ensure the redirect URI http://localhost:3030/oauth2/callback is on the
 *      OAuth client (the Calendar bootstrap already added it).
 *   4. node scripts/bootstrap-gmail-oauth.mjs
 *   5. Browser opens to the Google consent screen -> click Allow.
 *   6. Script writes GMAIL_REFRESH_TOKEN into .env.local. Done.
 *
 * SCOPE: gmail.modify is the minimal scope that covers BOTH applying labels to
 * threads (threads.modify) AND creating drafts (drafts.create). Gmail has no
 * "labels+drafts but not send" scope, so this token can technically send — but
 * the only consumer (scripts/gmail-apply.mjs) has NO send code path, and the
 * triage agent is read-only. Send is prevented at the app layer, not the scope.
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
const SCOPES = ["https://www.googleapis.com/auth/gmail.modify"];
const TOKEN_VAR = "GMAIL_REFRESH_TOKEN";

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
        '<html><body style="font-family: ui-sans-serif; padding: 2rem;"><h2>Gmail connected.</h2><p>You can close this tab and return to the terminal.</p></body></html>',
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
