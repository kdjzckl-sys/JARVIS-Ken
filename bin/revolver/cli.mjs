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
 *   node bin/revolver/cli.mjs selftest
 *
 * Exit codes: 0 ok | 1 bad input | 2 gate blocked | 3 no chamber | 4 all failed
 */

import fs from 'node:fs';
import * as rv from './lib/revolver.mjs';
import * as guard from './lib/guard.mjs';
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
  const cls = String(args.class || 'B').toUpperCase();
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
    cls: String(args.class || 'B').toUpperCase(),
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
  // A credential can never be allowlisted away.
  const forced = guard.scan('sk-ant-api03-AAAAAAAAAAAAAAAAAAAAAA', { allow: ['secret.anthropic'] });
  const forcedOk = forced.ok === false;
  if (forcedOk) pass++;
  results.push({ name: 'credential rule is not allowlistable', expected: 'block', got: forced.ok ? 'pass' : 'block', ok: forcedOk, rules: forced.findings.map((f) => f.rule) });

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
  doctor: cmdDoctor, ledger: cmdLedger, selftest: cmdSelftest,
};

if (!table[cmd]) {
  console.error(`unknown command '${cmd}'. one of: ${Object.keys(table).join(', ')}`);
  process.exit(1);
}
process.exit(await table[cmd]() ?? 0);
