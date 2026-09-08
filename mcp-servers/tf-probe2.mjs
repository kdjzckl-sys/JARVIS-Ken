import { chromium } from 'playwright-core';

const browser = await chromium.launch({ executablePath: process.env.TF_CHROME, headless: true });
const ctx = await browser.newContext({ viewport: { width: 1280, height: 860 } });
const page = await ctx.newPage();

const errors = [];
page.on('console', m => { if (m.type() === 'error') errors.push(m.text().slice(0, 160)); });
page.on('pageerror', e => errors.push('pageerror: ' + e.message.slice(0, 160)));

// NO screenshots at all: playwright's screenshot defaults to caret:'hide', which
// writes caret-color onto inputs and can itself look like a hydration diff.
await page.goto('http://127.0.0.1:3043/', { waitUntil: 'domcontentloaded', timeout: 60000 });
await page.waitForTimeout(3000);
const afterHydrate = errors.slice();

// Wait for the probe to resolve before starting, as a person would.
await page.locator('button:not([disabled])', { hasText: /^Trade |^Take the desk/ }).first().waitFor({ timeout: 30000 });
await page.locator('button:not([disabled])', { hasText: /^Trade |^Take the desk/ }).first().click();
await page.waitForTimeout(600);
await page.locator('main > header button', { hasText: /^Open$/ }).click();
await page.keyboard.press('4');
await page.keyboard.press('q');
await page.waitForTimeout(5000);

const probe = (label) => page.evaluate((l) => ({
  label: l,
  docScrollW: document.documentElement.scrollWidth,
  innerW: innerWidth,
  overflow: [...document.querySelectorAll('*')]
    .filter(e => e.scrollWidth > e.clientWidth + 1 && e.clientWidth > 0)
    .map(e => ({ t: e.tagName, c: String(e.className).slice(0, 50), sw: e.scrollWidth, cw: e.clientWidth,
                 truncates: String(e.className).includes('truncate') })),
  fills: (document.body.innerText.match(/nothing working/) ? 0 : 1),
  headerText: document.querySelector('main > header')?.innerText.replace(/\n/g, ' | '),
}), label);

const at1280 = await probe('1280');
await page.setViewportSize({ width: 1536, height: 900 });
await page.waitForTimeout(600);
const at1536 = await probe('1536');
await page.setViewportSize({ width: 1920, height: 1080 });
await page.waitForTimeout(600);
const at1920 = await probe('1920');

console.log(JSON.stringify({ afterHydrate, at1280, at1536, at1920, allErrors: errors }, null, 2));
await browser.close();
