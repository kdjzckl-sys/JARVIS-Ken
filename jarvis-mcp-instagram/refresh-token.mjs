/**
 * refresh-token.mjs — extend the 60-day Instagram token by another 60 days.
 *
 *   node refresh-token.mjs
 *
 * Reads INSTAGRAM_ACCESS_TOKEN from the environment and calls the ig_refresh_token
 * grant. Constraints Meta imposes, both worth knowing before you schedule this:
 *
 *   - The token must be at least 24 HOURS OLD. Refreshing a token you minted
 *     minutes ago fails.
 *   - The token must not have EXPIRED yet. There is no refresh-after-expiry — a
 *     lapsed token means re-running the full get-token.mjs OAuth flow. So this is
 *     a perishable credential with a hard deadline, exactly like the LinkedIn one
 *     and the model pins: a listing is not an entitlement, and a token that worked
 *     last month is not a token that works today.
 *
 * Run it roughly monthly. It does NOT write the env var for you — Windows user
 * env vars are yours to set, and this script deliberately does not shell out.
 */

const isUnset = (v) => !v || (v.startsWith("${") && v.endsWith("}"));
const raw = process.env.INSTAGRAM_ACCESS_TOKEN ?? "";
const TOKEN = isUnset(raw) ? "" : raw;
const TOKEN_OUT = process.env.INSTAGRAM_TOKEN_OUT ?? "";

if (!TOKEN) {
  console.error("INSTAGRAM_ACCESS_TOKEN is not set — nothing to refresh. Mint one with get-token.mjs.");
  process.exit(2);
}

const url =
  "https://graph.instagram.com/refresh_access_token?" +
  new URLSearchParams({ grant_type: "ig_refresh_token", access_token: TOKEN }).toString();

const res = await fetch(url);
const data = await res.json();

if (!res.ok || !data.access_token) {
  console.error("Refresh failed:", JSON.stringify(data, null, 2));
  console.error("\nIf the token has already expired, refresh is not possible — re-run:");
  console.error("   node get-token.mjs");
  process.exit(1);
}

const days = Math.round((data.expires_in ?? 0) / 86400);

if (TOKEN_OUT) {
  const { writeFileSync } = await import("node:fs");
  writeFileSync(TOKEN_OUT, data.access_token, { mode: 0o600 });
  console.log(`[OK] refreshed (valid ~${days} days) and written to the sink file. Not printed.`);
  process.exit(0);
}

console.log(`\nRefreshed access token (valid ~${days} days):\n`);
console.log(data.access_token + "\n");
console.log("Replace the stored value — paste at the prompt, never on the command line:\n");
console.log('   [Environment]::SetEnvironmentVariable("INSTAGRAM_ACCESS_TOKEN", (Read-Host "token"), "User")\n');
console.log("Then restart Claude Code so the MCP server respawns with it.\n");
