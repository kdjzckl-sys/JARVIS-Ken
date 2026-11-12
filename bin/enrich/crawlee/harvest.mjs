// Decision-maker email harvest from each firm's OWN site, on Apify's open-source Crawlee
// (github.com/apify/crawlee, @crawlee/cheerio pinned in package.json). Class C: no LLM, no
// Apify cloud, no token. It can only emit addresses it literally read on a page, each with
// the URL it was read from. Matching an address to the decision-maker is match.py's job.
//
// USAGE  node harvest.mjs SEEDS.json OUT.jsonl [maxPagesPerLead=10]
import { CheerioCrawler, Configuration, log } from '@crawlee/cheerio';
import fs from 'node:fs';

const [, , seedsPath, outPath, maxPagesArg] = process.argv;
if (!seedsPath || !outPath) {
  console.error('usage: node harvest.mjs SEEDS.json OUT.jsonl [maxPagesPerLead]');
  process.exit(2);
}
const MAX_PAGES = Number(maxPagesArg || 10);
const seeds = JSON.parse(fs.readFileSync(seedsPath, 'utf8'));
const out = fs.createWriteStream(outPath, { flags: 'w' });
const emit = (o) => out.write(JSON.stringify(o) + '\n');
log.setLevel(log.LEVELS.WARNING);

const LINK = /contact|about|team|staff|agent|people|leader|broker|our-|meet|bio|profile|who-we|attorney|professional|partner|management|company|office|realtor|associate|owner|founder|principal|executive/i;
const PRIORITY = /contact|team|staff|agent|people|leader|meet|bio|profile|broker|owner|founder|principal|executive/i;
const SKIP_EXT = /\.(pdf|jpe?g|png|gif|svg|webp|docx?|xlsx?|zip|mp4|mp3|ics)$/i;
const EMAIL_RE = /[A-Za-z0-9._%+\-]+@[A-Za-z0-9\-]+(?:\.[A-Za-z0-9\-]+)*\.[A-Za-z]{2,24}/g;
const JUNK = /\.(png|jpe?g|gif|svg|webp|css|js)$|sentry|wixpress|example\.|@domain\.|@email\.|yourname|youremail|@2x|godaddy|squarespace|schema\.org|@sentry|placeholder|noreply|no-reply|@mysite|@company\.com/i;
const budget = new Map();

function cfdecode(hex) {
  try {
    const k = parseInt(hex.slice(0, 2), 16);
    let s = '';
    for (let i = 2; i < hex.length; i += 2) s += String.fromCharCode(parseInt(hex.slice(i, i + 2), 16) ^ k);
    return s;
  } catch { return ''; }
}
const bare = (h) => h.toLowerCase().replace(/^www\./, '');
const clean = (e) => e.toLowerCase().replace(/^mailto:/, '').replace(/[.,;:]+$/, '').trim();

const crawler = new CheerioCrawler({
  maxConcurrency: 8,
  maxRequestsPerMinute: 240,
  maxRequestRetries: 1,
  requestHandlerTimeoutSecs: 25,
  navigationTimeoutSecs: 20,
  sameDomainDelaySecs: 1,
  ignoreSslErrors: true,
  respectRobotsTxtFile: true,
  maxRequestsPerCrawl: seeds.length * (MAX_PAGES + 1) + 50,
  async requestHandler({ request, $, body, crawler: c }) {
    const { lead_id, depth } = request.userData;
    const page = request.loadedUrl || request.url;
    const base = new URL(page);
    emit({ type: 'page', lead_id, url: page, depth });
    const text = $('body').text().replace(/\s+/g, ' ');
    const norm = text
      .replace(/\s*[\[(]\s*at\s*[\])]\s*/gi, '@')
      .replace(/\s*[\[(]\s*dot\s*[\])]\s*/gi, '.');
    const found = new Map();
    const add = (e, via, ctx) => {
      e = clean(e);
      if (!e.includes('@') || JUNK.test(e) || e.length > 80) return;
      if (!found.has(e)) found.set(e, { via, ctx });
    };
    $('a[href]').each((_, a) => {
      const href = $(a).attr('href') || '';
      if (/^mailto:/i.test(href)) {
        let e = href.slice(7).split('?')[0];
        try { e = decodeURIComponent(e); } catch { /* keep raw */ }
        const block = $(a).closest('li,p,td,tr,article,section,div').first().text().replace(/\s+/g, ' ').slice(0, 400);
        add(e, 'mailto', block);
      } else if (href.includes('/cdn-cgi/l/email-protection#')) {
        const block = $(a).closest('li,p,td,tr,article,section,div').first().text().replace(/\s+/g, ' ').slice(0, 400);
        add(cfdecode(href.split('#')[1] || ''), 'cloudflare', block);
      }
    });
    $('[data-cfemail]').each((_, el) => {
      const block = $(el).closest('li,p,td,tr,article,section,div').first().text().replace(/\s+/g, ' ').slice(0, 400);
      add(cfdecode($(el).attr('data-cfemail') || ''), 'cloudflare', block);
    });
    for (const m of norm.matchAll(EMAIL_RE)) {
      const i = m.index || 0;
      add(m[0], 'text', norm.slice(Math.max(0, i - 200), i + m[0].length + 200));
    }
    // Addresses inside JSON/schema blocks are often escaped (@, &#64;, &#x40;); bosch found
    // several DM addresses this way that pass 1 missed (2026-11-11).
    const raw = String(body || '')
      .replace(/\\u0040/gi, '@').replace(/&#0*64;/g, '@').replace(/&#x0*40;/gi, '@')
      .replace(/\\u002e/gi, '.').replace(/&#0*46;/g, '.');
    for (const m of raw.matchAll(EMAIL_RE)) add(m[0], 'html', '');
    for (const [email, v] of found) emit({ type: 'email', lead_id, email, url: page, via: v.via, ctx: v.ctx });

    if (depth >= 2) return;
    const used = budget.get(lead_id) || 0;
    if (used >= MAX_PAGES) return;
    const cands = new Map();
    $('a[href]').each((_, a) => {
      let u;
      try { u = new URL($(a).attr('href'), base); } catch { return; }
      if (!/^https?:$/.test(u.protocol) || bare(u.hostname) !== bare(base.hostname)) return;
      if (SKIP_EXT.test(u.pathname)) return;
      const t = $(a).text();
      if (!(LINK.test(u.pathname) || LINK.test(t))) return;
      u.hash = '';
      const score = (PRIORITY.test(u.pathname) || PRIORITY.test(t)) ? 0 : 1;
      if (!cands.has(u.href)) cands.set(u.href, score);
    });
    const next = [...cands.entries()].sort((a, b) => a[1] - b[1]).slice(0, MAX_PAGES - used).map(([u]) => u);
    budget.set(lead_id, used + next.length);
    if (next.length) {
      await c.addRequests(next.map((u) => ({ url: u, uniqueKey: lead_id + '|' + u, userData: { lead_id, depth: depth + 1 } })));
    }
  },
  failedRequestHandler({ request }, err) {
    emit({ type: 'fail', lead_id: request.userData.lead_id, url: request.url, error: String(err && err.message || err).slice(0, 160) });
  },
}, new Configuration({ persistStorage: false, memoryMbytes: Number(process.env.MEM_MB || 800) }));

const start = [];
for (const s of seeds) {
  // REFETCH mode: a seed may carry `pages` (exact URLs an earlier pass already read). They start at
  // depth 2, so nothing new is enqueued; used to re-read pages after an extractor fix.
  (s.pages || []).forEach((p, ord) => {
    let u;
    try { u = new URL(p); } catch { emit({ type: 'fail', lead_id: s.lead_id, url: p, error: 'invalid page url' }); return; }
    if (!/^https?:$/.test(u.protocol)) return;
    start.push({ url: u.href, uniqueKey: s.lead_id + '|' + u.href, userData: { lead_id: s.lead_id, depth: 2 }, ord });
  });
  for (const r of s.roots || []) {
    try { new URL(r); } catch { emit({ type: 'fail', lead_id: s.lead_id, url: r, error: 'invalid seed url' }); continue; }
    if (!/^https?:\/\/[a-z0-9.-]+\.[a-z]{2,24}\/?$/i.test(r)) { emit({ type: 'fail', lead_id: s.lead_id, url: r, error: 'invalid seed url' }); continue; }
    start.push({ url: r, uniqueKey: s.lead_id + '|' + r, userData: { lead_id: s.lead_id, depth: 0 } });
    // DEEP=1: also hit the usual contact/team paths directly. Small-firm sites often build their nav
    // in JavaScript, so Cheerio sees no links to follow and pass 1 stops at the homepage.
    if (process.env.DEEP === '1') {
      for (const p of ['/contact', '/contact-us', '/about', '/about-us', '/team', '/our-team', '/agents', '/our-agents', '/staff', '/meet-the-team']) {
        const u = r.replace(/\/$/, '') + p;
        start.push({ url: u, uniqueKey: s.lead_id + '|' + u, userData: { lead_id: s.lead_id, depth: 1 } });
      }
    }
  }
}
// Round-robin across leads: same-host pages queued back to back stall on sameDomainDelaySecs
// (2026-11-11 refetch ran 38 pages/min that way). Stable sort by per-lead position interleaves them.
start.sort((a, b) => (a.ord || 0) - (b.ord || 0));
for (const r of start) delete r.ord;
const t0 = Date.now();
await crawler.run(start);
out.end();
console.log(JSON.stringify({ seeds: seeds.length, start: start.length, secs: Math.round((Date.now() - t0) / 1000) }));
