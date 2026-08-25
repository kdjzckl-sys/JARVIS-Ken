/**
 * The egress guard. Deterministic, fail-closed, no LLM.
 *
 * The Routing Council's own verdict on the open lane (routing/policy.json ->
 * open_lane_candidates) was: "Every one of these is conditional on the specific
 * prompt, not the agent. That makes an automated open lane hard to enforce and
 * easy to leak through."
 *
 * This file is the answer to that objection. Class is asserted per WORKLOAD;
 * this gate is asserted per PAYLOAD, mechanically, on the exact bytes about to
 * leave the box. A workload can be mislabelled Class B by a tired human at
 * 1am - the payload still has to get past a regex that does not care.
 *
 * Contract:
 *   - Runs BEFORE any socket is opened. A block means no request was made.
 *   - Fail-closed: an internal error is a block, never a pass.
 *   - No network, no filesystem writes, no model. Pure function of the input.
 *   - Every finding names the rule and shows a redacted excerpt, never the
 *     matched secret itself.
 *
 * Ultron 2026-08-17 (P1-2): every rule used to be defeated by ordinary
 * copy-paste. `A<zero-width>uctus`, a Cyrillic homoglyph, an en-dash phone
 * number and a URL-encoded email all walked straight through. The security
 * ledger records this exact class as already confirmed-and-fixed once in this
 * repo (network-parse.mjs, 2026-08-02) - the fix existed in-tree and was not
 * carried across. So: normalize first, then scan several DECODED VIEWS of the
 * same bytes, not just the literal string.
 */

const IDENTITY_TERMS_DEFAULT = [
  'kenneth', 'lionel', 'lionelke', 'astanwa',
  'auctus', 'alt. ego', 'alt ego', 'altego', 'propsignal', 'prop signal',
  'rev engine', 'revengine', 'leadsignal', 'wall street os', 'jarvis',
  'astra', 'brotherhood', 'higher-self', 'higher self',
  'hall street fund', 'hall street', 'stillman', 'seton hall',
  'acquisition network', 'sureflow', 'twenty',
];

/**
 * Rules are ordered by how badly a hit would hurt. `severity: 'block'` stops the
 * call; `severity: 'warn'` is recorded in the ledger and lets it through.
 */
const RULES = [
  // --- credentials: always fatal, no exceptions, no allowlist -------------
  { id: 'secret.anthropic',  severity: 'block', re: /\bsk-ant-[A-Za-z0-9_-]{10,}/g,               why: 'Anthropic API key' },
  { id: 'secret.openai',     severity: 'block', re: /\bsk-(?:proj-)?[A-Za-z0-9]{20,}/g,           why: 'OpenAI-style API key' },
  { id: 'secret.google',     severity: 'block', re: /\bAIza[A-Za-z0-9_-]{30,}/g,                  why: 'Google API key' },
  { id: 'secret.github',     severity: 'block', re: /\bgh[pousr]_[A-Za-z0-9]{30,}/g,              why: 'GitHub token' },
  { id: 'secret.slack',      severity: 'block', re: /\bxox[baprs]-[A-Za-z0-9-]{10,}/g,            why: 'Slack token' },
  { id: 'secret.aws',        severity: 'block', re: /\b(?:AKIA|ASIA)[A-Z0-9]{16}\b/g,             why: 'AWS access key id' },
  { id: 'secret.jwt',        severity: 'block', re: /\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}/g, why: 'JWT / bearer token' },
  { id: 'secret.pem',        severity: 'block', re: /-----BEGIN [A-Z ]*PRIVATE KEY-----/g,        why: 'private key block' },
  { id: 'secret.conn',       severity: 'block', re: /\b(?:postgres|postgresql|mysql|mongodb(?:\+srv)?|redis|amqp):\/\/[^\s:@/]+:[^\s@/]+@/gi, why: 'connection string with inline credentials' },
  { id: 'secret.envassign',  severity: 'block', re: /\b[A-Z0-9_]{3,}(?:_API_KEY|_TOKEN|_SECRET|_PASSWORD|SERVICE_ROLE[A-Z_]*)\s*=\s*\S{8,}/g, why: 'KEY=value assignment carrying a live secret' },
  // Ultron P1-1: an inline bearer and an unprefixed high-entropy token both
  // sailed through. Provider key formats change; entropy does not.
  { id: 'secret.bearer',     severity: 'block', re: /\bauthorization\s*:\s*bearer\s+\S{16,}/gi,   why: 'inline bearer token' },
  { id: 'secret.entropy',    severity: 'block', re: /\b[A-Za-z0-9_-]{32,}\b/g,                    why: 'high-entropy token-shaped string' },

  // --- PII: the Class A definition, mechanically -------------------------
  { id: 'pii.email',         severity: 'block', re: /\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b/g, why: 'email address' },
  { id: 'pii.phone.nanp',    severity: 'block', re: /(?:\+?1[\s.-]?)?\(?\b[2-9]\d{2}\)?[\s.-]?\d{3}[\s.-]?\d{4}\b/g, why: 'North American phone number' },
  { id: 'pii.phone.intl',    severity: 'block', re: /\+(?:[2-9]\d{0,2})[\s.-]?\d[\d\s.-]{7,14}\d/g, why: 'international phone number' },
  { id: 'pii.ssn',           severity: 'block', re: /\b\d{3}-\d{2}-\d{4}\b/g,                     why: 'SSN-shaped number' },
  { id: 'pii.address',       severity: 'block', re: /\b\d{1,6}\s+[A-Z][A-Za-z.'-]+(?:\s+[A-Z][A-Za-z.'-]+)*\s+(?:St|Street|Ave|Avenue|Rd|Road|Blvd|Dr|Drive|Ln|Lane|Way|Ct|Court|Pl|Place|Pkwy|Hwy)\b\.?/g, why: 'street address' },
  { id: 'pii.card',          severity: 'block', re: /\b(?:\d[ -]?){13,19}\b/g,                    why: 'payment-card-shaped number' },

  // --- identity by SHAPE, not by name (Ultron P1-1 residual) --------------
  // lib/denylist.mjs covers every entity already filed in areas/network/ and
  // the pipeline store. It cannot cover a prospect sourced ten minutes ago and
  // not yet written down -- which is exactly the payload a sourcing agent
  // handles. These two rules catch the CONSTRUCTION rather than the name.
  //
  // Both are 'warn', on purpose. Blocking every "<Title Case> Group" would
  // stop legitimate Class B market commentary, and a guard that blocks honest
  // work gets switched off. Warn puts them in the ledger where a human can see
  // the lane is carrying identity-shaped text, without breaking the lane.
  { id: 'identity.role',     severity: 'warn',  re: /\b(?:owner|founder|co-?founder|ceo|cfo|coo|president|principal|partner|director|manager|dr\.?|doctor)\s+[A-Z][a-z'-]{1,20}(?:\s+[A-Z][a-z'-]{1,20}){0,2}\b/g, why: 'names a specific person by role (identity-shaped)' },
  { id: 'identity.orgshape', severity: 'warn',  re: /\b(?:[A-Z][A-Za-z&.'-]{1,20}\s+){1,3}(?:Dental|Medical|Orthodontics?|Dermatology|Veterinary|Chiropractic|Optometry|Podiatry|Realty|Roofing|Plumbing|HVAC|Landscaping|Law|Legal|Accounting|Insurance|Group|Associates|Partners|Holdings|Practice|Clinic|Health|Wellness)\b(?:\s+(?:LLC|Inc\.?|PLLC|LLP|Ltd\.?))?/g, why: 'organization-shaped name (identity-shaped)' },

  // --- machine + repo identity -------------------------------------------
  { id: 'host.winpath',      severity: 'block', re: /[A-Za-z]:\\+Users\\+[A-Za-z0-9._-]+/g,       why: 'Windows user path (names the operator)' },
  { id: 'host.unixhome',     severity: 'block', re: /\/(?:home|Users)\/[A-Za-z0-9._-]+/g,          why: 'home directory path (names the operator)' },
  { id: 'host.localappdata', severity: 'block', re: /%LOCALAPPDATA%|%USERPROFILE%/gi,             why: 'local profile path' },
];

/**
 * Rules that can NEVER be downgraded by --allow.
 *
 * `secret.*` is obvious. `identity.term` is here because Ultron measured that on
 * real repo content it was the rule doing ALL the blocking - so allowing it was
 * a one-flag defeat of the guard's real-world catch rate.
 */
function isAllowlistable(ruleId) {
  return !ruleId.startsWith('secret.') && ruleId !== 'identity.term';
}

/** Build the identity rule from the configured term list. */
function identityRule(terms) {
  const escaped = terms
    .filter(Boolean)
    .map((t) => String(t).trim())
    .filter((t) => t.length >= 3)
    .map((t) => t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&').replace(/\s+/g, '\\s+'));
  if (!escaped.length) return null;
  return {
    id: 'identity.term',
    severity: 'block',
    re: new RegExp(`\\b(?:${escaped.join('|')})\\b`, 'gi'),
    why: 'names Kenneth, a business, or a proprietary product',
  };
}

// Zero-width, bidi-control and soft-hyphen characters: invisible, and enough to
// split a word in half so no rule matches it. Written as escapes on purpose -
// the literal characters are invisible in an editor and unreviewable in a diff.
const ZERO_WIDTH = /[\u200B-\u200F\u202A-\u202E\u2066-\u2069\uFEFF\u00AD]/g;
// Unicode dashes that read as '-' but are not '-'.
const DASHES = /[\u2010-\u2015\u2212]/g;

/**
 * Cyrillic and Greek characters that RENDER as Latin letters.
 *
 * NFKC does NOT fold these - they are distinct letters, not compatibility
 * variants - so one substituted character defeats every literal rule, and
 * `Аuctus` reads as "Auctus" to a human while matching nothing.
 * Applied as an extra VIEW rather than to the literal, so a finding still
 * reports which view it hit.
 */
const CONFUSABLES = new Map([
  ['\u0410', 'A'],
  ['\u0412', 'B'],
  ['\u0415', 'E'],
  ['\u041A', 'K'],
  ['\u041C', 'M'],
  ['\u041D', 'H'],
  ['\u041E', 'O'],
  ['\u0420', 'P'],
  ['\u0421', 'C'],
  ['\u0422', 'T'],
  ['\u0423', 'Y'],
  ['\u0425', 'X'],
  ['\u0430', 'a'],
  ['\u0435', 'e'],
  ['\u043E', 'o'],
  ['\u0440', 'p'],
  ['\u0441', 'c'],
  ['\u0443', 'y'],
  ['\u0445', 'x'],
  ['\u0456', 'i'],
  ['\u0458', 'j'],
  ['\u0455', 's'],
  ['\u04CF', 'l'],
  ['\u051B', 'q'],
  ['\u0391', 'A'],
  ['\u0392', 'B'],
  ['\u0395', 'E'],
  ['\u0396', 'Z'],
  ['\u0397', 'H'],
  ['\u0399', 'I'],
  ['\u039A', 'K'],
  ['\u039C', 'M'],
  ['\u039D', 'N'],
  ['\u039F', 'O'],
  ['\u03A1', 'P'],
  ['\u03A4', 'T'],
  ['\u03A5', 'Y'],
  ['\u03A7', 'X'],
  ['\u03BF', 'o'],
  ['\u03B1', 'a'],
]);

function deconfuse(text) {
  let out = '';
  for (const ch of text) out += CONFUSABLES.get(ch) ?? ch;
  return out;
}

/**
 * Fold a string to the form the rules are written against.
 * NFKC also collapses most homoglyph and full-width confusables.
 */
function normalize(text) {
  let s;
  try { s = text.normalize('NFKC'); } catch { s = text; }
  return s.replace(ZERO_WIDTH, '').replace(DASHES, '-');
}

/**
 * Views of the same bytes that an evader - or an ordinary paste out of a PDF -
 * could hide content behind. Every rule runs over every view.
 */
function views(text) {
  const out = [{ tag: 'literal', text: normalize(text) }];

  const dc = deconfuse(text);
  if (dc !== text) out.push({ tag: 'deconfused', text: normalize(dc) });

  try {
    const dec = decodeURIComponent(text.replace(/\+/g, ' '));
    if (dec !== text) out.push({ tag: 'urldecoded', text: normalize(dec) });
  } catch { /* malformed escapes are not a reason to stop scanning */ }

  for (const m of text.match(/\b[A-Za-z0-9+/]{24,}={0,2}\b/g) || []) {
    try {
      const d = Buffer.from(m, 'base64').toString('utf8');
      // Only keep a decode that produced plausible text; random bytes are noise.
      if (/^[\x09\x0A\x0D\x20-\x7E]{8,}$/.test(d)) out.push({ tag: 'base64', text: normalize(d) });
    } catch { /* not valid base64 - nothing to see */ }
  }

  return out;
}

/** Redact a match down to shape, so a finding never re-leaks the thing it found. */
function redact(match) {
  const s = String(match);
  if (s.length <= 6) return '*'.repeat(s.length);
  return `${s.slice(0, 3)}${'*'.repeat(Math.min(s.length - 6, 12))}${s.slice(-3)}`;
}

function lineOf(text, index) {
  let line = 1;
  for (let i = 0; i < index && i < text.length; i++) if (text[i] === '\n') line++;
  return line;
}

/**
 * Scan a payload.
 *
 * @param {string} text            the exact string about to be sent
 * @param {object} [opts]
 * @param {string[]} [opts.identityTerms]  override the identity denylist
 * @param {string[]} [opts.allow]          rule ids to downgrade to 'warn'. Every
 *                                         entry is echoed into the verdict and
 *                                         the ledger - an allowance is never silent.
 *                                         secret.* and identity.term are refused.
 * @param {number}   [opts.maxChars]
 * @returns {{ok: boolean, findings: Array, warnings: Array, chars: number, allowed: string[], refusedAllows: string[]}}
 */
export function scan(text, opts = {}) {
  const requested = opts.allow || [];
  const allow = new Set(requested.filter(isAllowlistable));
  const refusedAllows = requested.filter((r) => !isAllowlistable(r));
  const maxChars = opts.maxChars ?? 60000;
  const findings = [];
  const warnings = [];

  // Fail-closed on anything that is not a string we can actually inspect.
  if (typeof text !== 'string') {
    return { ok: false, findings: [{ rule: 'guard.input', why: 'payload is not a string - cannot be inspected', line: 0, view: 'literal', excerpt: '' }], warnings: [], chars: 0, allowed: [...allow], refusedAllows };
  }
  // The cap measures the LITERAL length - that is what actually goes on the wire.
  if (text.length > maxChars) {
    findings.push({ rule: 'guard.size', why: `payload is ${text.length} chars, cap is ${maxChars}`, line: 0, view: 'literal', excerpt: '' });
  }

  const rules = [...RULES];
  // Ultron P1-1: caller-supplied terms ADD to the static list, they do not
  // replace it. Replacing was a footgun -- a caller passing the dynamic
  // prospect denylist (lib/denylist.mjs) would silently drop every term naming
  // Kenneth and his businesses, trading one blind spot for another. Pass
  // opts.identityTermsOnly to deliberately override instead.
  const idRule = identityRule(
    opts.identityTermsOnly || [...IDENTITY_TERMS_DEFAULT, ...(opts.identityTerms || [])],
  );
  if (idRule) rules.push(idRule);

  let scanViews;
  try {
    scanViews = views(text);
  } catch (e) {
    // An internal failure is a BLOCK. A guard that errors open is not a guard.
    return { ok: false, findings: [{ rule: 'guard.internal', why: `view construction failed: ${e.message}`, line: 0, view: 'literal', excerpt: '' }], warnings: [], chars: text.length, allowed: [...allow], refusedAllows };
  }

  const seen = new Set();
  for (const view of scanViews) {
    for (const rule of rules) {
      let m;
      rule.re.lastIndex = 0;
      let hits = 0;
      while ((m = rule.re.exec(view.text)) !== null && hits < 25) {
        hits++;
        const excerpt = redact(m[0]);
        // The same secret found in two views is one finding, not two.
        const key = `${rule.id}|${excerpt}`;
        if (seen.has(key)) { if (m[0].length === 0) rule.re.lastIndex++; continue; }
        seen.add(key);

        const finding = { rule: rule.id, why: rule.why, line: lineOf(view.text, m.index), view: view.tag, excerpt };
        // severity is not decorative. The RULES header says "severity: 'warn'
        // is recorded in the ledger and lets it through" -- but until
        // 2026-08-23 only the --allow set could produce a warning, so every
        // 'warn' rule blocked instead. The header documented behaviour this
        // loop never implemented. An explicit --allow still downgrades a
        // block-severity rule, subject to isAllowlistable().
        if (allow.has(rule.id) || rule.severity === 'warn') warnings.push(finding);
        else findings.push(finding);
        if (m[0].length === 0) rule.re.lastIndex++;
      }
    }
  }

  return { ok: findings.length === 0, findings, warnings, chars: text.length, allowed: [...allow], refusedAllows };
}

/** Human-readable one-liner per finding, for CLI output and the ledger. */
export function formatVerdict(v) {
  const lines = [];
  for (const f of v.findings) lines.push(`  BLOCK ${f.rule.padEnd(18)} line ${String(f.line).padStart(4)} [${(f.view || 'literal').padEnd(10)}] ${f.why}  [${f.excerpt}]`);
  for (const w of v.warnings) lines.push(`  warn  ${w.rule.padEnd(18)} line ${String(w.line).padStart(4)} [${(w.view || 'literal').padEnd(10)}] ${w.why}  [${w.excerpt}]  (allowed)`);
  for (const r of v.refusedAllows || []) lines.push(`  note  --allow ${r} REFUSED - this rule can never be downgraded`);
  return lines.join('\n');
}

export const _internals = { RULES, IDENTITY_TERMS_DEFAULT, redact, normalize, views, isAllowlistable, deconfuse, CONFUSABLES };
