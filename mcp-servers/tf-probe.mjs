import { chromium } from 'playwright-core';
import fs from 'node:fs';

const OUT = process.env.TEMP + '/tf';
fs.mkdirSync(OUT, { recursive: true });

const browser = await chromium.launch({ executablePath: process.env.TF_CHROME, headless: true });
const ctx = await browser.newContext({ viewport: { width: 1280, height: 860 }, deviceScaleFactor: 1 });
const page = await ctx.newPage();

const errors = [];
page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
page.on('pageerror', e => errors.push('pageerror: ' + e.message));

await page.goto('http://127.0.0.1:3043/', { waitUntil: 'domcontentloaded', timeout: 60000 });
await page.waitForTimeout(2500);

const setup = await page.evaluate(() => ({
  href: location.href,
  docScrollW: document.documentElement.scrollWidth,
  innerW: innerWidth,
  overflowing: [...document.querySelectorAll('*')]
    .filter(e => e.scrollWidth > e.clientWidth + 1 && e.clientWidth > 0)
    .slice(0, 8)
    .map(e => ({ t: e.tagName, c: String(e.className).slice(0, 40), sw: e.scrollWidth, cw: e.clientWidth })),
}));
await page.screenshot({ path: OUT + '/01-setup.png', fullPage: true });

// into a session
await page.locator('button', { hasText: /^Trade / }).first().click();
await page.waitForTimeout(800);
await page.screenshot({ path: OUT + '/02-floor-idle.png' });

const header = await page.evaluate(() => {
  const h = document.querySelector('main > header');
  if (!h) return { err: 'no header' };
  const right = h.children[1];
  return {
    headerW: Math.round(h.getBoundingClientRect().width),
    headerScrollW: h.scrollWidth,
    leftScrollW: h.children[0].scrollWidth,
    leftCW: h.children[0].clientWidth,
    rightScrollW: right.scrollWidth,
    rightCW: right.clientWidth,
    items: [...right.children].map(c => {
      const b = c.getBoundingClientRect();
      return { txt: (c.textContent || '').replace(/\s+/g, ' ').slice(0, 24), x: Math.round(b.left), w: Math.round(b.width), sw: c.scrollWidth, cw: c.clientWidth };
    }),
  };
});

// run the tape
await page.locator('main > header button', { hasText: /^Open$/ }).click();
await page.waitForTimeout(1200);
await page.keyboard.press('4');            // 8x
await page.keyboard.press('q');            // post a two-sided quote
await page.waitForTimeout(4000);
await page.screenshot({ path: OUT + '/03-floor-running.png' });

const running = await page.evaluate(() => ({
  docScrollW: document.documentElement.scrollWidth,
  innerW: innerWidth,
  prints: document.body.innerText.includes('no prints yet') ? 0 : 1,
  overflowing: [...document.querySelectorAll('*')]
    .filter(e => e.scrollWidth > e.clientWidth + 1 && e.clientWidth > 0 && !e.className.toString().includes('overflow'))
    .slice(0, 8)
    .map(e => ({ t: e.tagName, c: String(e.className).slice(0, 46), sw: e.scrollWidth, cw: e.clientWidth })),
}));

console.log(JSON.stringify({ setup, header, running, errors: errors.slice(0, 10) }, null, 2));
await browser.close();
