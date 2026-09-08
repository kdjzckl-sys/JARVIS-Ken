import { chromium } from 'playwright-core';

const browser = await chromium.launch({ executablePath: process.env.TF_CHROME, headless: true });
const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 } });
const page = await ctx.newPage();
const errors = [];
page.on('pageerror', e => errors.push('pageerror: ' + e.message.slice(0, 200)));
page.on('console', m => { if (m.type() === 'error') errors.push(m.text().slice(0, 120)); });

await page.goto('http://127.0.0.1:3043/', { waitUntil: 'domcontentloaded', timeout: 60000 });
await page.waitForTimeout(3000);

// Wait for the market probe to land BEFORE choosing a mode: it sets the
// default mode when it resolves and would otherwise overwrite the choice.
await page.locator('button:not([disabled])', { hasText: /^Trade |^Take the desk$/ }).first().waitFor({ timeout: 40000 });
// Deterministic and fast: the model's tape, the shortest session.
await page.locator('button', { hasText: /^Simulated$/ }).click();
await page.locator('input[type=range]').first().fill('2');
await page.waitForTimeout(200);

const before = await page.evaluate(() => ({
  rank: document.body.innerText.match(/Your seat\s*\n\s*(\w+)/)?.[1] ?? null,
  xp: localStorage.getItem('trading-floor.player.v1'),
}));

await page.locator('button:not([disabled])', { hasText: /^Take the desk$/ }).click({ timeout: 30000 });
await page.waitForTimeout(500);
await page.locator('main > header button', { hasText: /^Open$/ }).click();
await page.keyboard.press('4');           // 8x
await page.keyboard.press('q');           // post the two-sided quote
// 120 sim-seconds at 8x is ~15s of wall clock; give it room.
await page.waitForSelector('text=Session debrief', { timeout: 90000 });
await page.waitForTimeout(1200);

const results = await page.evaluate(() => {
  const overlay = [...document.querySelectorAll('div.fixed.inset-0')].pop();
  const all = [...document.querySelectorAll('section')];
  const panel = all.find(s => s.innerText.includes('What this session was worth'));
  return {
    found: !!panel,
    text: panel ? panel.innerText : null,
    overlayText: overlay ? overlay.innerText.slice(0, 1600) : null,
    profile: localStorage.getItem('trading-floor.player.v1'),
  };
});

await page.screenshot({ path: process.env.TEMP + '/tf-debrief.png' });
console.log(JSON.stringify({ before, results, errors }, null, 2));
await browser.close();
