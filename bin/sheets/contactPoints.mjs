/**
 * Contact-point extraction — every way we can actually reach a person.
 *
 * The CRM schema (`areas/network/CRM-SPEC.md`) has no `email:` field. It never
 * did: the five-field gate is name / firm / seat / why-them / source-url, and
 * a reachable address was always something extro wrote into the prose. So the
 * addresses exist in the files, they are just not a column.
 *
 * This turns them into one. It is deterministic — no model, no network, no
 * guessing — and it reads the SAME raw markdown the parser reads, so it can
 * never disagree with the CRM about who exists.
 *
 * ## The confidence label is the whole point
 *
 * `areas/network/CRM-SPEC.md` and the bosch enrichment lane both record the
 * same rule the hard way: **a pattern-matched address presented as a fact is
 * worse than no address**, because it routes real outreach into a bounce and
 * the failure is attributed to the message rather than to the address.
 *
 * So every point carries a `confidence`:
 *
 * | Label      | What it means                                              | May Kenneth send? |
 * |------------|------------------------------------------------------------|-------------------|
 * | `verified` | The file states it as retrieved fact, or it sits in a gate  | Yes               |
 * |            | table / a line that says verified/confirmed/direct          |                   |
 * | `pattern`  | The file itself flags it as inferred, guessed, likely,      | **No** — confirm  |
 * |            | assumed, or a firm-format pattern                          | first             |
 * | `found`    | Present in the file with no claim either way                | At his risk       |
 *
 * `found` is deliberately not promoted to `verified`. An address with no stated
 * provenance is an address with no stated provenance, and the sheet says so.
 */

/** Addresses that are infrastructure, not people. Never a contact point. */
const NOISE_EMAIL =
  /^(?:no-?reply|do-?not-?reply|postmaster|webmaster|abuse|privacy|support|info|admin|hello|contact)@/i;

/** Domains that appear in citations and boilerplate, not in reachability. */
const NOISE_EMAIL_DOMAIN = /@(?:example\.(?:com|org|net)|sentry\.io|schema\.org|w3\.org)$/i;

const RE = {
  email: /[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}/g,
  linkedin: /https?:\/\/(?:[a-z]{2,3}\.)?linkedin\.com\/in\/[A-Za-z0-9\-_%]+\/?/gi,
  x: /https?:\/\/(?:www\.)?(?:x|twitter)\.com\/(?!i\/|home|search|share)[A-Za-z0-9_]{2,15}\/?/gi,
  /** Deliberately strict. A loose phone regex eats dates, scores and zip+4. */
  phone: /(?:\+1[\s.-]?)?\(?\b[2-9]\d{2}\)?[\s.-]\d{3}[\s.-]\d{4}\b/g,
};

/**
 * Bare `pattern` counts, not only `pattern-matched`.
 *
 * A file that says "the firm email pattern is first.last@" is making a pattern
 * claim, and requiring the hyphenated form let that read as `verified` whenever
 * the same line also carried the word "verified" — which is exactly how a
 * guessed address gets presented as a fact.
 */
const PATTERN_WORDS =
  /\b(?:pattern|inferred?|guess(?:ed)?|likely|assumed?|presumed?|unverified|not verified|best guess|format)\b/i;

const VERIFIED_WORDS =
  /\b(?:verified|confirmed|retrieved|first[-\s]party|stated|direct(?:ly)? (?:reachable|listed|published)|published on|listed on)\b/i;

/**
 * Score one line of context into a confidence label.
 *
 * `pattern` wins ties on purpose. A line reading "verified the firm's email
 * pattern is first.last@" is a pattern claim wearing the word "verified", and
 * failing it closed costs one confirmation click; failing it open costs a
 * bounce against Kenneth's name.
 */
export function confidenceFor(context) {
  const c = String(context || "");
  if (PATTERN_WORDS.test(c)) return "pattern";
  if (VERIFIED_WORDS.test(c)) return "verified";
  return "found";
}

/** Strip trailing markdown/prose punctuation a URL regex happily swallows. */
function trimUrl(u) {
  return String(u).replace(/[)\]}>.,;:'"`*]+$/, "").replace(/\/$/, "");
}

function isNoiseEmail(addr) {
  return NOISE_EMAIL.test(addr) || NOISE_EMAIL_DOMAIN.test(addr);
}

/**
 * Extract every reachable contact point from one raw contact/alumni file.
 *
 * @param {string} text raw markdown, frontmatter included
 * @returns {{kind: string, value: string, confidence: string, context: string}[]}
 *   de-duplicated by `kind|value`, keeping the STRONGEST confidence seen for a
 *   value — one line saying "verified" outranks five that say nothing.
 */
export function extractContactPoints(text) {
  const src = String(text || "");
  const lines = src.split(/\r?\n/);
  /** @type {Map<string, {kind:string,value:string,confidence:string,context:string}>} */
  const out = new Map();
  const rank = { pattern: 0, found: 1, verified: 2 };

  const add = (kind, value, line) => {
    if (!value) return;
    const key = `${kind}|${value.toLowerCase()}`;
    const context = line.replace(/\s+/g, " ").trim().slice(0, 300);
    const confidence = confidenceFor(context);
    const prev = out.get(key);
    if (prev && rank[prev.confidence] >= rank[confidence]) return;
    out.set(key, { kind, value, confidence, context });
  };

  for (const line of lines) {
    // Emails: skip anything that is part of a URL (mailto: is fine, http is not).
    for (const m of line.matchAll(RE.email)) {
      const addr = m[0];
      const before = line.slice(0, m.index);
      if (/https?:\/\/\S*$/.test(before)) continue;
      if (isNoiseEmail(addr)) continue;
      add("email", addr, line);
    }
    for (const m of line.matchAll(RE.linkedin)) add("linkedin", trimUrl(m[0]), line);
    for (const m of line.matchAll(RE.x)) add("x", trimUrl(m[0]), line);
    // Phones only on a line that says it is one — the regex alone is not enough.
    if (/\b(?:phone|tel|mobile|cell|direct|call)\b/i.test(line)) {
      for (const m of line.matchAll(RE.phone)) add("phone", m[0].trim(), line);
    }
  }
  return [...out.values()];
}

/**
 * Flatten points to one row-friendly summary.
 *
 * The sheet gets one column per channel holding the BEST address for it, plus a
 * parallel confidence column, plus a count of the rest. Kenneth reads a row, not
 * a join.
 */
export function summarizePoints(points) {
  const pick = (kind) => {
    const of = points.filter((p) => p.kind === kind);
    const rank = { verified: 0, found: 1, pattern: 2 };
    of.sort((a, b) => rank[a.confidence] - rank[b.confidence]);
    return of[0] || null;
  };
  const email = pick("email");
  const linkedin = pick("linkedin");
  const x = pick("x");
  const phone = pick("phone");
  return {
    email: email ? email.value : "",
    emailConfidence: email ? email.confidence : "",
    linkedin: linkedin ? linkedin.value : "",
    x: x ? x.value : "",
    phone: phone ? phone.value : "",
    phoneConfidence: phone ? phone.confidence : "",
    /** Every channel we have ANY address on — the "what else have we got" cell. */
    channels: [...new Set(points.map((p) => p.kind))].sort().join(", "),
    pointCount: points.length,
    /** True when nothing on this person is sendable without confirming it first. */
    reachable: Boolean(
      (email && email.confidence !== "pattern") || linkedin || x,
    ),
  };
}
