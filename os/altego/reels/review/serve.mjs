// Local reel review server. Read-only, localhost only, Range-capable (so seeking works).
// Usage: node os/altego/reels/review/serve.mjs [port]   -> http://127.0.0.1:3091/
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
const repo = path.resolve(here, '../../../..');
const port = Number(process.argv[2] || 3091);
const ALLOW = ['os/altego/reels/', 'areas/reels/queue/altego-'];
const TYPES = { '.html': 'text/html; charset=utf-8', '.mp4': 'video/mp4', '.jpg': 'image/jpeg', '.png': 'image/png', '.json': 'application/json' };

http.createServer((req, res) => {
  let rel = decodeURIComponent(new URL(req.url, 'http://x').pathname).replace(/^\/+/, '');
  if (rel === '') rel = 'os/altego/reels/review/index.html';
  const abs = path.resolve(repo, rel);
  const relNorm = path.relative(repo, abs).split(path.sep).join('/');
  if (relNorm.startsWith('..') || !ALLOW.some(p => relNorm.startsWith(p))) { res.writeHead(403).end('forbidden'); return; }
  fs.stat(abs, (err, st) => {
    if (err || !st.isFile()) { res.writeHead(404).end('not found'); return; }
    const type = TYPES[path.extname(abs).toLowerCase()] || 'application/octet-stream';
    const range = req.headers.range;
    if (range) {
      const m = /bytes=(\d*)-(\d*)/.exec(range);
      let start = m && m[1] ? Number(m[1]) : 0;
      let end = m && m[2] ? Number(m[2]) : st.size - 1;
      if (start >= st.size) { res.writeHead(416, { 'Content-Range': `bytes */${st.size}` }).end(); return; }
      end = Math.min(end, st.size - 1);
      res.writeHead(206, { 'Content-Type': type, 'Accept-Ranges': 'bytes', 'Content-Range': `bytes ${start}-${end}/${st.size}`, 'Content-Length': end - start + 1, 'Cache-Control': 'no-store' });
      fs.createReadStream(abs, { start, end }).pipe(res);
    } else {
      res.writeHead(200, { 'Content-Type': type, 'Accept-Ranges': 'bytes', 'Content-Length': st.size, 'Cache-Control': 'no-store' });
      fs.createReadStream(abs).pipe(res);
    }
  });
}).listen(port, '127.0.0.1', () => console.log(`reel review: http://127.0.0.1:${port}/`));
