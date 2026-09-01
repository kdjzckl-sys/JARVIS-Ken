/**
 * get-token.mjs — one-time helper to mint a 60-day Instagram access token.
 *
 * Runs Meta's "Business Login for Instagram" OAuth flow, then immediately does
 * the short-lived -> long-lived exchange, so you end up with the only token this
 * connector actually wants: a 60-day one.
 *
 *   $env:INSTAGRAM_APP_ID="..."       (Meta app -> Instagram -> API setup with Instagram login)
 *   $env:INSTAGRAM_APP_SECRET="..."
 *   node get-token.mjs
 *
 * WHY YOU PASTE A URL INSTEAD OF US RUNNING A LOCAL SERVER: Meta requires the
 * OAuth redirect URI to be HTTPS, so the usual "listen on http://localhost and
 * catch the redirect" trick does not apply cleanly. Nothing needs to be listening
 * on the redirect target though — Meta redirects YOUR BROWSER there, it never
 * fetches it itself. So the browser lands on a dead URL whose address bar still
 * contains the authorization code. You copy that address bar; we do the rest.
 * Fewer moving parts than a self-signed cert, and it works whichever scheme Meta
 * accepts for your app.
 *
 * Prereqs in the Meta app (developers.facebook.com/apps):
 *   - Your IG account is a PROFESSIONAL account (Business or Creator).
 *   - Product "Instagram" -> "API setup with Instagram login".
 *   - Under "Business login settings", add the exact redirect URI you use below.
 *   - Add yourself under Roles so you can authorize before App Review.
 */
import { createInterface } from "node:readline/promises";
import { stdin, stdout } from "node:process";
import { writeFileSync } from "node:fs";

const APP_ID = process.env.INSTAGRAM_APP_ID ?? "";
const APP_SECRET = process.env.INSTAGRAM_APP_SECRET ?? "";
// Must match a redirect URI registered in the app EXACTLY, character for character.
const REDIRECT = process.env.INSTAGRAM_REDIRECT_URI ?? "https://localhost:8911/callback";
// Optional: absolute path to write the token to INSTEAD of printing it. Use this
// whenever the mint is driven by something that records stdout.
const TOKEN_OUT = process.env.INSTAGRAM_TOKEN_OUT ?? "";

const SCOPE = "instagram_business_basic,instagram_business_content_publish";

if (!APP_ID || !APP_SECRET) {
  console.error("Set INSTAGRAM_APP_ID and INSTAGRAM_APP_SECRET first (Meta app -> Instagram -> API setup).");
  process.exit(2);
}

const authUrl =
  "https://www.instagram.com/oauth/authorize?" +
  new URLSearchParams({
    client_id: APP_ID,
    redirect_uri: REDIRECT,
    response_type: "code",
    scope: SCOPE,
  }).toString();

console.log("\n1. Open this URL, sign in as YOURSELF, and approve:\n");
console.log("   " + authUrl + "\n");
console.log("2. Your browser will land on a page that fails to load. That is expected —");
console.log("   nothing is listening there. COPY THE WHOLE ADDRESS BAR anyway.\n");

const rl = createInterface({ input: stdin, output: stdout });
const pasted = (await rl.question("3. Paste the redirected URL (or just the code): ")).trim();
rl.close();

let code = pasted;
if (pasted.includes("?") || pasted.includes("code=")) {
  try {
    // The redirect may be on a scheme/host that URL() accepts fine; if not, fall
    // back to a plain regex over the query string.
    code = new URL(pasted).searchParams.get("code") ?? "";
  } catch {
    code = /[?&]code=([^&\s]+)/.exec(pasted)?.[1] ?? "";
  }
}
// Meta appends "#_" to the redirect; it is not part of the code.
code = decodeURIComponent(code || "").replace(/#_$/, "");

if (!code) {
  console.error("\nNo authorization code found in what you pasted. Aborted.");
  process.exit(1);
}

// ── Step 1: code -> short-lived token (1 hour) ────────────────────────────────

const shortRes = await fetch("https://api.instagram.com/oauth/access_token", {
  method: "POST",
  headers: { "Content-Type": "application/x-www-form-urlencoded" },
  body: new URLSearchParams({
    client_id: APP_ID,
    client_secret: APP_SECRET,
    grant_type: "authorization_code",
    redirect_uri: REDIRECT,
    code,
  }).toString(),
});
const short = await shortRes.json();
if (!shortRes.ok || !short.access_token) {
  console.error("\nShort-lived token exchange failed:", JSON.stringify(short, null, 2));
  console.error("\nMost common cause: redirect_uri does not match the app config EXACTLY,");
  console.error(`or the code was already used. Using redirect_uri: ${REDIRECT}`);
  process.exit(1);
}

console.log(`\n[OK] short-lived token acquired for user_id ${short.user_id}`);
console.log(`     granted permissions: ${short.permissions ?? "(not reported)"}`);

// ── Step 2: short-lived -> long-lived token (60 days) ─────────────────────────

const longUrl =
  "https://graph.instagram.com/access_token?" +
  new URLSearchParams({
    grant_type: "ig_exchange_token",
    client_secret: APP_SECRET,
    access_token: short.access_token,
  }).toString();

const longRes = await fetch(longUrl);
const long = await longRes.json();
if (!longRes.ok || !long.access_token) {
  console.error("\nLong-lived exchange failed:", JSON.stringify(long, null, 2));
  process.exit(1);
}

const days = Math.round((long.expires_in ?? 0) / 86400);

if (TOKEN_OUT) {
  // Sink mode: write the token to a file instead of printing it. A token echoed to
  // a console is a token in whatever records that console. The caller reads the
  // file, stores it, and deletes it.
  writeFileSync(TOKEN_OUT, long.access_token, { mode: 0o600 });
  console.log(
    `[OK] long-lived token captured (valid ~${days} days, ${long.access_token.length} chars) ` +
      "and written to the sink file. Not printed.",
  );
  process.exit(0);
}

console.log(`\nLong-lived access token (valid ~${days} days):\n`);
console.log(long.access_token + "\n");
console.log("Store it as a Windows user env var. Run this and PASTE the token at the");
console.log("prompt — do not put it on the command line: PSReadLine writes your command");
console.log("history to disk in plaintext, and `setx` also truncates past 1024 chars.\n");
console.log('   [Environment]::SetEnvironmentVariable("INSTAGRAM_ACCESS_TOKEN", (Read-Host "token"), "User")\n');
console.log("Then close + reopen the terminal, and restart Claude Code / Cursor so the");
console.log("MCP servers respawn with it.\n");
console.log(`Refresh it before ~${days} days with:  node refresh-token.mjs\n`);
