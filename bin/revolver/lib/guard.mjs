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
 */

const IDENTITY_TERMS_DEFAULT = [
  'kenneth', 'lionel', 'lionelke', 'astanwa',
  'auctus', 'alt. ego', 'alt ego', 'altego', 'propsignal', 'prop signal',
  'rev engine', 'wall street os', 'hall street fund', 'seton hall',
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

  // --- PII: the Class A definition, mechanically ---------------------------
  { id: 'pii.email',         severity: 'block', re: /\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b/g, why: 'email address' },
  { id: 'pii.phone.nanp',    severity: 'block', re: /(?:\+?1[\s.-]?)?\(?\b[2-9]\d{2}\)?[\s.-]?\d{3}[\s.-]?\d{4}\b/g, why: 'North American phone number' },
  { id: 'pii.phone.intl',    severity: 'block', re: /\+(?:[2-9]\d{0,2})[\s.-]?\d[\d\s.-]{7,14}\d/g, why: 'international phone number' },
  { id: 'pii.ssn',           severity: 'block', re: /\b\d{3}-\d{2}-\d{4}\b/g,                     why: 'SSN-shaped number' },

  // --- machine + repo identity -------------------------------------------
  { id: 'host.winpath',      severity: 'block', re: /[A-Za-z]:\\+Users\\+[A-Za-z0-9._-]+/g,       why: 'Windows user path (names the operator)' },
  { id: 'host.unixhome',     severity: 'block', re: /\/(?:home|Users)\/[A-Za-z0-9._-]+/g,          why: 'home directory path (names the operator)' },
  { id: 'host.localappdata', severity: 'block', re: /%LOCALAPPDATA%|%USERPROFILE%/gi,             why: 'local profile path' },
];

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
 * @param {number}   [opts.maxChars]
 * @returns {{ok: boolean, findings: Array, warnings: Array, chars: number, allowed: string[]}}
 */
export function scan(text, opts = {}) {
  const allow = new Set(opts.allow || []);
  const maxChars = opts.maxChars ?? 60000;
  const findings = [];
  const warnings = [];

  // Fail-closed on anything that is not a string we can actually inspect.
  if (typeof text !== 'string') {
    return { ok: false, findings: [{ rule: 'guard.input', why: 'payload is not a string - cannot be inspected', line: 0, excerpt: '' }], warnings: [], chars: 0, allowed: [...allow] };
  }
  if (text.length > maxChars) {
    findings.push({ rule: 'guard.size', why: `payload is ${text.length} chars, cap is ${maxChars}`, line: 0, excerpt: '' });
  }

  const rules = [...RULES];
  const idRule = identityRule(opts.identityTerms || IDENTITY_TERMS_DEFAULT);
  if (idRule) rules.push(idRule);

  for (const rule of rules) {
    let m;
    rule.re.lastIndex = 0;
    let hits = 0;
    while ((m = rule.re.exec(text)) !== null && hits < 25) {
      hits++;
      const finding = {
        rule: rule.id,
        why: rule.why,
        line: lineOf(text, m.index),
        excerpt: redact(m[0]),
      };
      // Credentials are never allowlistable. Everything else can be downgraded
      // by an explicit, recorded decision.
      if (allow.has(rule.id) && !rule.id.startsWith('secret.')) warnings.push(finding);
      else findings.push(finding);
      if (m[0].length === 0) rule.re.lastIndex++;
    }
  }

  return { ok: findings.length === 0, findings, warnings, chars: text.length, allowed: [...allow] };
}

/** Human-readable one-liner per finding, for CLI output and the ledger. */
export function formatVerdict(v) {
  const lines = [];
  for (const f of v.findings) lines.push(`  BLOCK ${f.rule.padEnd(18)} line ${String(f.line).padStart(4)}  ${f.why}  [${f.excerpt}]`);
  for (const w of v.warnings) lines.push(`  warn  ${w.rule.padEnd(18)} line ${String(w.line).padStart(4)}  ${w.why}  [${w.excerpt}]  (allowed)`);
  return lines.join('\n');
}

export const _internals = { RULES, IDENTITY_TERMS_DEFAULT, redact };
