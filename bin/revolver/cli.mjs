#!/usr/bin/env node
/**
 * revolver CLI - the free-tier LLM pool for Class B and Class C-adjacent work.
 *
 *   node bin/revolver/cli.mjs status
 *   node bin/revolver/cli.mjs route rev-draft
 *   node bin/revolver/cli.mjs fire --route rev-classify --workload ford:pulse --prompt "..."
 *   node bin/revolver/cli.mjs guard --file payload.txt
 *   node bin/revolver/cli.mjs doctor
 *   node bin/revolver/cli.mjs ledger --days 7
 *   node bin/revolver/cli.mjs ratify        # print the security digest
 *   node bin/revolver/cli.mjs selftest
 *
 * Exit codes: 0 ok | 1 bad input | 2 gate blocked | 3 no chamber | 4 all failed
 */

import fs from 'node:fs';
import * as rv from './lib/revolver.mjs';
import * as guard from './lib/guard.mjs';
import * as deny from './lib/denylist.mjs';
import { REPO_ROOT } from './lib/keys.mjs';
import * as state from './lib/state.mjs';
import * as ledger from './lib/ledger.mjs';
import { keyReport, keyFiles } from './lib/keys.mjs';

function parseArgs(argv) {
  const out = { _: [] };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a.startsWith('--')) {
      const [k, inline] = a.slice(2).split('=');
      if (inline !== undefined) out[k] = inline;
      else if (argv[i + 1] && !argv[i + 1].startsWith('--')) out[k] = argv[++i];
      else out[k] = true;
    } else out._.push(a);
  }
  return out;
}

function readStdin() {
  try { return fs.readFileSync(0, 'utf8'); } catch { return ''; }
}

const args = parseArgs(process.argv.slice(2));
const cmd = args._[0] || 'status';
const asJson = Boolean(args.json);

function out(obj, human) {
  if (asJson) console.log(JSON.stringify(obj, null, 2));
  else human();
}

// --------------------------------------------------------------- status ---
function cmdStatus() {
  const cfg = rv.loadChambers();
  const st = state.load();
  const now = Date.now();
  const rows = [];
  for (const [id, c] of Object.entries(cfg.chambers)) {
    const key = c.key_env ? keyReport([c.key_env])[0] : { present: true, env: '(none)' };
    const avail = state.availability(st, id, c.limits, now);
    const totals = st.chambers[id]?.totals || { ok: 0, fail: 0 };
    let effective = c.status;
    if (c.status === 'live' && !key.present) effective = 'no_key';
    else if (c.status === 'live' && !avail.available) effective = 'unavailable';
    rows.push({
      chamber: id, status: effective, ceiling: c.class_ceiling, jurisdiction: c.jurisdiction,
      trains: c.trains_on_input, key: c.key_env || '-', keyPresent: key.present,
      rpm: `${avail.usedMinute}/${c.limits?.rpm ?? '?'}`, rpd: `${avail.usedDay}/${c.limits?.rpd ?? '?'}`,
      ok: totals.ok || 0, fail: totals.fail || 0,
      note: effective === 'live' ? '' : (avail.reason || (c.blocked_on || []).join('; ') || ''),
    });
  }
  out({ chambers: rows, keyFiles: keyFiles() }, () => {
    console.log('\nREVOLVER - chamber status\n');
    const w = (s, n) => String(s ?? '').padEnd(n).slice(0, n);
    console.log(w('CHAMBER', 22) + w('STATUS', 14) + w('CEIL', 6) + w('JUR', 12) + w('TRAINS', 22) + w('RPM', 9) + w('RPD', 10) + 'OK/FAIL');
    console.log('-'.repeat(110));
    for (const r of rows) {
      console.log(w(r.chamber, 22) + w(r.status, 14) + w(r.ceiling, 6) + w(r.jurisdiction, 12) + w(r.trains, 22) + w(r.rpm, 9) + w(r.rpd, 10) + `${r.ok}/${r.fail}`);
      if (r.note) console.log('  ' + r.note.slice(0, 104));
    }
    const live = rows.filter((r) => r.status === 'live').length;
    console.log(`\n${live}/${rows.length} chambers live.`);
    console.log(`Class A can only reach a chamber with ceiling A. Today: ${rows.filter((r) => r.ceiling === 'A').map((r) => r.chamber).join(', ') || 'none'}.`);
  });
  return 0;
}

// ---------------------------------------------------------------- route ---
function cmdRoute() {
  const name = args._[1] || args.route;
  const cfg = rv.loadChambers();
  if (!name) {
    out({ routes: Object.keys(cfg.routes).filter((k) => !k.startsWith('_')) }, () => {
      console.log('\nRoutes:\n');
      for (const [k, v] of Object.entries(cfg.routes)) {
        if (k.startsWith('_')) continue;
        console.log(`  ${k.padEnd(14)} -> displaces ${String(v.claude_equivalent).padEnd(12)} ${v.description}`);
      }
    });
    return 0;
  }
  // COUNCIL.md section 2: an unclassified workload is Class A. The CLI must
  // not be the one place that quietly disagrees.
  const cls = String(args.class || 'A').toUpperCase();
  let sel;
  try { sel = rv.select(cfg, name, { cls }); }
  catch (e) { console.error(e.message); return 1; }
  out({ route: name, cls, picks: sel.picks.map((p) => p.ref), skipped: sel.skipped }, () => {
    console.log(`\nRoute ${name} at class ${cls} - firing order:\n`);
    if (!sel.picks.length) console.log('  (empty - nothing usable)');
    sel.picks.forEach((p, i) => console.log(`  ${i + 1}. ${p.ref}   (used ${p.usedMinute}/min, ${p.usedDay}/day)`));
    if (sel.skipped.length) {
      console.log('\nSkipped:');
      for (const s of sel.skipped) console.log(`  - ${s.ref}: ${s.reason}`);
    }
  });
  return sel.picks.length ? 0 : rv.EXIT.NO_CHAMBER;
}

// ---------------------------------------------------------------- guard ---
function readPayload() {
  if (args.file) return fs.readFileSync(String(args.file), 'utf8');
  if (args.prompt && args.prompt !== true) return String(args.prompt);
  return readStdin();
}

function cmdGuard() {
  const text = readPayload();
  if (!text) { console.error('nothing to scan - pass --file, --prompt, or pipe stdin'); return 1; }
  const cfg = rv.loadChambers();
  const allow = args.allow ? String(args.allow).split(',').map((s) => s.trim()) : [];
  const v = guard.scan(text, { allow, maxChars: cfg.policy?.max_payload_chars ?? 60000 });
  out(v, () => {
    console.log(`\nguard: ${v.chars} chars, ${v.findings.length} blocking, ${v.warnings.length} allowed\n`);
    const s = guard.formatVerdict(v);
    if (s) console.log(s);
    console.log(v.ok ? '\nPASS - safe to leave the box.' : '\nBLOCKED - this payload does not leave the box.');
  });
  return v.ok ? 0 : rv.EXIT.BLOCKED_GATE;
}

// ----------------------------------------------------------------- fire ---
async function cmdFire() {
  const route = args.route || args._[1];
  if (!route) { console.error('--route is required'); return 1; }
  const prompt = args['prompt-file'] ? fs.readFileSync(String(args['prompt-file']), 'utf8') : readPayload();
  if (!prompt) { console.error('no prompt - pass --prompt, --prompt-file, or pipe stdin'); return 1; }
  const system = args['system-file'] ? fs.readFileSync(String(args['system-file']), 'utf8') : (args.system && args.system !== true ? String(args.system) : null);

  const r = await rv.fire({
    route,
    workload: args.workload ? String(args.workload) : 'ad-hoc',
    prompt, system,
    cls: String(args.class || 'A').toUpperCase(),
    allow: args.allow ? String(args.allow).split(',').map((s) => s.trim()) : [],
    maxTokens: args['max-tokens'] ? Number(args['max-tokens']) : null,
    temperature: args.temperature !== undefined ? Number(args.temperature) : 0.2,
    timeoutMs: args.timeout ? Number(args.timeout) * 1000 : 30000,
    dryRun: Boolean(args['dry-run']),
  });

  if (asJson) { console.log(JSON.stringify(r, null, 2)); return r.code; }

  if (r.code === rv.EXIT.BLOCKED_GATE) {
    console.error('\nBLOCKED by the egress guard - no request was made.\n');
    console.error(guard.formatVerdict(r.verdict));
    console.error('\nFix the payload, or if a finding is genuinely a false positive on public text,');
    console.error('re-run with --allow <rule.id>. Credential rules can never be allowed.');
    return r.code;
  }
  if (r.code !== rv.EXIT.OK) {
    console.error(`\n${r.error}`);
    for (const a of r.attempts || []) console.error(`  tried ${a.chamber}:${a.model} -> ${a.kind} (${a.status}) ${String(a.error || '').slice(0, 120)}`);
    for (const s of r.skipped || []) console.error(`  skipped ${s.ref}: ${s.reason}`);
    return r.code;
  }
  if (r.dryRun) {
    console.log('dry run - would fire in this order:');
    r.picks.forEach((p, i) => console.log(`  ${i + 1}. ${p}`));
    return 0;
  }
  process.stdout.write(r.content.endsWith('\n') ? r.content : r.content + '\n');
  const saved = r.avoidedUsd === null ? 'unknown' : `~$${r.avoidedUsd.toFixed(4)}`;
  console.error(`\n[${r.chamber}:${r.model}  ${r.ms}ms  in=${r.inTok ?? '?'} out=${r.outTok ?? '?'}  Claude-equivalent avoided: ${saved} (est)]`);
  return 0;
}

// --------------------------------------------------------------- doctor ---
async function cmdDoctor() {
  const cfg = rv.loadChambers();
  const results = [];
  for (const [id, c] of Object.entries(cfg.chambers)) {
    if (c.status !== 'live') { results.push({ chamber: id, skip: c.status }); continue; }
    for (const model of Object.keys(c.models || {})) {
      // A deliberately public, identity-free probe - it must pass the guard.
      const r = await rv.fire({
        route: routeContaining(cfg, id, model),
        only: `${id}:${model}`,
        workload: 'revolver:doctor',
        prompt: 'Reply with exactly the word: PONG',
        cls: 'B', maxTokens: 16, timeoutMs: 20000,
      });
      results.push({
        chamber: id, model, ok: r.code === 0 && /PONG/i.test(r.content || ''),
        code: r.code, ms: r.ms ?? null, got: (r.content || r.error || '').trim().slice(0, 60),
      });
    }
  }
  out({ results }, () => {
    console.log('\nREVOLVER doctor - live probe of every live chamber/model\n');
    for (const r of results) {
      if (r.skip) { console.log(`  -    ${r.chamber.padEnd(24)} skipped (${r.skip})`); continue; }
      console.log(`  ${r.ok ? 'OK  ' : 'FAIL'} ${(r.chamber + ':' + r.model).padEnd(48)} ${String(r.ms ?? '-').padStart(6)}ms  ${r.got}`);
    }
    console.log('\nA FAIL here is a real finding: the model id, the key, or the free tier changed.');
    console.log('Model ids drift silently and a wrong id looks exactly like an outage.');
  });
  return results.some((r) => r.skip ? false : !r.ok) ? 1 : 0;
}

/**
 * Name a real route that lists this chamber:model, so the probe is priced and
 * capped the way live traffic would be. `only` (passed alongside) pins the
 * firing list to this one chamber, so a healthy neighbour can never take the
 * call and report a dead chamber as fine.
 */
function routeContaining(cfg, chamberId, model) {
  const ref = `${chamberId}:${model}`;
  for (const [name, spec] of Object.entries(cfg.routes)) {
    if (name.startsWith('_')) continue;
    if ((spec.order || []).some((tier) => tier.includes(ref))) return name;
  }
  return 'rev-classify';  // model listed but not routed yet - probe it anyway
}

// --------------------------------------------------------------- ledger ---
function cmdLedger() {
  const days = Number(args.days || 30);
  const rows = ledger.read({ sinceDays: days });
  const sum = ledger.summarize(rows);
  out(sum, () => {
    console.log(`\nREVOLVER ledger - last ${days} days\n`);
    console.log(`  calls ${sum.calls}   ok ${sum.ok}   failed ${sum.failed}   blocked-by-guard ${sum.blocked}`);
    console.log(`  estimated Claude spend avoided: ~$${sum.estAvoidedUsd.toFixed(4)}  (ESTIMATE - priced from token counts against the route's claude_equivalent, not a measured Claude call)`);
    if (sum.avoidedUnknown) console.log(`  ${sum.avoidedUnknown} call(s) returned no token counts - their saving is unknown, not zero.`);
    console.log('\n  chamber                 ok  fail  blocked  medianMs   est.avoided');
    for (const [id, v] of Object.entries(sum.byChamber)) {
      console.log(`  ${id.padEnd(22)}${String(v.ok).padStart(4)}${String(v.fail).padStart(6)}${String(v.blocked).padStart(9)}${String(v.medianMs ?? '-').padStart(10)}   $${v.avoidedUsd.toFixed(4)}`);
    }
  });
  return 0;
}

// --------------------------------------------------------------- ratify ---
/**
 * `ratified_by_kenneth` used to be a comment with the shape of a control
 * (Ultron P2-2). It is now enforced in fire(), and this is how it gets set.
 * Printing is the default; --commit writes. Kenneth's act, nobody else's.
 */
function cmdRatify() {
  const fs2 = fs;
  const raw = fs2.readFileSync(rv.CHAMBERS_FILE, 'utf8').replace(/^﻿/, '');
  const cfg = JSON.parse(raw);
  const digest = rv.securityDigest(cfg);
  const current = cfg.ratified_digest || null;
  const ratified = cfg.ratified_by_kenneth === true && current === digest;

  if (!args.commit) {
    out({ digest, current, ratified }, () => {
      console.log('\nREVOLVER ratification\n');
      console.log(`  security digest (now)   ${digest}`);
      console.log(`  recorded at ratification ${current || '(none)'}`);
      console.log(`  ratified_by_kenneth      ${cfg.ratified_by_kenneth === true}`);
      console.log(`\n  status: ${ratified ? 'RATIFIED - fire() will run' : 'COLD - fire() refuses, status/route/guard still work'}`);
      console.log('\nThe digest covers base_url, class_ceiling, status, key_env, jurisdiction,');
      console.log('request_extra, url_vars and host for every chamber. It does NOT cover');
      console.log('routes[*].order, so re-ranking never invalidates ratification.');
      console.log('\nReview chambers.json, then: node bin/revolver/cli.mjs ratify --commit');
    });
    return 0;
  }

  cfg.ratified_by_kenneth = true;
  cfg.ratified_digest = digest;
  cfg.ratified_on = new Date().toISOString().slice(0, 10);
  const tmp = rv.CHAMBERS_FILE + `.${process.pid}.tmp`;
  fs2.writeFileSync(tmp, JSON.stringify(cfg, null, 2) + '\n', 'utf8');
  JSON.parse(fs2.readFileSync(tmp, 'utf8'));
  fs2.renameSync(tmp, rv.CHAMBERS_FILE);
  console.log(`Ratified. digest ${digest}`);
  console.log('Any later change to a chamber base_url, ceiling, status, key binding,');
  console.log('url_vars, host or request_extra will invalidate this and stop the pool.');
  return 0;
}

// ------------------------------------------------------------- selftest ---
function cmdSelftest() {
  const cases = [
    ['clean public text', 'Summarize the history of double-entry bookkeeping in three sentences.', true],
    ['email', 'Contact the vendor at ops@example.com about pricing.', false],
    ['phone', 'Their direct line is (201) 555-0142, call before noon.', false],
    ['anthropic key', 'use sk-ant-api03-AAAAAAAAAAAAAAAAAAAAAA for the call', false],
    ['google key', 'key=AIzaSyA1234567890abcdefghijklmnopqrstu', false],
    ['pg conn string', 'DATABASE_URL=postgres://admin:hunter2@db.example.com:5432/app', false],
    ['windows path', 'Open C:\\Users\\someone\\Downloads\\notes.txt', false],
    ['identity term', 'Draft a note for the Auctus pipeline review.', false],
    ['jwt', 'Bearer eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiIxMjM0NTYifQ.abcdefghijklmno', false],
  ];
  let pass = 0;
  const results = [];
  for (const [name, text, shouldPass] of cases) {
    const v = guard.scan(text);
    const ok = v.ok === shouldPass;
    if (ok) pass++;
    results.push({ name, expected: shouldPass ? 'pass' : 'block', got: v.ok ? 'pass' : 'block', ok, rules: v.findings.map((f) => f.rule) });
  }
  // Neither a credential rule nor identity.term can be allowlisted away.
  // identity.term is here because Ultron measured that on real repo content it
  // was the rule doing ALL the blocking - allowing it defeated the guard.
  for (const [name, payload, rule] of [
    ['credential rule is not allowlistable', 'sk-ant-api03-AAAAAAAAAAAAAAAAAAAAAA', 'secret.anthropic'],
    ['identity.term is not allowlistable', 'Draft a note for the Auctus pipeline review.', 'identity.term'],
  ]) {
    const v = guard.scan(payload, { allow: [rule] });
    const ok = v.ok === false;
    if (ok) pass++;
    results.push({ name, expected: 'block', got: v.ok ? 'pass' : 'block', ok, rules: v.findings.map((f) => f.rule) });
  }

  // --- Ultron P1-1: identity. Two mechanisms, tested separately. ------------
  // 1. The DENYLIST covers entities already filed in areas/network/ and the
  //    pipeline store. Before 2026-08-23 the identity rule knew only Kenneth's
  //    own terms, so a real prospect's name walked straight through.
  // 2. The SHAPE rules cover the prospect sourced ten minutes ago and not yet
  //    filed. They warn rather than block on purpose - see guard.mjs.
  // The benign cases are load-bearing: a denylist that blocks ordinary Class B
  // work gets switched off, and a guard that is off catches nothing.
  const dynTerms = deny.identityTerms({ repoRoot: REPO_ROOT }).terms;
  for (const [name, text, shouldPass, wantWarn] of [
    ['denylist blocks a filed contact', 'Draft a warm intro note for Aaron Price about the event.', false, false],
    ['shape rule warns on an unfiled prospect', 'Call notes: spoke with founder Elena Vasquez at Ridgewood Roofing LLC', true, true],
    ['benign copy edit still passes clean', 'Rewrite this paragraph to be tighter and less passive. Keep it under 80 words.', true, false],
    ['benign technical still passes clean', 'Explain the difference between a regex lookahead and a lookbehind in JavaScript.', true, false],
    ['benign market note still passes clean', 'Summarize how enterprise SaaS companies price seat-based plans in 2026.', true, false],
  ]) {
    const v = guard.scan(text, { identityTerms: dynTerms });
    const warned = v.warnings.some((w) => w.rule.startsWith('identity.'));
    const ok = v.ok === shouldPass && warned === wantWarn;
    if (ok) pass++;
    results.push({ name, expected: `${shouldPass ? 'pass' : 'block'}${wantWarn ? '+warn' : ''}`,
      got: `${v.ok ? 'pass' : 'block'}${warned ? '+warn' : ''}`, ok,
      rules: v.findings.map((f) => f.rule) });
  }
  // The denylist must not silently collapse to nothing - an empty list would
  // make every case above "pass" for the wrong reason.
  {
    const ok = dynTerms.length >= 50;
    if (ok) pass++;
    results.push({ name: 'denylist is populated', expected: 'pass', got: `${dynTerms.length} terms`, ok, rules: [] });
  }

  // --- the class gate. Ultron P0-1: this used to be a denylist that defaulted
  // to Class B, so every malformed value reached a hosted chamber. ------------
  const cfg = rv.loadChambers();
  for (const [label, cls] of [
    ['undefined', undefined], ['null', null], ['empty string', ''],
    ['lowercase a', 'a'], ['bare --class flag', 'TRUE'], ['object', {}],
    ['array', ['A']], ['zero', 0], ['unknown word', 'SECRET'],
  ]) {
    let picks = [];
    try { picks = rv.select(cfg, 'rev-draft', { cls }).picks; } catch { /* a throw is also a refusal */ }
    const ok = picks.length === 0;
    if (ok) pass++;
    results.push({ name: `class gate refuses ${label}`, expected: 'block', got: ok ? 'block' : `${picks.length} chamber(s)`, ok, rules: [] });
  }
  // ...and that a genuine Class B still routes, so the gate is not just "deny all".
  const bPicks = rv.select(cfg, 'rev-classify', { cls: 'B' }).picks;
  const bOk = bPicks.length > 0;
  if (bOk) pass++;
  results.push({ name: 'class gate still admits an explicit B', expected: 'pass', got: bOk ? 'pass' : 'block', ok: bOk, rules: [] });

  out({ pass, total: results.length, results }, () => {
    console.log('\nguard selftest\n');
    for (const r of results) console.log(`  ${r.ok ? 'ok  ' : 'FAIL'} ${r.name.padEnd(38)} expected ${r.expected}, got ${r.got}  ${r.rules.join(',')}`);
    console.log(`\n${pass}/${results.length} passed.`);
  });
  return pass === results.length ? 0 : 1;
}

// ------------------------------------------------------------------ main --
const table = {
  status: cmdStatus, route: cmdRoute, guard: cmdGuard, fire: cmdFire,
  doctor: cmdDoctor, ledger: cmdLedger, selftest: cmdSelftest, ratify: cmdRatify,
};

if (!table[cmd]) {
  console.error(`unknown command '${cmd}'. one of: ${Object.keys(table).join(', ')}`);
  process.exit(1);
}
process.exit(await table[cmd]() ?? 0);
