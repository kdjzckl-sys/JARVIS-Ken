// One-time installed-app OAuth for YouTube (loopback + PKCE, scope youtube.upload ONLY).
// Reads YT_CLIENT_ID / YT_CLIENT_SECRET from secrets.env, opens the consent page, and writes YT_REFRESH_TOKEN
// back into secrets.env. The token is never printed. usage: node get-youtube-token.mjs
import http from "node:http";
import crypto from "node:crypto";
import fs from "node:fs";
import { spawn } from "node:child_process";
import { secret, secretsFilePath } from "./lib.mjs";

// --read mints the SEPARATE analytics token (youtube.readonly + yt-analytics.readonly -> YT_READ_REFRESH_TOKEN) for build/growth.
// Default mints the upload token (youtube.upload -> YT_REFRESH_TOKEN). The two are never the same grant (Ultron P2).
const READ = process.argv.includes("--read");
const TOKEN_KEY = READ ? "YT_READ_REFRESH_TOKEN" : "YT_REFRESH_TOKEN";
const SCOPE = READ ? "https://www.googleapis.com/auth/youtube.readonly https://www.googleapis.com/auth/yt-analytics.readonly" : "https://www.googleapis.com/auth/youtube.upload";
const id = secret("YT_CLIENT_ID"), sec = secret("YT_CLIENT_SECRET");
if (!id || !sec) { console.error(`Put YT_CLIENT_ID and YT_CLIENT_SECRET in ${secretsFilePath()} first (see SETUP.md).`); process.exit(1); }
const verifier = crypto.randomBytes(48).toString("base64url");
const challenge = crypto.createHash("sha256").update(verifier).digest("base64url");
const state = crypto.randomBytes(16).toString("hex");

const server = http.createServer(async (req, res) => {
  const u = new URL(req.url, "http://127.0.0.1");
  if (u.pathname !== "/cb") { res.writeHead(404).end(); return; }
  const done = (code, msg) => { res.writeHead(code, { "Content-Type": "text/plain" }).end(msg); server.close(); };
  if (u.searchParams.get("state") !== state || !u.searchParams.get("code")) return done(400, "state mismatch or no code");
  const body = new URLSearchParams({ code: u.searchParams.get("code"), client_id: id, client_secret: sec, redirect_uri: `http://127.0.0.1:${server.address().port}/cb`, grant_type: "authorization_code", code_verifier: verifier });
  const r = await fetch("https://oauth2.googleapis.com/token", { method: "POST", headers: { "Content-Type": "application/x-www-form-urlencoded" }, body });
  const j = await r.json().catch(() => ({}));
  if (!j.refresh_token) { console.error("No refresh_token returned:", j.error_description || j.error || r.status); return done(500, "failed, see terminal"); }
  const f = secretsFilePath();
  let txt = ""; try { txt = fs.readFileSync(f, "utf8"); } catch { fs.mkdirSync(f.replace(/[\\/][^\\/]+$/, ""), { recursive: true }); }
  const line = `${TOKEN_KEY}=${j.refresh_token}`;
  const re = new RegExp(`^${TOKEN_KEY}=.*$`, "m");
  txt = re.test(txt) ? txt.replace(re, () => line) : txt.replace(/\s*$/, "\n") + line + "\n";
  fs.writeFileSync(f, txt);
  console.error(`${TOKEN_KEY} saved to ${f} (scope: ${j.scope}).`);
  done(200, "Done. You can close this tab.");
});
server.listen(0, "127.0.0.1", () => {
  const port = server.address().port;
  const q = new URLSearchParams({ client_id: id, redirect_uri: `http://127.0.0.1:${port}/cb`, response_type: "code", scope: SCOPE, access_type: "offline", prompt: "consent", code_challenge: challenge, code_challenge_method: "S256", state });
  const url = `https://accounts.google.com/o/oauth2/v2/auth?${q}`;
  console.error("Opening browser. Sign in as the Nap Time Network channel owner. If it does not open, paste this URL:\n" + url);
  spawn("cmd", ["/c", "start", "", url.replace(/&/g, "^&")], { stdio: "ignore", detached: true }).unref();
});
setTimeout(() => { console.error("timed out after 10 min"); process.exit(1); }, 600000).unref();
