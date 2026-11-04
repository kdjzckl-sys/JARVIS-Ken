// Refresh the 60-day Instagram Login long-lived token (must be >=24 h old and not expired). Run weekly or monthly.
// Token goes in the Authorization header, never the URL. UNVERIFIED against the live endpoint: if Meta rejects the
// header form, regenerate the token in the Meta app dashboard (SETUP.md section 3) instead.
// usage: node refresh-ig-token.mjs
import fs from "node:fs";
import { secret, secretsFilePath, redact } from "./lib.mjs";

const tok = secret("IG_ACCESS_TOKEN");
if (!tok) { console.error("IG_ACCESS_TOKEN not set"); process.exit(1); }
const r = await fetch("https://graph.instagram.com/refresh_access_token?grant_type=ig_refresh_token", { headers: { Authorization: `Bearer ${tok}` } });
const j = await r.json().catch(() => ({}));
if (!j.access_token) { console.error("refresh failed:", redact(JSON.stringify(j.error || j)).slice(0, 300)); process.exit(1); }
const f = secretsFilePath();
let txt = fs.readFileSync(f, "utf8");
txt = txt.replace(/^IG_ACCESS_TOKEN=.*$/m, `IG_ACCESS_TOKEN=${j.access_token}`);
fs.writeFileSync(f, txt);
console.error(`IG token refreshed; expires_in ${j.expires_in}s (~${Math.round(j.expires_in / 86400)} days).`);
