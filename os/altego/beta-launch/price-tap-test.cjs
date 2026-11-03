// Behavioural test for the reveal price tap (feat/price-tap-2026-11-02).
// Runs the REAL page code (sliced out of alt-ego-app.html) in node:vm with stubs.
// usage: node os/altego/beta-launch/price-tap-test.cjs <alt-ego-app.html>
'use strict';
const fs = require('fs');
const vm = require('vm');
const NL = String.fromCharCode(10);
const src = fs.readFileSync(process.argv[2], 'utf8').split(String.fromCharCode(13)).join('');

const a = src.indexOf('const PRICE_TIER_IDS');
const b = src.indexOf('function priceTap(');
if (a < 0 || b < 0) throw new Error('price tap code not found');
const close = src.indexOf(NL + '}' + NL, b);
if (close < 0) throw new Error('priceTap close not found');
const code = src.slice(a, close + 2);

let pass = 0, fail = 0;
function check(name, cond) { if (cond) { pass++; console.log('PASS ' + name); } else { fail++; console.log('FAIL ' + name); } }

function world(opts) {
  opts = opts || {};
  const events = [];
  let ioCallback = null, ioDisconnected = 0;
  const mkBtn = tier => { const at = { 'aria-pressed': 'false', 'data-price-tier': tier };
    return { getAttribute: k => at[k], setAttribute: (k, v) => { at[k] = String(v); } }; };
  const btns = { core: mkBtn('core'), circle: mkBtn('circle') };
  const peek = { hidden: true, querySelectorAll: () => [btns.core, btns.circle] };
  const status = { textContent: 'old' };
  const win = { AE: { track: (n, s, p) => events.push({ n, s, p }) } };
  if (!opts.noIO) {
    win.IntersectionObserver = function (cb) { ioCallback = cb; this.observe = () => {}; this.disconnect = () => { ioDisconnected++; }; };
  }
  const ctx = {
    window: win, console,
    document: {
      getElementById: id => (id === 'price-peek' ? peek : id === 'price-peek-status' ? status : null),
      querySelector: sel => { const m = /data-price-tier="([a-z]+)"/.exec(sel); return m ? (btns[m[1]] || null) : null; }
    },
    originIsNative: () => !!opts.native
  };
  ctx.AE = win.AE;
  if (win.IntersectionObserver) ctx.IntersectionObserver = win.IntersectionObserver;
  vm.createContext(ctx);
  vm.runInContext(code + NL + 'this.__p = { pricePeekPrepare, priceTap };', ctx);
  return { api: ctx.__p, events, btns, peek, status,
    fireIO: hit => ioCallback && ioCallback([{ isIntersecting: hit }]), ioDisconnected: () => ioDisconnected };
}
const names = ev => ev.map(e => e.n + (e.p && e.p.tier ? ':' + e.p.tier : ''));

// 1. web: shown, view only once on screen, once
let w = world();
w.api.pricePeekPrepare();
check('web: section shown, status cleared', w.peek.hidden === false && w.status.textContent === '');
check('web: no view before it is on screen', w.events.length === 0);
w.fireIO(false);
check('web: not intersecting -> still no view', w.events.length === 0);
w.fireIO(true);
check('web: one price_view when on screen', JSON.stringify(names(w.events)) === JSON.stringify(['price_view']));
check('web: view carries step reveal + from reveal only', w.events[0].s === 'reveal' && JSON.stringify(w.events[0].p) === JSON.stringify({ from: 'reveal' }));

// 2. taps: one per tier, status set, pressed state
w.api.priceTap('core');
w.api.priceTap('core');
check('tap core once (double tap ignored)', JSON.stringify(names(w.events)) === JSON.stringify(['price_view', 'price_tap:core']));
check('tap sends tier + from only', JSON.stringify(w.events[1].p) === JSON.stringify({ tier: 'core', from: 'reveal' }));
check('core marked pressed', w.btns.core.getAttribute('aria-pressed') === 'true');
check('status says nothing is charged', /nothing is charged/.test(w.status.textContent));
w.api.priceTap('circle');
check('circle tap counted separately', names(w.events).join() === 'price_view,price_tap:core,price_tap:circle');
w.api.priceTap('pro');
check('unknown tier ignored', w.events.length === 3);

// 3. tap before the observer fired: view is sent first, exactly once
w = world();
w.api.pricePeekPrepare();
w.api.priceTap('circle');
w.fireIO(true);
check('tap before view: view then tap, no second view', names(w.events).join() === 'price_view,price_tap:circle');

// 4. native app: hidden, silent
w = world({ native: true });
w.api.pricePeekPrepare();
check('native: section hidden', w.peek.hidden === true);
check('native: no price_view sent', w.events.length === 0);
w.fireIO(true);
check('native: no observer was attached', w.events.length === 0);

// 5. no IntersectionObserver: view sent at once
w = world({ noIO: true });
w.api.pricePeekPrepare();
check('no IO: view sent immediately', names(w.events).join() === 'price_view');

// 6. re-prepare (reveal repainted after reload): resets and allows a new view
w = world();
w.api.pricePeekPrepare(); w.fireIO(true); w.api.priceTap('core');
w.api.pricePeekPrepare();
check('repaint: pressed state reset', w.btns.core.getAttribute('aria-pressed') === 'false');
check('repaint: old observer disconnected', w.ioDisconnected() >= 1);
w.fireIO(true);
check('repaint: one new view', names(w.events).join() === 'price_view,price_tap:core,price_view');

console.log(pass + ' passed, ' + fail + ' failed');
process.exit(fail ? 1 : 0);
