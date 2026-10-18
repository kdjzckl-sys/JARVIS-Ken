// Static server for the spike. Serves scratch/ first, then falls back READ-ONLY
// to the Alt.-Ego- checkout for assets (fonts, art, data). Sends the production
// CSP (server.js cspFor(null) @ ef44b13) + nosniff, so a CSP or MIME problem
// shows up here the same way it would on Render.
//   node tools/serve.mjs [port]
import http from "node:http";
import { readFile, stat } from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const SCRATCH = path.join(root, "scratch");
const FALLBACK = "C:/Users/lionelke/Downloads/Alt.-Ego-";
const PORT = Number(process.argv[2] || 3091);
const CSP = [
  "default-src 'self'", "script-src 'self' 'unsafe-inline'",
  "style-src 'self' 'unsafe-inline' https://fonts.googleapis.com", "font-src 'self' https://fonts.gstatic.com",
  "img-src 'self' data:", "connect-src 'self'", "form-action 'self'", "base-uri 'none'",
  "object-src 'none'", "frame-ancestors 'none'",
].join("; ");
const MIME = { ".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8",
  ".mjs": "text/javascript; charset=utf-8", ".css": "text/css", ".json": "application/json",
  ".svg": "image/svg+xml", ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
  ".webp": "image/webp", ".woff2": "font/woff2", ".woff": "font/woff", ".ttf": "font/ttf", ".ico": "image/x-icon" };

async function find(rel) {
  for (const base of [SCRATCH, FALLBACK]) {
    const p = path.join(base, rel);
    if (!p.startsWith(base)) return null; // no traversal
    try { if ((await stat(p)).isFile()) return p; } catch {}
  }
  return null;
}

http.createServer(async (req, res) => {
  const u = new URL(req.url, "http://x");
  let rel = decodeURIComponent(u.pathname);
  if (rel === "/" || rel === "/app") rel = "/alt-ego-app.html";
  const p = await find(path.normalize(rel).replace(/^([/\\])+/, ""));
  res.setHeader("X-Content-Type-Options", "nosniff");
  if (!p) { res.statusCode = 404; res.end("not found"); return; }
  const ext = path.extname(p).toLowerCase();
  res.setHeader("Content-Type", MIME[ext] || "application/octet-stream");
  if (ext === ".html") res.setHeader("Content-Security-Policy", CSP);
  res.end(await readFile(p));
}).listen(PORT, "127.0.0.1", () => console.log("spike server http://127.0.0.1:" + PORT + "/app"));
