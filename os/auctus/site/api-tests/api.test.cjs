// Offline tests for the site's form endpoints (Auctus Website New/api). No network: global fetch is faked.
// Ultron gate 2026-11-22 cases: A1 (CR/LF into the subject), A2 (bidi / zero-width), A4 (unsubscribed:false), plus
// the existing guards (method, origin, config, throttle, honeypot, validation).
//   API_DIR="<checkout>/api" node --test os/auctus/site/api-tests/api.test.cjs
'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const path = require('node:path');

const API_DIR = process.env.API_DIR || 'C:/Users/lionelke/Downloads/Auctus Website New/api';
const contact = require(path.join(API_DIR, 'contact.js'));
const subscribe = require(path.join(API_DIR, 'subscribe.js'));
const mail = require(path.join(API_DIR, '_mail.js'));

let calls = [];
let nextStatus = 200;
global.fetch = async (url, init) => {
  calls.push({ url, body: JSON.parse(init.body) });
  return { ok: nextStatus < 300, status: nextStatus, json: async () => ({ id: 'x' }) };
};

let ipSeq = 0;
function req(body, opts = {}) {
  ipSeq += 1;
  return {
    method: opts.method || 'POST',
    headers: { origin: opts.origin || 'https://auctussystemsops.com', 'x-forwarded-for': opts.ip || `10.0.${Math.floor(ipSeq / 250)}.${ipSeq % 250}` },
    body,
  };
}
function res() {
  return {
    statusCode: 0, headers: {}, out: null,
    setHeader(k, v) { this.headers[k] = v; },
    end(s) { this.out = JSON.parse(s); },
  };
}
function env(extra = {}) {
  process.env.RESEND_API_KEY = 're_test';
  process.env.CONTACT_TO = 'owner@example.com';
  process.env.RESEND_SEGMENT_ID = 'seg_1';
  process.env.MAIL_FROM = 'Auctus <hello@auctussystemsops.com>';
  delete process.env.ALLOWED_ORIGINS;
  process.env.CONFIRM_SUBSCRIBERS = '0';
  Object.assign(process.env, extra);
  calls = [];
  nextStatus = 200;
}
const okMsg = 'Hello, I would like to talk about our intake process.';

test('A1: CR/LF in the name never reaches the contact subject', async () => {
  env();
  const r = res();
  await contact(req({ name: 'Bob\r\nBcc: victim@example.net\r\nX: y', email: 'bob@example.com', message: okMsg }), r);
  assert.equal(r.statusCode, 200);
  const subj = calls[0].body.subject;
  assert.ok(!/[\r\n\t]/.test(subj), subj);
  assert.equal(subj, 'Website message from Bob Bcc: victim@example.net X: y');
});

test('A2: bidi and zero-width characters are stripped from single-line fields', async () => {
  env();
  const r = res();
  await contact(req({ name: 'Ev\u202Eil\u200B Name\u2028x', company: 'Co\u200D\tInc', email: 'e@example.com', message: okMsg }), r);
  const subj = calls[0].body.subject;
  assert.ok(!/[\u202E\u200B\u200D\u2028]/.test(subj), JSON.stringify(subj));
  assert.ok(calls[0].body.text.includes('Company: Co Inc'));
});

test('line() leaves ordinary text alone and caps length', () => {
  assert.equal(mail.line('  Jane O\u2019Brien  ', 100), 'Jane O\u2019Brien');
  assert.equal(mail.line('a'.repeat(300), 60).length, 60);
});

test('A4: POST /contacts carries no unsubscribed field', async () => {
  env();
  const r = res();
  await subscribe(req({ email: 'sub@example.com', first_name: 'Sam' }), r);
  assert.equal(r.statusCode, 200);
  const c = calls.find((x) => x.url.endsWith('/contacts'));
  assert.ok(c, 'contacts call made');
  assert.ok(!('unsubscribed' in c.body), JSON.stringify(c.body));
  assert.deepEqual(c.body.segments, [{ id: 'seg_1' }]);
});

test('subscribe: first_name newlines are flattened before any mail', async () => {
  env();
  await subscribe(req({ email: 'sub2@example.com', first_name: 'Hi\nverify now at https://evil.example/x' }), res());
  for (const c of calls) assert.ok(!/[\r\n]/.test(c.body.subject || ''), c.body.subject);
  const notice = calls.find((x) => x.url.endsWith('/emails'));
  assert.ok(!notice.body.text.split('\n')[0].includes('\n'));
});

test('subscribe with CONFIRM_SUBSCRIBERS=0 mails only the owner notice', async () => {
  env();
  await subscribe(req({ email: 'sub3@example.com' }), res());
  const mails = calls.filter((x) => x.url.endsWith('/emails'));
  assert.equal(mails.length, 1);
  assert.deepEqual(mails[0].body.to, ['owner@example.com']);
});

test('contact success: one mail to the owner, reply-to the visitor', async () => {
  env();
  const r = res();
  await contact(req({ name: 'Ann', email: 'Ann@Example.com', message: okMsg }), r);
  assert.equal(r.statusCode, 200);
  assert.equal(calls.length, 1);
  assert.deepEqual(calls[0].body.to, ['owner@example.com']);
  assert.equal(calls[0].body.reply_to, 'ann@example.com');
});

test('GET is 405, a foreign origin is 403, no Resend call', async () => {
  env();
  const a = res(); await contact(req({}, { method: 'GET' }), a);
  const b = res(); await contact(req({ email: 'x@example.com', message: okMsg }, { origin: 'https://evil.example' }), b);
  const c = res(); await subscribe(req({ email: 'x@example.com' }, { origin: 'https://someone.framer.website' }), c);
  assert.equal(a.statusCode, 405); assert.equal(b.statusCode, 403); assert.equal(c.statusCode, 403);
  assert.equal(calls.length, 0);
});

test('not configured is 503', async () => {
  env(); delete process.env.RESEND_API_KEY;
  const r = res(); await contact(req({ email: 'x@example.com', message: okMsg }), r);
  assert.equal(r.statusCode, 503);
  env(); delete process.env.RESEND_SEGMENT_ID;
  const s = res(); await subscribe(req({ email: 'x@example.com' }), s);
  assert.equal(s.statusCode, 503);
});

test('honeypot answers ok and sends nothing', async () => {
  env();
  const r = res(); await contact(req({ website: 'http://spam', email: 'x@example.com', message: okMsg }), r);
  assert.equal(r.statusCode, 200); assert.equal(calls.length, 0);
});

test('validation: bad email 400, short message 400', async () => {
  env();
  const a = res(); await contact(req({ email: 'not-an-email', message: okMsg }), a);
  const b = res(); await contact(req({ email: 'x@example.com', message: 'hi' }), b);
  const c = res(); await subscribe(req({ email: 'x@@example' }), c);
  assert.equal(a.statusCode, 400); assert.equal(b.statusCode, 400); assert.equal(c.statusCode, 400);
});

test('throttle: the 6th request from one IP in the window is 429', async () => {
  env();
  let last;
  for (let i = 0; i < 6; i++) { last = res(); await contact(req({ email: 'x@example.com', message: okMsg }, { ip: '203.0.113.9' }), last); }
  assert.equal(last.statusCode, 429);
});
