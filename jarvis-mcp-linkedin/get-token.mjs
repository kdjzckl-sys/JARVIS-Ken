/**
 * get-token.mjs — one-time helper to mint a LinkedIn member access token.
 *
 * Runs the 3-legged OAuth flow locally: opens an auth URL, catches the redirect
 * on localhost, exchanges the code for an access token, and prints it. Run this
 * once (and again ~every 60 days when the token expires).
 *
 *   set LINKEDIN_CLIENT_ID=...     (from your LinkedIn app → Auth tab)
 *   set LINKEDIN_CLIENT_SECRET=...
 *   node get-token.mjs
 *
 * Prereqs in the LinkedIn app (developer.linkedin.com):
 *   - Products: "Sign In with LinkedIn using OpenID Connect" + "Share on LinkedIn"
 *   - Authorized redirect URL: http://localhost:8910/callback  (must match exactly)
 */
import http from "node:http";
import crypto from "node:crypto";
import { writeFileSync } from "node:fs";

const CLIENT_ID = process.env.LINKEDIN_CLIENT_ID ?? "";
const CLIENT_SECRET = process.env.LINKEDIN_CLIENT_SECRET ?? "";
const PORT = 8910;
// Optional: absolute path to write the token to INSTEAD of printing it. Use this
// whenever the mint is driven by something that records stdout.
const TOKEN_OUT = process.env.LINKEDIN_TOKEN_OUT ?? "";
const REDIRECT = `http://localhost:${PORT}/callback`;
const SCOPE = "openid profile w_member_social";

if (!CLIENT_ID || !CLIENT_SECRET) {
  console.error("Set LINKEDIN_CLIENT_ID and LINKEDIN_CLIENT_SECRET first (from your LinkedIn app's Auth tab).");
  process.exit(2);
}

const state = crypto.randomBytes(16).toString("hex");
const authUrl =
  "https://www.linkedin.com/oauth/v2/authorization?" +
  new URLSearchParams({
    response_type: "code",
    client_id: CLIENT_ID,
    redirect_uri: REDIRECT,
    scope: SCOPE,
    state,
  }).toString();

console.log("\n1. Open this URL in your browser, sign in as YOURSELF, and approve:\n");
console.log("   " + authUrl + "\n");
console.log(`2. Waiting for the redirect on ${REDIRECT} ...\n`);

const serverHttp = http.createServer(async (req, res) => {
  if (!req.url?.startsWith("/callback")) {
    res.writeHead(404).end();
    return;
  }
  const url = new URL(req.url, `http://localhost:${PORT}`);
  const code = url.searchParams.get("code");
  const returnedState = url.searchParams.get("state");
  const err = url.searchParams.get("error");

  if (err) {
    res.writeHead(400, { "Content-Type": "text/plain" }).end(`OAuth error: ${err}`);
    console.error("OAuth error:", err, url.searchParams.get("error_description"));
    process.exit(1);
  }
  if (returnedState !== state) {
    res.writeHead(400, { "Content-Type": "text/plain" }).end("State mismatch — aborted.");
    console.error("State mismatch — possible CSRF. Aborted.");
    process.exit(1);
  }

  try {
    const tokenRes = await fetch("https://www.linkedin.com/oauth/v2/accessToken", {
      method: "POST",
      headers: { "Content-Type": "application/x-www-form-urlencoded" },
      body: new URLSearchParams({
        grant_type: "authorization_code",
        code,
        client_id: CLIENT_ID,
        client_secret: CLIENT_SECRET,
        redirect_uri: REDIRECT,
      }).toString(),
    });
    const tok = await tokenRes.json();
    if (!tokenRes.ok) {
      res.writeHead(400, { "Content-Type": "text/plain" }).end("Token exchange failed — see console.");
      console.error("Token exchange failed:", tok);
      process.exit(1);
    }
    res.writeHead(200, { "Content-Type": "text/html" }).end(
      "<h2>Got it — token captured.</h2><p>Return to the terminal. You can close this tab.</p>",
    );
    const days = Math.round((tok.expires_in ?? 0) / 86400);
    if (TOKEN_OUT) {
      // Sink mode: write the token to a file instead of printing it. A token echoed
      // to a console is a token in whatever records that console. The caller reads
      // the file, stores it, and deletes it.
      writeFileSync(TOKEN_OUT, tok.access_token, { mode: 0o600 });
      console.log("[OK] token captured (valid ~" + days + " days, " +
        tok.access_token.length + " chars) and written to the sink file. Not printed.");
      serverHttp.close();
      process.exit(0);
    }
    console.log("\n✅ Access token (valid ~" + days + " days):\n");
    console.log(tok.access_token + "\n");
    console.log("Store it as a Windows user env var. Run this and PASTE the token at the");
    console.log("prompt — do not put it on the command line: PSReadLine writes your command");
    console.log("history to disk in plaintext, and `setx` also truncates past 1024 chars.\n");
    console.log('   [Environment]::SetEnvironmentVariable("LINKEDIN_ACCESS_TOKEN", (Read-Host "token"), "User")\n');
    console.log("Then close + reopen the terminal, and restart Claude Code / Cursor so the");
    console.log("MCP servers respawn with it.\n");
    console.log("Re-run this helper when it expires (~" + days + " days).\n");
    serverHttp.close();
    process.exit(0);
  } catch (e) {
    res.writeHead(500).end("Error — see console.");
    console.error(e);
    process.exit(1);
  }
});

serverHttp.on("error", (e) => {
  if (e?.code === "EADDRINUSE") {
    console.error(`\nPort ${PORT} is already in use — close whatever is holding it and re-run.`);
  } else {
    console.error("\nLocal callback server failed:", e?.message ?? e);
  }
  process.exit(1);
});

// Bind loopback only: the redirect is http://localhost:8910/callback, so there is no
// reason to accept the OAuth code from anywhere else on the network.
serverHttp.listen(PORT, "127.0.0.1");
