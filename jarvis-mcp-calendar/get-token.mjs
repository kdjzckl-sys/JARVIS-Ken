/**
 * get-token.mjs — one-time authorization per calendar account.
 *
 *   node get-token.mjs google    <account-id>
 *   node get-token.mjs microsoft <account-id>
 *
 * <account-id> must exist in config/calendar-accounts.json; the refresh token is
 * written to that account's creds_dir/token.json (outside the repo, mode 0600).
 * Re-run it per account — that is what makes this multi-account.
 *
 * google    → loopback OAuth with a Desktop client (needs GOOGLE_CLIENT_ID +
 *             GOOGLE_CLIENT_SECRET). Same Google Cloud project as the Gmail
 *             seam — add the calendar scopes to that one consent screen.
 * microsoft → device-code flow with a public client (needs MS_CLIENT_ID only,
 *             no secret). Prints a code you paste at microsoft.com/devicelogin.
 *
 * ICS accounts need nothing here — just `setx <url_env> "<https://…ics>"`.
 */

import http from "node:http";
import crypto from "node:crypto";
import { loadConfig, writeCreds } from "./lib/accounts.mjs";

const [, , providerArg, accountId] = process.argv;

if (!providerArg || !accountId) {
  console.error("Usage: node get-token.mjs <google|microsoft> <account-id>");
  console.error("       (account-id must exist in config/calendar-accounts.json)");
  process.exit(2);
}

const cfg = loadConfig();
if (cfg.error) {
  console.error(cfg.error);
  process.exit(2);
}
const account = cfg.accounts[accountId];
if (!account) {
  console.error(`Unknown account "${accountId}". Configured: ${Object.keys(cfg.accounts).join(", ") || "(none)"}`);
  process.exit(2);
}
if (account.provider !== providerArg) {
  console.error(`Account "${accountId}" is provider "${account.provider}", not "${providerArg}".`);
  process.exit(2);
}
if (!account.creds_dir) {
  console.error(`Account "${accountId}" has no creds_dir in config.`);
  process.exit(2);
}

if (providerArg === "google") await googleFlow();
else if (providerArg === "microsoft") await microsoftFlow();
else {
  console.error(`Provider "${providerArg}" needs no token (ics accounts use an env var).`);
  process.exit(2);
}

// ── Google: loopback authorization-code flow ─────────────────────────────────

async function googleFlow() {
  const CLIENT_ID = process.env.GOOGLE_CLIENT_ID ?? "";
  const CLIENT_SECRET = process.env.GOOGLE_CLIENT_SECRET ?? "";
  if (!CLIENT_ID || !CLIENT_SECRET) {
    console.error(
      "Set GOOGLE_CLIENT_ID and GOOGLE_CLIENT_SECRET first (Google Cloud → APIs & Services →\n" +
        "Credentials → OAuth client ID → Desktop app). Same project as the Gmail seam.",
    );
    process.exit(2);
  }

  const PORT = 8912;
  const REDIRECT = `http://localhost:${PORT}/callback`;
  const SCOPE = [
    "https://www.googleapis.com/auth/calendar.readonly",
    "https://www.googleapis.com/auth/calendar.events",
  ].join(" ");

  const state = crypto.randomBytes(16).toString("hex");
  const verifier = crypto.randomBytes(32).toString("base64url");
  const challenge = crypto.createHash("sha256").update(verifier).digest("base64url");

  const authUrl =
    "https://accounts.google.com/o/oauth2/v2/auth?" +
    new URLSearchParams({
      client_id: CLIENT_ID,
      redirect_uri: REDIRECT,
      response_type: "code",
      scope: SCOPE,
      access_type: "offline",
      prompt: "consent", // force a refresh_token even on re-auth
      state,
      code_challenge: challenge,
      code_challenge_method: "S256",
      login_hint: account.address ?? "",
    }).toString();

  console.log(`\nAuthorizing account "${accountId}"${account.address ? ` (${account.address})` : ""}.\n`);
  console.log("1. Open this URL and sign in AS THAT ACCOUNT — not any other one:\n");
  console.log("   " + authUrl + "\n");
  console.log(`2. Waiting for the redirect on ${REDIRECT} ...\n`);

  const srv = http.createServer(async (req, res) => {
    if (!req.url?.startsWith("/callback")) return void res.writeHead(404).end();
    const url = new URL(req.url, `http://localhost:${PORT}`);
    const code = url.searchParams.get("code");
    const err = url.searchParams.get("error");

    if (err) {
      res.writeHead(400, { "Content-Type": "text/plain" }).end(`OAuth error: ${err}`);
      console.error("OAuth error:", err, url.searchParams.get("error_description"));
      process.exit(1);
    }
    if (url.searchParams.get("state") !== state) {
      res.writeHead(400, { "Content-Type": "text/plain" }).end("State mismatch — aborted.");
      console.error("State mismatch — possible CSRF. Aborted.");
      process.exit(1);
    }

    try {
      const tokenRes = await fetch("https://oauth2.googleapis.com/token", {
        method: "POST",
        headers: { "Content-Type": "application/x-www-form-urlencoded" },
        body: new URLSearchParams({
          code,
          client_id: CLIENT_ID,
          client_secret: CLIENT_SECRET,
          redirect_uri: REDIRECT,
          grant_type: "authorization_code",
          code_verifier: verifier,
        }).toString(),
      });
      const tok = await tokenRes.json();
      if (!tokenRes.ok || !tok.refresh_token) {
        res.writeHead(400, { "Content-Type": "text/plain" }).end("Token exchange failed — see console.");
        console.error("Token exchange failed:", tok);
        if (tokenRes.ok && !tok.refresh_token) {
          console.error("\nGoogle returned no refresh_token. Revoke the app at myaccount.google.com/permissions and re-run.");
        }
        process.exit(1);
      }
      res.writeHead(200, { "Content-Type": "text/html" }).end(
        `<h2>Authorized — ${accountId}</h2><p>Back to the terminal. You can close this tab.</p>`,
      );
      const file = writeCreds(account.creds_dir, {
        provider: "google",
        account: accountId,
        address: account.address ?? null,
        client_id: CLIENT_ID,
        client_secret: CLIENT_SECRET,
        refresh_token: tok.refresh_token,
        scopes: SCOPE,
        obtained: new Date().toISOString(),
      });
      console.log(`\n✅ Saved to ${file}\n`);
      console.log("Restart Claude Code, then call calendar_accounts — this one should read authorized:true.\n");
      console.log("If the OAuth consent screen is still in TESTING, publish it to Production —\n" +
        "testing refresh tokens die after 7 days and every account goes dark at once.\n");
      srv.close();
      process.exit(0);
    } catch (e) {
      res.writeHead(500).end("Error — see console.");
      console.error(e);
      process.exit(1);
    }
  });
  srv.listen(PORT);
}

// ── Microsoft: device-code flow (public client, no secret) ────────────────────

async function microsoftFlow() {
  const CLIENT_ID = process.env.MS_CLIENT_ID ?? "";
  const TENANT = process.env.MS_TENANT ?? "common";
  const SCOPE = "offline_access Calendars.ReadWrite";
  if (!CLIENT_ID) {
    console.error(
      "Set MS_CLIENT_ID first (Azure Portal → App registrations → New registration →\n" +
        'Accounts: "any org directory + personal Microsoft accounts" → Authentication →\n' +
        'enable "Allow public client flows"). No client secret needed.',
    );
    process.exit(2);
  }

  const base = `https://login.microsoftonline.com/${encodeURIComponent(TENANT)}/oauth2/v2.0`;
  const dcRes = await fetch(`${base}/devicecode`, {
    method: "POST",
    headers: { "Content-Type": "application/x-www-form-urlencoded" },
    body: new URLSearchParams({ client_id: CLIENT_ID, scope: SCOPE }).toString(),
  });
  const dc = await dcRes.json();
  if (!dcRes.ok) {
    console.error("Device-code request failed:", dc.error_description ?? dc);
    process.exit(1);
  }

  console.log(`\nAuthorizing account "${accountId}"${account.address ? ` (${account.address})` : ""}.\n`);
  console.log(`   ${dc.message}\n`);
  console.log("   Sign in AS THAT ACCOUNT. Waiting…\n");

  const deadline = Date.now() + (dc.expires_in ?? 900) * 1000;
  const intervalMs = Math.max(5, dc.interval ?? 5) * 1000;

  while (Date.now() < deadline) {
    await new Promise((r) => setTimeout(r, intervalMs));
    const res = await fetch(`${base}/token`, {
      method: "POST",
      headers: { "Content-Type": "application/x-www-form-urlencoded" },
      body: new URLSearchParams({
        grant_type: "urn:ietf:params:oauth:grant-type:device_code",
        client_id: CLIENT_ID,
        device_code: dc.device_code,
      }).toString(),
    });
    const tok = await res.json();
    if (res.ok && tok.refresh_token) {
      const file = writeCreds(account.creds_dir, {
        provider: "microsoft",
        account: accountId,
        address: account.address ?? null,
        client_id: CLIENT_ID,
        tenant: TENANT,
        refresh_token: tok.refresh_token,
        scopes: SCOPE,
        obtained: new Date().toISOString(),
      });
      console.log(`\n✅ Saved to ${file}\n`);
      console.log("Restart Claude Code, then call calendar_accounts.\n");
      process.exit(0);
    }
    if (tok.error === "authorization_pending") continue;
    if (tok.error === "slow_down") continue;
    console.error("Authorization failed:", tok.error_description ?? tok.error ?? res.status);
    if (tok.error === "invalid_client") {
      console.error('Hint: the app registration needs Authentication → "Allow public client flows" = Yes.');
    }
    process.exit(1);
  }
  console.error("Timed out waiting for you to approve the device code.");
  process.exit(1);
}
