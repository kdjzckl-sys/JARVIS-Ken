// GTM engine page -> PDF. Usage: node os/altego/gtm-2026-10/build-pdf.mjs
// Wraps the artifact body in a full document (the artifact host adds the skeleton online),
// renders it in Chromium with print media + light scheme, writes Alt-Ego-GTM-Engine.pdf here.
import { createRequire } from 'node:module';
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, dirname } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
const require = createRequire('C:/Users/lionelke/Downloads/Alt.-Ego-/server/package.json');
const { chromium } = require('playwright');

const here = dirname(fileURLToPath(import.meta.url));
const body = readFileSync(join(here, 'gtm-engine.html'), 'utf8');
const doc = `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<style>html{color-scheme:light}body{margin:0;font:14px system-ui,sans-serif}img{max-width:100%}[hidden]{display:none!important}</style></head><body>${body}</body></html>`;
const dir = join(tmpdir(), 'altego-gtm-pdf'); mkdirSync(dir, { recursive: true });
const src = join(dir, 'gtm.html'); writeFileSync(src, doc);   // page.goto a file: setContent can't load some resources

const out = join(here, 'Alt-Ego-GTM-Engine.pdf');
const b = await chromium.launch();
const p = await b.newPage({ viewport: { width: 1100, height: 1400 } });
await p.emulateMedia({ media: 'print', colorScheme: 'light' });
await p.goto(pathToFileURL(src).href, { waitUntil: 'networkidle' });
await p.evaluate(() => document.fonts.ready);
const fonts = await p.evaluate(() => ['Michroma', 'Inter Tight', 'JetBrains Mono'].map(f => `${f}:${document.fonts.check(`16px "${f}"`)}`));
await p.pdf({
  path: out, format: 'Letter', printBackground: true,
  margin: { top: '0.55in', bottom: '0.6in', left: '0.5in', right: '0.5in' },
  displayHeaderFooter: true,
  headerTemplate: '<span></span>',
  footerTemplate: '<div style="font:8px system-ui,sans-serif;color:#77737f;width:100%;padding:0 0.5in;display:flex;justify-content:space-between"><span>Alt. Ego GTM Engine · PRISM · 22 Oct 2026</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>'
});
await b.close();
console.log('wrote', out, 'fonts', fonts.join(' '));
