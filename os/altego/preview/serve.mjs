#!/usr/bin/env node
// Alt. Ego live preview (PRISM, 2026-11-04). Kenneth watches every change as it
// happens: the app in a laptop frame and a phone frame, reloading the moment a
// file in the working copy changes, next to a live list of what changed and why.
//
//   node os/altego/preview/serve.mjs --root <alt-ego worktree> [--api http://localhost:3077] [--port 3098]
//
// Localhost only. The app itself sends frame-ancestors 'none' (correct for
// production), so this server serves the app's FRONT-END files straight from the
// working copy without that header, and passes /api/* through to the local app
// server. It never touches the live site or the live database. It refuses to serve
// server/, node_modules/, .git/ or dotfiles (secrets live there).
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
const argv = (k, d) => { const i = process.argv.indexOf(k); return i >= 0 ? process.argv[i + 1] : d; };
const ROOT = path.resolve(argv('--root', ''));
const API = new URL(argv('--api', 'http://localhost:3077'));
const PORT = Number(argv('--port', '3098'));
const LOG = path.join(here, 'CHANGES-LIVE.md');
if (!ROOT || !fs.existsSync(path.join(ROOT, 'alt-ego-app.html'))) {
  console.error('--root must be an Alt. Ego working copy (alt-ego-app.html not found)'); process.exit(2);
}

const TYPES = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.mjs': 'text/javascript',
  '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png',
  '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.webp': 'image/webp', '.ico': 'image/x-icon',
  '.woff2': 'font/woff2', '.woff': 'font/woff', '.ttf': 'font/ttf', '.mp4': 'video/mp4', '.txt': 'text/plain' };
const BLOCKED = /^(server|node_modules|\.git)(\/|$)|(^|\/)\./;
const ALIASES = { '/app': 'alt-ego-app.html', '/': 'index.html' };

// The newest change anywhere the user can see: page files and assets.
function stamp() {
  let newest = 0;
  const walk = (dir, depth) => {
    let ents = [];
    try { ents = fs.readdirSync(dir, { withFileTypes: true }); } catch { return; }
    for (const e of ents) {
      if (e.name.startsWith('.') || e.name === 'node_modules' || e.name === 'server') continue;
      const p = path.join(dir, e.name);
      if (e.isDirectory()) { if (depth < 4) walk(p, depth + 1); }
      else { try { const m = fs.statSync(p).mtimeMs; if (m > newest) newest = m; } catch { /* gone */ } }
    }
  };
  walk(ROOT, 0);
  try { newest = Math.max(newest, fs.statSync(LOG).mtimeMs); } catch { /* no log yet */ }
  return Math.round(newest);
}
function gitInfo() {
  const run = (args) => { try { return execFileSync('git', ['-C', ROOT, ...args], { encoding: 'utf8', timeout: 4000 }).trim(); } catch { return ''; } };
  return { branch: run(['branch', '--show-current']), head: run(['log', '--oneline', '-5']), dirty: run(['status', '--short']) };
}
function send(res, code, type, body) {
  res.writeHead(code, { 'Content-Type': type, 'Cache-Control': 'no-store' });
  res.end(body);
}

http.createServer((req, res) => {
  const u = new URL(req.url, 'http://x');
  if (u.pathname === '/__preview' || u.pathname === '/__preview/') {
    return send(res, 200, TYPES['.html'], fs.readFileSync(path.join(here, 'preview.html')));
  }
  if (u.pathname === '/__preview/reset') {
    // "Start as new visitor": clear this port's saved progress, then open the page.
    // Only same-site paths, so this can't be used to redirect anywhere else.
    const next = u.searchParams.get('next') || '/app';
    const safe = next.startsWith('/') && !next.startsWith('//') && !next.includes('\\') ? next : '/app';
    return send(res, 200, TYPES['.html'], '<!doctype html><meta charset="utf-8"><script>' +
      'try{localStorage.clear();sessionStorage.clear()}catch(e){}location.replace(' + JSON.stringify(safe) + ')</script>');
  }
  if (u.pathname === '/__preview/state') {
    let log = '';
    try { log = fs.readFileSync(LOG, 'utf8'); } catch { /* none */ }
    return send(res, 200, TYPES['.json'], JSON.stringify({ stamp: stamp(), log, git: gitInfo(), root: ROOT }));
  }
  if (u.pathname.startsWith('/api/')) {
    const fwd = http.request({ hostname: API.hostname, port: API.port, path: req.url, method: req.method,
      headers: { ...req.headers, host: API.host } }, (up) => {
      const h = { ...up.headers }; delete h['content-security-policy']; delete h['x-frame-options'];
      res.writeHead(up.statusCode || 502, h); up.pipe(res);
    });
    fwd.on('error', () => send(res, 502, 'text/plain', 'local app server not running on ' + API.host));
    return req.pipe(fwd);
  }
  let rel = ALIASES[u.pathname] || decodeURIComponent(u.pathname).replace(/^\/+/, '');
  if (!path.extname(rel) && fs.existsSync(path.join(ROOT, rel + '.html'))) rel += '.html';
  if (BLOCKED.test(rel)) return send(res, 403, 'text/plain', 'not served by the preview');
  const file = path.resolve(ROOT, rel);
  if (!file.startsWith(ROOT + path.sep)) return send(res, 403, 'text/plain', 'outside the working copy');
  fs.readFile(file, (err, buf) => {
    if (err) return send(res, 404, 'text/plain', 'not found: ' + rel);
    send(res, 200, TYPES[path.extname(file).toLowerCase()] || 'application/octet-stream', buf);
  });
}).listen(PORT, '127.0.0.1', () => {
  console.log('Alt. Ego live preview: http://127.0.0.1:' + PORT + '/__preview');
  console.log('working copy: ' + ROOT + '   api -> ' + API.origin);
});
