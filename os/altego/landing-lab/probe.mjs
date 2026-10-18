#!/usr/bin/env node
// Landing-page probe: deterministic, no model, no spend (Class C).
// Measures the Alt. Ego landing page at phone + desktop and writes a JSON
// snapshot to runs/<date>-<label>.json plus full-page screenshots.
//
//   node os/altego/landing-lab/probe.mjs [--base URL] [--label name]
//
// It ABORTS its own /api/events beacons so a probe run never shows up as a
// visit in the friends-beta funnel.
import { createRequire } from 'node:module';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
const require = createRequire('C:/Users/lionelke/Downloads/Alt.-Ego-/server/package.json');
const { chromium } = require('playwright');

const args = process.argv.slice(2);
const opt = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };
const BASE = opt('--base', 'https://altego-backend.onrender.com').replace(/\/+$/, '');
const LABEL = opt('--label', 'baseline');
const day = new Date().toISOString().slice(0, 10);
const outDir = path.join(here, 'runs');
fs.mkdirSync(outDir, { recursive: true });

const VIEWPORTS = [
  { name: 'phone', width: 390, height: 844, mobile: true },
  { name: 'desktop', width: 1440, height: 900, mobile: false },
];

// Runs inside the page.
function measure() {
  const vw = innerWidth, vh = innerHeight;
  const parse = (c) => { const m = c && c.match(/rgba?\(([^)]+)\)/); if (!m) return null; const p = m[1].split(',').map(s => parseFloat(s)); return { r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1 }; };
  const lum = ({ r, g, b }) => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }; return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b); };
  const ratio = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };
  const bodyBg = parse(getComputedStyle(document.body).backgroundColor) || { r: 11, g: 10, b: 18, a: 1 };
  const bgOf = (el) => { for (let n = el; n && n.nodeType === 1; n = n.parentElement) { const c = parse(getComputedStyle(n).backgroundColor); if (c && c.a > 0.5) return c; } return bodyBg.a > 0.5 ? bodyBg : { r: 11, g: 10, b: 18, a: 1 }; };
  const visible = (el) => { const r = el.getBoundingClientRect(); const s = getComputedStyle(el); return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none' && parseFloat(s.opacity) > 0.05; };

  // Text leaves
  const texts = [];
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  while (walker.nextNode()) {
    const t = walker.currentNode; const s = t.textContent.trim(); if (s.length < 2) continue;
    const el = t.parentElement; if (!el || !visible(el) || el.closest('script,style,svg,noscript')) continue;
    const cs = getComputedStyle(el); const fg = parse(cs.color); if (!fg) continue;
    const size = parseFloat(cs.fontSize), weight = parseInt(cs.fontWeight, 10) || 400;
    const large = size >= 24 || (size >= 18.66 && weight >= 700);
    // gradient / clipped text can't be measured by color; mark it
    const clipped = cs.webkitBackgroundClip === 'text' || cs.backgroundClip === 'text' || fg.a < 0.05;
    const cr = clipped ? null : ratio(fg, bgOf(el));
    texts.push({ s: s.slice(0, 70), size, weight, family: cs.fontFamily.split(',')[0].replace(/["']/g, ''), cr: cr && +cr.toFixed(2), need: large ? 3 : 4.5, top: Math.round(el.getBoundingClientRect().top + scrollY) });
  }
  const lowContrast = texts.filter(t => t.cr !== null && t.cr < t.need);
  const tiny = texts.filter(t => t.size < 13);

  // Tap targets
  const targets = [...document.querySelectorAll('a[href],button,input,[role=button]')].filter(visible).map(el => { const r = el.getBoundingClientRect(); return { label: (el.innerText || el.getAttribute('aria-label') || el.name || el.tagName).trim().slice(0, 40), w: Math.round(r.width), h: Math.round(r.height) }; });
  const smallTargets = targets.filter(t => t.h < 44 || t.w < 44);

  // CTA above the fold
  // [data-ae-cta="hero"] = the simple landing (2026-10-16); .btn-primary = the long page before it.
  const cta = document.querySelector('[data-ae-cta="hero"]') || document.querySelector('.btn-primary');
  const ctaBox = cta && cta.getBoundingClientRect();

  // Brand
  const bodyText = document.body.innerText;
  const count = (re) => (bodyText.match(re) || []).length;
  const brandEls = [...document.querySelectorAll('.brand, .footer-brand, .brand-art, .hero-eyebrow')].filter(visible).map(el => ({ cls: el.className, family: getComputedStyle(el).fontFamily.split(',')[0].replace(/["']/g, ''), style: getComputedStyle(el).fontStyle, text: el.innerText.trim().slice(0, 40), img: !!el.querySelector('img[src]') && el.querySelector('img').complete && el.querySelector('img').naturalWidth > 0 }));
  const families = [...new Set(texts.map(t => t.family))];
  const colorSet = new Set(texts.map(t => t.cr === null ? 'clip' : getComputedStyle(document.body).color));
  const accentHues = new Set();
  for (const el of document.querySelectorAll('body *')) { if (!visible(el)) continue; const c = parse(getComputedStyle(el).color); if (!c) continue; const mx = Math.max(c.r, c.g, c.b), mn = Math.min(c.r, c.g, c.b); if (mx - mn < 40) continue; let h; const d = mx - mn; if (mx === c.r) h = ((c.g - c.b) / d) % 6; else if (mx === c.g) h = (c.b - c.r) / d + 2; else h = (c.r - c.g) / d + 4; accentHues.add(Math.round(((h * 60 + 360) % 360) / 30) * 30); }

  const imgs = [...document.images].filter(visible).map(i => ({ src: (i.currentSrc || i.src).split('/').slice(-2).join('/'), w: i.naturalWidth }));
  const nav = performance.getEntriesByType('navigation')[0] || {};
  const res = performance.getEntriesByType('resource');
  const bytes = res.reduce((a, r) => a + (r.transferSize || 0), nav.transferSize || 0);

  return {
    viewport: { vw, vh },
    overflowX: document.documentElement.scrollWidth > vw + 1,
    pageHeight: document.documentElement.scrollHeight,
    folds: +(document.documentElement.scrollHeight / vh).toFixed(1),
    cta: ctaBox ? { text: cta.innerText.trim(), top: Math.round(ctaBox.top), aboveFold: ctaBox.bottom <= vh, h: Math.round(ctaBox.height) } : null,
    text: { leaves: texts.length, words: bodyText.split(/\s+/).filter(Boolean).length, emDashes: count(/—/g), minSize: Math.min(...texts.map(t => t.size)), tinyCount: tiny.length, tinySample: tiny.slice(0, 6), families },
    contrast: { failures: lowContrast.length, worst: lowContrast.sort((a, b) => a.cr - b.cr).slice(0, 10), unmeasurable: texts.filter(t => t.cr === null).length },
    targets: { total: targets.length, under44: smallTargets.length, sample: smallTargets.slice(0, 10) },
    brand: { chasingGreatness: count(/chasing greatness/gi), altEgo: count(/alt\.\s?ego/gi), oldTagline: count(/universe of becoming/gi), wordmarks: brandEls, accentHueBuckets: [...accentHues].sort((a, b) => a - b) },
    claims: { emailSignIn: count(/sign in with your email|no password/gi), preBeta: count(/pre-beta|waitlist|hold a place|first wave/gi) },
    product: { images: imgs, realProductShots: imgs.filter(i => !/brand\//.test(i.src)).length },
    motion: { runningAnimations: document.getAnimations().length, reducedMotionRule: [...document.styleSheets].some(ss => { try { return [...ss.cssRules].some(r => r.conditionText && /reduced-motion/.test(r.conditionText)); } catch { return false; } }) },
    perf: { domContentLoadedMs: Math.round(nav.domContentLoadedEventEnd || 0), loadMs: Math.round(nav.loadEventEnd || 0), transferKB: Math.round(bytes / 1024), requests: res.length + 1 },
  };
}

const browser = await chromium.launch();
const result = { base: BASE, label: LABEL, at: new Date().toISOString(), viewports: {} };
for (const v of VIEWPORTS) {
  const ctx = await browser.newContext({ viewport: { width: v.width, height: v.height }, isMobile: v.mobile, hasTouch: v.mobile, deviceScaleFactor: v.mobile ? 2 : 1 });
  const page = await ctx.newPage();
  await page.route('**/api/events', r => r.abort());
  await page.goto(BASE + '/', { waitUntil: 'networkidle', timeout: 60000 });
  // Scroll through once so reveal-on-scroll sections render, then back to top.
  await page.evaluate(async () => { for (let y = 0; y < document.documentElement.scrollHeight; y += innerHeight / 2) { scrollTo(0, y); await new Promise(r => setTimeout(r, 120)); } scrollTo(0, 0); await new Promise(r => setTimeout(r, 400)); });
  result.viewports[v.name] = await page.evaluate(measure);
  await page.screenshot({ path: path.join(outDir, `${day}-${LABEL}-${v.name}-fold.png`) });
  await page.screenshot({ path: path.join(outDir, `${day}-${LABEL}-${v.name}-full.png`), fullPage: true });
  await ctx.close();
}
await browser.close();
const file = path.join(outDir, `${day}-${LABEL}.json`);
fs.writeFileSync(file, JSON.stringify(result, null, 2));
console.log(file);
