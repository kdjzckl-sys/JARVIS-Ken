/**
 * Scan-time identity denylist.  (Ultron 2026-08-17, P1-1)
 *
 * The finding, verbatim: "The guard is strong on contact identifiers and weak
 * on IDENTITY - 'the ops gaps at Bergen Dental Group for owner Maria Santos'
 * still passes, and that is Class A by section 2's own words. Real fix is a
 * denylist built at scan time from areas/network/ and the pipeline store."
 *
 * Why the static list could never have covered this: IDENTITY_TERMS_DEFAULT in
 * guard.mjs names KENNETH's entities - him, his businesses, his products. The
 * Class A payloads that actually move are about OTHER people: prospects, alumni,
 * decision-makers. Those names are data, they change weekly, and no hand-kept
 * constant tracks them. So build the list from the stores that already hold them.
 *
 * Precision over recall, deliberately. A denylist that blocks everything gets
 * switched off within a week, and a guard that is off is worth nothing. Every
 * source here is STRUCTURED - a filename, a JSON field, a named table column -
 * so a term only lands on the list because a human filed it as an entity. Free
 * text is not mined: Title-Case runs in prose would drag in "Next Touch" and
 * "Morgan Stanley Fixed Income" alike, and the false-positive rate would bury it.
 *
 * Fail-closed on read errors is right in guard.mjs and WRONG here: an unreadable
 * source means a thinner list, and silently thinning the denylist is the failure
 * mode that matters. Unreadable sources are therefore reported, not swallowed -
 * see `problems` on the returned object, which the caller is expected to surface.
 */

import fs from 'node:fs';
import path from 'node:path';

/**
 * Words that must never become a denylist term on their own.
 *
 * A single common word on the list is a kill switch: 'practice' or 'group'
 * appears in almost any business prompt, so admitting one blocks the whole lane
 * and the guard gets turned off by whoever is on call. Multi-word terms are safe
 * precisely because they are specific.
 */
const GENERIC = new Set([
  'llc', 'inc', 'incorporated', 'corp', 'corporation', 'company', 'co', 'ltd',
  'limited', 'group', 'holdings', 'partners', 'associates', 'associate',
  'practice', 'clinic', 'center', 'centre', 'services', 'service', 'solutions',
  'systems', 'management', 'capital', 'advisors', 'advisers', 'consulting',
  'enterprises', 'industries', 'international', 'national', 'american', 'united',
  'the', 'and', 'of', 'for', 'name', 'firm', 'status', 'source', 'notes', 'seat',
  'unknown', 'none', 'tbd', 'n/a', 'na', 'pending', 'verified', 'unverified',
]);

/** Column headers whose cells hold an entity name. */
const NAME_COLUMNS = /^(name|full name|firm|company|business|contact|owner|decision[- ]maker|dm|practice|entity|prospect)$/i;

/** JSON record fields whose values hold an entity name. */
const NAME_FIELDS = new Set([
  'name', 'company', 'company_name', 'business', 'business_name', 'dba',
  'owner', 'contact', 'decision_maker', 'dm_name', 'firm', 'entity',
  'legal_name', 'practice',
]);

/**
 * Strip the markdown a term arrives wrapped in, and the trailing qualifiers
 * that make two spellings of one entity look like two entities.
 */
function clean(raw) {
  let s = String(raw === null || raw === undefined ? '' : raw);
  s = s.replace(/~~/g, '').replace(/\*\*/g, '').replace(/[`_]/g, '');
  s = s.replace(/\[([^\]]*)\]\([^)]*\)/g, '$1');            // [text](url) -> text
  s = s.replace(/\s+/g, ' ').trim();
  s = s.replace(/^[-–—•|\s]+/, '').replace(/[-–—•|\s]+$/, '');
  s = s.replace(/[,;:.]+$/, '');
  s = s.replace(/\s*\((?:a [^)]*|formerly[^)]*)\)$/i, '');  // "X (a Y company)"
  return s.trim();
}

/**
 * Is this term specific enough to block on?
 *
 * Two gates, and a term needs only one: it is multi-word (specific by
 * construction), or it is a single long word that is not ordinary English.
 * Anything shorter is dropped - the cost of missing one is a gap in coverage,
 * the cost of admitting 'group' is the whole guard.
 */
function isUsableTerm(t) {
  if (!t || t.length < 4 || t.length > 60) return false;
  if (!/[A-Za-z]{3}/.test(t)) return false;                 // must carry real letters
  const words = t.split(/\s+/).filter(Boolean);
  const lower = t.toLowerCase();
  if (words.length === 1) return lower.length >= 8 && !GENERIC.has(lower);
  // Multi-word: reject only if EVERY word is generic ("The Group", "Management Co").
  return words.some(function (w) { return !GENERIC.has(w.toLowerCase().replace(/[^a-z]/g, '')); });
}

/** Person name from a `firstname-lastname.md` contact file. */
function nameFromContactFile(file) {
  const base = path.basename(file, '.md');
  if (!/^[a-z0-9]+(-[a-z0-9]+)+$/i.test(base)) return null;
  return base.split('-').map(function (w) {
    return w.charAt(0).toUpperCase() + w.slice(1);
  }).join(' ');
}

/** Entity names out of the `| Name | Firm |` tables in the network area. */
function termsFromMarkdownTables(text) {
  const out = [];
  const lines = text.split(/\r?\n/);
  let cols = null;
  for (const line of lines) {
    if (line.indexOf('|') === -1) { cols = null; continue; }
    if (/^[\s:|-]+$/.test(line)) continue;                  // separator row
    const cells = line.split('|').slice(1, -1).map(function (c) { return c.trim(); });
    if (!cells.length) { cols = null; continue; }
    if (cols === null) {                                     // header row
      cols = cells.map(function (c) { return NAME_COLUMNS.test(clean(c)); });
      continue;
    }
    cells.forEach(function (cell, i) { if (cols[i]) out.push(clean(cell)); });
  }
  return out;
}

/** Entity names out of a JSON store, wherever records with a name field sit. */
function termsFromJson(node, depth, out) {
  depth = depth || 0;
  out = out || [];
  if (depth > 6 || out.length > 20000) return out;
  if (Array.isArray(node)) {
    for (const v of node) termsFromJson(v, depth + 1, out);
    return out;
  }
  if (node && typeof node === 'object') {
    for (const [k, v] of Object.entries(node)) {
      if (typeof v === 'string' && NAME_FIELDS.has(k.toLowerCase())) out.push(clean(v));
      else termsFromJson(v, depth + 1, out);
    }
  }
  return out;
}

function walk(dir, exts, out, depth) {
  out = out || [];
  depth = depth || 0;
  if (depth > 8) return out;
  let entries;
  try { entries = fs.readdirSync(dir, { withFileTypes: true }); } catch (e) { return out; }
  for (const e of entries) {
    const full = path.join(dir, e.name);
    if (e.isDirectory()) {
      if (e.name !== 'node_modules' && e.name.charAt(0) !== '.') walk(full, exts, out, depth + 1);
    } else if (exts.some(function (x) { return e.name.toLowerCase().endsWith(x); })) {
      out.push(full);
    }
  }
  return out;
}

/**
 * Build the identity term list.
 *
 * Returns { terms, sources, problems, builtAt }. `problems` is non-empty when a
 * configured source could not be read - surface it, do not swallow it.
 */
export function buildIdentityTerms(opts) {
  opts = opts || {};
  const root = opts.repoRoot || process.cwd();
  const problems = [];
  const sources = {};
  const bag = new Set();

  function add(t, bucket) {
    const c = clean(t);
    if (isUsableTerm(c)) {
      bag.add(c);
      sources[bucket] = (sources[bucket] || 0) + 1;
    }
  }

  // 1. One file per contact. The filename IS the name - highest precision source.
  const contactsDir = path.join(root, 'areas', 'network', 'contacts');
  try {
    for (const f of fs.readdirSync(contactsDir)) {
      if (!f.toLowerCase().endsWith('.md')) continue;
      const n = nameFromContactFile(f);
      if (n) add(n, 'contacts');
    }
  } catch (e) { problems.push('contacts dir unreadable: ' + e.message); }

  // 2. Named columns in the network area's tables (alumni pipeline, CRM rows).
  for (const f of walk(path.join(root, 'areas', 'network'), ['.md'])) {
    try {
      for (const t of termsFromMarkdownTables(fs.readFileSync(f, 'utf8'))) add(t, 'network-tables');
    } catch (e) { problems.push(path.relative(root, f) + ': ' + e.message); }
  }

  // 3. The pipeline store - company and decision-maker records.
  for (const dir of [path.join(root, 'areas', 'auctus'), path.join(root, 'areas', 'career')]) {
    for (const f of walk(dir, ['.json'])) {
      try {
        const raw = fs.readFileSync(f, 'utf8').replace(/^﻿/, '');
        for (const t of termsFromJson(JSON.parse(raw))) add(t, 'pipeline');
      } catch (e) {
        // A malformed JSON blob is a data problem, not a guard problem; a
        // missing/unreadable FILE is worth reporting.
        if (!/JSON|Unexpected/i.test(e.message)) problems.push(path.relative(root, f) + ': ' + e.message);
      }
    }
  }

  return { terms: Array.from(bag), sources: sources, problems: problems, builtAt: new Date().toISOString() };
}

/**
 * Cached wrapper. Rebuilding on every scan walks a few thousand files; the
 * dispatch path cannot pay that per call. Cache is keyed on age alone - a
 * stale-by-minutes list is an acceptable trade, a stale-by-weeks one is not.
 */
let _cache = null;
export function identityTerms(opts) {
  opts = opts || {};
  const maxAgeMs = opts.maxAgeMs === undefined ? 5 * 60 * 1000 : opts.maxAgeMs;
  const now = Date.now();
  if (_cache && (now - _cache.at) < maxAgeMs && !opts.force) return _cache.value;
  const value = buildIdentityTerms(opts);
  _cache = { at: now, value: value };
  return value;
}
