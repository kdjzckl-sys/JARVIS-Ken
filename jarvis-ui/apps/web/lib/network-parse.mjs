// @ts-check
/**
 * Pure read-model parsers for the network CRM (`areas/network/`).
 *
 * ZERO fs, zero deps — every function takes file TEXT and returns plain data, so
 * the same code runs in the server reader (`lib/network.ts`), in the API guard,
 * and under `node --test lib/network-parse.test.mjs`.
 *
 * THE CONTRACT (areas/network/CRM-SPEC.md): the markdown is the source of truth
 * and this UI never writes to it. extro owns `contacts/<slug>.md`, pirate owns
 * `alumni/*.md`. A rebuilt JSON mirror of that data would drift from the agents'
 * daily writes — the same failure class as the deals.json BOM wipe — so there
 * isn't one. Only `decisions.json` and `draft-queue.jsonl` are written, and only
 * by the UI.
 *
 * Two doctrines are enforced here rather than left to the caller:
 *
 *   1. NEVER TRUST THE AGENT'S OWN COUNT. A `## Draft` heading is one draft; the
 *      count is the number of headings actually parsed. The 2026-07-29 extro
 *      pass self-reported "12 draft messages" against 7 real blocks. Where the
 *      parsed number disagrees with `<!-- draft-count: N -->`, the caller shows
 *      the parsed number and flags the gap.
 *
 *   2. NEVER INVENT A FIELD. No email is fabricated, no class year inferred, no
 *      count padded. A missing gate field makes a contact un-approvable rather
 *      than being filled in with a guess.
 *
 *   3. A DRAFT WITH NO RESEARCH BEHIND IT IS NOT A DRAFT. Every `## Draft` block
 *      must carry an `**Evidence:**` list naming the specific, sourced facts the
 *      message is built on, and the message itself must be free of template
 *      openers. Both are checked here, deterministically, with no LLM in the
 *      loop — see `assessDraftQuality`. A draft that fails either check is
 *      BLOCKED from the queue by `recordDecision`, not merely styled differently
 *      in the UI. Fail closed: no evidence block at all is the strictest fail,
 *      because "the agent forgot" and "the agent had nothing" are the same fact
 *      from the reader's side.
 */

/** The four networks, in the priority order the CRM README lists them. */
/**
 * Career lanes are cadence-governed and feed the Due-now panel. Standing lanes
 * (`faculty`, `work`, `personal`) hold people already in Kenneth's life — see
 * `areas/network/contacts/README.md`. They are rendered on the board but only
 * `faculty` can ever come due, and only on a real date its file carries.
 */
export const LANES = /** @type {const} */ ([
  "s-and-t",
  "auctus",
  "alt-ego",
  "college",
  "faculty",
  "work",
  "personal",
]);

/**
 * Lanes with NO elapsed-time cadence. A `work` or `personal` contact is never
 * "overdue" — Kenneth sees these people in real life, and a due-now card telling
 * him to contact his teammate turns the board into a nag and costs him trust in
 * the whole surface. They can still carry an explicit `next_touch` if he sets
 * one; what they never do is come due merely by sitting there.
 */
export const STANDING_LANES = /** @type {const} */ (["work", "personal"]);

/**
 * Cadence ceilings from `areas/network/contacts/README.md`. `maxDays` is the
 * "gone quiet" threshold: a contact with no touch logged that has sat longer
 * than this has fallen past the governing rule for its lane.
 */
export const CADENCE = {
  "s-and-t": {
    label: "4-8 weeks, never faster",
    game: "Be remembered when they hire",
    minDays: 28,
    maxDays: 56,
  },
  auctus: {
    label: "2-4 weeks",
    game: "Earn the meeting",
    minDays: 14,
    maxDays: 28,
  },
  "alt-ego": {
    label: "6-12 weeks",
    game: "Genuine peer network, not pitches",
    minDays: 42,
    maxDays: 84,
  },
  college: {
    label: "weekly to quarterly",
    game: "Relational base for the decade",
    minDays: 7,
    maxDays: 91,
  },
  faculty: {
    label: "semester-shaped",
    game: "They write the recommendation",
    minDays: 14,
    // A semester. A professor who last heard from Kenneth two terms ago cannot
    // write a specific letter — but the real trigger is the academic calendar,
    // not elapsed days, so this is a backstop rather than the governing rule.
    maxDays: 120,
  },
  work: {
    label: "ambient — no cadence",
    game: "Be the one they vouch for",
    minDays: 0,
    maxDays: null,
  },
  personal: {
    label: "unscheduled",
    game: "Surfaced, never scheduled",
    minDays: 0,
    maxDays: null,
  },
  /**
   * The Hall Street Fund lane. NOT a member of `LANES` — it holds institutional
   * invitees from `alumni/pipeline.md`, not 1:1 contacts, and it never appears
   * in the extro roster. It has a null ceiling because every "next touch" in
   * that file is a CONDITION ("after Glory/Reddy reply", "fall first touch"),
   * never a date — so nothing in it can go quiet on elapsed time.
   */
  fund: {
    label: "condition-gated — no elapsed-time cadence",
    game: "One institutional ask, on the fund's platform",
    minDays: 0,
    maxDays: null,
  },
};

/** Cadence entry for a lane, falling back to the slowest ceiling for an unknown lane. */
export function cadenceFor(lane) {
  return CADENCE[lane] || { label: "unspecified", game: "", minDays: 0, maxDays: 91 };
}

// ── primitives ────────────────────────────────────────────────────────────

/**
 * Unicode direction overrides, isolates, zero-width characters and stray BOMs.
 *
 * These must never survive into a draft body. The approval card is the ONLY
 * control on this surface — its own comment says Kenneth is approving the exact
 * text that gets queued — and a bidi override breaks that equivalence: the card
 * can render one string while the queued bytes say another. The text originates
 * in pages the outreach target controls, so this is attacker-supplied. Trojan
 * Source class (CVE-2021-42574).
 */
const UNICODE_CONTROLS = /[​-‏‪-‮⁦-⁩﻿]/g;

export function stripUnicodeControls(s) {
  return String(s ?? "").replace(UNICODE_CONTROLS, "");
}

/**
 * Strip a UTF-8 BOM, normalize CRLF, and remove Unicode controls. Every parser
 * entry point runs this, so what the card renders equals what reaches the queue.
 */
function clean(text) {
  const s = typeof text === "string" ? text : "";
  return stripUnicodeControls((s.charCodeAt(0) === 0xfeff ? s.slice(1) : s)).replace(/\r\n?/g, "\n");
}

/**
 * Flatten inline markdown to plain text. Deliberately returns TEXT, not HTML —
 * nothing on this surface is rendered with dangerouslySetInnerHTML, so there is
 * no markup-injection path from an agent-written file into the DOM at all.
 */
export function stripInlineMd(s) {
  // Also applied at `clean()`; repeated here because this helper is called
  // directly on table cells and headings, and a control character must not
  // survive on any path into rendered or queued text.
  return stripUnicodeControls(s)
    .replace(/!\[([^\]]*)\]\([^)]*\)/g, "$1")
    .replace(/\[([^\]]+)\]\([^)]*\)/g, "$1")
    .replace(/~~([^~]+)~~/g, "$1")
    .replace(/\*\*([^*]+)\*\*/g, "$1")
    .replace(/(^|[^*])\*([^*]+)\*/g, "$1$2")
    .replace(/`([^`]+)`/g, "$1")
    .replace(/\s+/g, " ")
    .trim();
}

/** ISO date (YYYY-MM-DD) or "" if the string carries none. */
function firstDate(s) {
  const m = /(\d{4}-\d{2}-\d{2})/.exec(String(s || ""));
  return m ? m[1] : "";
}

/** Whole days from `from` to `to` (both YYYY-MM-DD). NaN-safe: null when unknown. */
export function daysBetween(from, to) {
  if (!from || !to) return null;
  const a = Date.parse(`${from}T00:00:00Z`);
  const b = Date.parse(`${to}T00:00:00Z`);
  if (Number.isNaN(a) || Number.isNaN(b)) return null;
  return Math.round((b - a) / 86400000);
}

/** Split a markdown table row into trimmed cells (outer pipes removed). */
function tableCells(line) {
  return line
    .trim()
    .replace(/^\|/, "")
    .replace(/\|$/, "")
    .split("|")
    .map((c) => c.trim());
}

/** True for a `|---|---|` separator row. */
function isSeparatorRow(line) {
  return /^\|[\s\-:|]+\|$/.test(line.trim());
}

/**
 * Every markdown table in `text`, as `{ header: string[], rows: string[][] }`.
 * A file with several tables (unverified.md has two with different shapes) is
 * disambiguated by the caller on header content, never on position.
 */
export function parseTables(text) {
  const lines = clean(text).split("\n");
  const tables = [];
  let cur = null;
  for (const line of lines) {
    const isRow = line.trim().startsWith("|");
    if (!isRow) {
      if (cur && cur.rows.length) tables.push(cur);
      cur = null;
      continue;
    }
    if (isSeparatorRow(line)) continue;
    const cells = tableCells(line);
    if (!cur) cur = { header: cells, rows: [] };
    else cur.rows.push(cells);
  }
  if (cur && cur.rows.length) tables.push(cur);
  return tables;
}

// ── frontmatter ───────────────────────────────────────────────────────────

/**
 * Split `---` YAML frontmatter from the body. Handles the two shapes the live
 * contact files use: `key: value` scalars (including `key: ""` for "not yet")
 * and `key:` followed by indented `- item` list entries.
 */
export function parseFrontmatter(text) {
  const src = clean(text);
  const data = /** @type {Record<string, any>} */ ({});
  if (!src.startsWith("---\n")) return { data, body: src };

  const end = src.indexOf("\n---", 3);
  if (end === -1) return { data, body: src };
  const head = src.slice(4, end).split("\n");
  const body = src.slice(src.indexOf("\n", end + 1) + 1);

  let listKey = "";
  for (const raw of head) {
    const item = /^\s+-\s+(.*)$/.exec(raw);
    if (item && listKey) {
      data[listKey].push(item[1].trim());
      continue;
    }
    const kv = /^([A-Za-z_][\w-]*):\s*(.*)$/.exec(raw);
    if (!kv) continue;
    const key = kv[1];
    const val = kv[2].trim();
    if (val === "") {
      // A bare `key:` opens a list; `key: ""` is an explicit empty scalar.
      data[key] = [];
      listKey = key;
      continue;
    }
    listKey = "";
    if (val === '""' || val === "''") data[key] = "";
    else if (val === "true") data[key] = true;
    else if (val === "false") data[key] = false;
    else data[key] = val.replace(/^["'](.*)["']$/, "$1");
  }
  return { data, body };
}

/** Body split into `## ` sections: `{ heading, title, lines }`, in file order. */
export function parseSections(body) {
  const lines = clean(body).split("\n");
  const sections = [];
  let cur = null;
  for (const line of lines) {
    const h = /^##\s+(.*)$/.exec(line);
    if (h) {
      if (cur) sections.push(cur);
      cur = { heading: h[1].trim(), title: stripInlineMd(h[1]), lines: [] };
      continue;
    }
    if (cur) cur.lines.push(line);
  }
  if (cur) sections.push(cur);
  return sections;
}

/** Joined prose of the first section whose title matches `re`, or "". */
function sectionText(sections, re) {
  const s = sections.find((x) => re.test(x.title));
  return s ? s.lines.join("\n").trim() : "";
}

// ── research evidence + slop detection ────────────────────────────────────

/**
 * The evidence vocabulary. A `**Evidence:**` bullet opens with one of these
 * words, and the word is not decoration — it is what makes "generic evidence"
 * detectable at all.
 *
 * `role` and `firm` are GENERIC: they restate the gate table, which every
 * contact already has by definition. A draft whose entire research basis is
 * "she works at BlackRock as an associate" is exactly the generic message
 * Kenneth is complaining about, and it would sail through a check that only
 * counted evidence items. So sufficiency requires at least one SPECIFIC kind —
 * something that had to be looked up about *this person*, not read off their
 * job title.
 */
export const EVIDENCE_KINDS = /** @type {const} */ ([
  "role", // current seat / title
  "firm", // current employer
  "move", // a recent change — new seat, new firm, promotion, relocation
  "work", // a paper, deal, product, post, talk, or public artifact they made
  "event", // something they attended, spoke at, or organized, with a date
  "tie", // a shared connection, school, cohort, club, or employer
  "interest", // a stated interest, opinion, or thesis in their own words
]);

/** Kinds that restate the gate table rather than adding research. */
export const GENERIC_EVIDENCE_KINDS = /** @type {const} */ (["role", "firm"]);

/** Kinds that required actually researching the person. */
export const SPECIFIC_EVIDENCE_KINDS = /** @type {const} */ ([
  "move",
  "work",
  "event",
  "tie",
  "interest",
]);

/**
 * The fund lane's specific kinds — `tie` is DEMOTED here, and only here.
 *
 * In the contacts lane a shared school or cohort is genuine signal: it is often
 * the whole reason the touch is warm, and finding it took work. In the Hall
 * Street Fund lane it is the ENTRY CONDITION — every person in `pipeline.md` is
 * a Seton Hall alum by definition, the table already carries a `SHU tie` column
 * for it, and a `tie` bullet saying so restates the gate for exactly the same
 * reason `role` and `firm` do. A draft whose only researched fact is "went to
 * Seton Hall" is the generic fund invitation this gate exists to stop.
 *
 * Demoting it does not discard it: a `tie` bullet is still a valid evidence item
 * and still counts toward the two-item floor (pirate's Belfatto class-year proof
 * from Form ADV Part 2B is real research and stays on the card). It simply
 * cannot be the ONLY thing that makes the draft specific.
 */
export const ALUMNI_SPECIFIC_EVIDENCE_KINDS = /** @type {const} */ ([
  "move",
  "work",
  "event",
  "interest",
]);

/** The lanes the quality gate knows. `fund` applies the alumni threshold. */
export function specificKindsFor(lane) {
  return lane === "fund" ? ALUMNI_SPECIFIC_EVIDENCE_KINDS : SPECIFIC_EVIDENCE_KINDS;
}

/** Minimum valid evidence items before a draft may be queued. */
export const MIN_EVIDENCE_ITEMS = 2;

/**
 * How far a blockquote's length may sit from the count a draft states about
 * itself and still be read as that message.
 *
 * Tight on purpose. These files derive the number with `len()` against the
 * string, so a correct one is exact and the slack only absorbs a trailing
 * newline or a smart-quote normalization. The gap this has to tell apart is
 * hundreds of characters wide — 297 against 1197 in the worst live case — so
 * nothing is bought by loosening it, and a loose window would start matching
 * annotations on short drafts.
 *
 * A count that is simply WRONG (vina-reddy carried 294 against a true 297 for
 * eighteen days) fails the match and the draft falls through to ambiguous —
 * which is the correct outcome: a file that miscounts its own message has not
 * told us which quote is the message.
 */
export const STATED_COUNT_TOLERANCE = 2;

/**
 * A draft heading that retires ITS OWN draft.
 *
 * These files keep superseded variants in place for the diff rather than
 * deleting them, and mark them in the heading: "VARIANT A — ⛔ RETIRED
 * 2026-08-27. DO NOT SEND. Kept for the diff only."
 *
 * That notice is DRAFT scope. It was previously read at CONTACT scope by
 * `blockReason`, whose prose scan matched "do not send" in any section title —
 * including a Draft one. The result was that keeping a dead variant for the
 * diff hard-blocked the whole person: `vina-reddy.md` and `aubrey-amatelli.md`
 * both had a live, evidence-backed, send-ready draft sitting under a retired
 * sibling, and the board refused every verdict on both while ranking them #1
 * and #2 in the worklist by lateness. Aubrey already carried a recorded `yes`.
 *
 * So the notice now blocks the one draft it is written on, and nothing else.
 * The safety it was providing is not lost — it is applied where it was aimed.
 */
export const RETIREMENT_MARKER = /\b(?:retired|superseded|do not send|obsolete|withdrawn)\b/i;

/**
 * Field separator inside an evidence bullet. Em dash is the house style in these
 * files; the ASCII forms are accepted so a writer that loses the dash on a
 * copy-paste does not silently produce an unparseable line that then reads as
 * "no evidence" for a draft that has some.
 */
const EVIDENCE_SEP = /\s+(?:—|–|\|{1,2}|--)\s+/;

/** `(retrieved 2026-07-28)` trailing a source. Optional, but recorded when present. */
const RETRIEVED = /\(\s*retrieved\s+(\d{4}-\d{2}-\d{2})\s*\)/i;

/**
 * A source string that can actually be checked.
 *
 * Two shapes only. An `https?://` URL is the ordinary case — the page the fact
 * came from. `touchpoint:YYYY-MM-DD` covers a fact that legitimately has no URL
 * because it came from a conversation: it points at a dated line in the same
 * file's `## Touchpoints` log, which is verifiable in-file. Anything else — a
 * bare "LinkedIn", "her profile", "we spoke" — is not a source, it is a claim
 * that a source exists, and it fails.
 */
function evidenceSourceOk(source) {
  const s = String(source || "")
    .replace(RETRIEVED, "")
    .trim();
  if (/^https?:\/\/\S+$/i.test(s)) return true;
  return /^touchpoint:\s*\d{4}-\d{2}-\d{2}$/i.test(s);
}

/** Words that carry no identifying weight even when capitalized. */
const NOT_A_PROPER_NOUN = new Set([
  "a", "an", "and", "at", "as", "but", "by", "for", "from", "he", "her", "his",
  "i", "in", "is", "it", "its", "of", "on", "or", "she", "that", "the", "their",
  "them", "they", "this", "to", "was", "were", "with", "you", "your",
  "monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday",
]);

/** Every `[A-Za-z0-9]+` run, lowercased. The comparison alphabet for grounding. */
function wordSet(s) {
  const out = new Set();
  for (const m of String(s || "").matchAll(/[A-Za-z0-9]+/g)) out.add(m[0].toLowerCase());
  return out;
}

/**
 * Tokens in `s` that identify something — a capitalized word that is not merely
 * sentence-initial, or any token carrying a digit (a year, a class, a size).
 * These are what a hyper-personalized message is expected to actually contain.
 */
function identifyingTokens(s) {
  const text = String(s || "");
  const out = new Set();
  let first = true;
  for (const m of text.matchAll(/[A-Za-z0-9][A-Za-z0-9'&.-]*/g)) {
    const tok = m[0];
    const bare = tok.replace(/[^A-Za-z0-9]/g, "");
    if (bare.length < 3) {
      first = false;
      continue;
    }
    const hasDigit = /\d/.test(bare);
    const capitalized = /^[A-Z]/.test(tok);
    const lower = bare.toLowerCase();
    if (NOT_A_PROPER_NOUN.has(lower)) {
      first = false;
      continue;
    }
    // A capitalized word in the first position of the string is just a sentence
    // opener; it is not evidence that the writer named anything.
    if (hasDigit || (capitalized && !first)) out.add(lower);
    first = false;
  }
  return out;
}

/**
 * Is this stated fact specific enough to have required research?
 *
 * Deterministic proxy, deliberately crude: a real fact about a person is not
 * three words long and names something — a firm, a date, a title, a paper. "She
 * is in finance" fails both halves. This is a floor, not a judgement of quality;
 * the human still reads the evidence before approving.
 */
const MIN_EVIDENCE_FACT_CHARS = 20;

function evidenceFactSpecific(fact) {
  const t = stripInlineMd(fact);
  if (t.length < MIN_EVIDENCE_FACT_CHARS) return false;
  if (identifyingTokens(t).size > 0) return true;
  // A direct quotation is the strongest evidence there is and often carries no
  // proper noun at all — an `interest` item is usually the person's own words
  // about what they want next. A quoted span counts on its own.
  return /["“'‘]([^"”'’]{12,})["”'’]/.test(t);
}

/**
 * Parse the `**Evidence:**` bullet list out of a draft section's lines.
 *
 * Shape (documented in `areas/network/CRM-SPEC.md`):
 *
 *   **Evidence:**
 *   - event — Spoke on the Women in Wealth panel at the Feb 2026 O'Brien
 *     Colloquium — https://shu.edu/… (retrieved 2026-07-28)
 *   - tie — Seton Hall '17, sits on the SHU Alumni Board — https://… (retrieved 2026-07-28)
 *
 * `kind — fact — source`. The FIRST separator ends the kind and the LAST one
 * opens the source, so a fact may contain dashes of its own. Continuation lines
 * (indented, no leading bullet) fold back into the item, because these files
 * hard-wrap at ~78 columns and a wrapped source URL must not be truncated into
 * an unverifiable fragment.
 *
 * Every item is returned whether or not it validates, with its problems
 * attached. A malformed item is never dropped: dropping it would make a draft
 * with three broken evidence lines indistinguishable from a draft with none,
 * and the writer would get no signal about which.
 */
export function parseEvidence(lines) {
  const items = [];
  let started = false;
  /** @type {string[]} */
  const raws = [];
  for (const raw of lines) {
    const line = raw.replace(/\s+$/, "");
    if (!started) {
      if (/^\s*\*\*evidence:?\*\*:?\s*$/i.test(line)) started = true;
      continue;
    }
    if (!line.trim()) continue;
    const bullet = /^\s*[-*+]\s+(.*)$/.exec(line);
    if (bullet) {
      raws.push(bullet[1].trim());
      continue;
    }
    // Indented continuation of the current bullet — fold it in.
    if (raws.length && /^\s{2,}\S/.test(line)) {
      raws[raws.length - 1] += ` ${line.trim()}`;
      continue;
    }
    // Anything else (a new bold key, a blockquote, a heading) ends the list.
    break;
  }

  for (const raw of raws) {
    const parts = raw.split(EVIDENCE_SEP).map((p) => p.trim()).filter(Boolean);
    /** @type {string[]} */
    const problems = [];

    if (parts.length < 3) {
      items.push({
        kind: "unspecified",
        fact: stripInlineMd(raw),
        source: "",
        retrieved: "",
        valid: false,
        problems: ['not in "kind — fact — source" form'],
      });
      continue;
    }

    const kindRaw = stripInlineMd(parts[0]).toLowerCase().replace(/[^a-z]/g, "");
    const sourceRaw = parts[parts.length - 1];
    const fact = stripInlineMd(parts.slice(1, -1).join(" — "));

    const kind = /** @type {string[]} */ (EVIDENCE_KINDS).includes(kindRaw)
      ? kindRaw
      : "unspecified";
    if (kind === "unspecified") {
      problems.push(`"${kindRaw || parts[0]}" is not one of: ${EVIDENCE_KINDS.join(", ")}`);
    }
    if (!evidenceFactSpecific(fact)) {
      problems.push("the stated fact is too short or names nothing specific");
    }
    const retrievedMatch = RETRIEVED.exec(sourceRaw);
    const source = stripUnicodeControls(sourceRaw.replace(RETRIEVED, "").trim());
    if (!evidenceSourceOk(sourceRaw)) {
      problems.push("source is not a URL or a touchpoint:YYYY-MM-DD reference");
    }

    items.push({
      kind,
      fact,
      source,
      retrieved: retrievedMatch ? retrievedMatch[1] : "",
      valid: problems.length === 0,
      problems,
    });
  }

  return items;
}

/**
 * THE SLOP LIST. Editable in one place, on purpose.
 *
 * Every entry is a phrase that signals the message was written from a template
 * rather than from research — the tells Kenneth named, plus the neighbouring
 * clichés that travel with them. These are checked against the rendered draft
 * body server-side, deterministically. No LLM: a non-deterministic gate on a
 * non-deterministic writer gives you two things that can both be wrong at once,
 * and this control has to be auditable.
 *
 * `openerOnly` patterns are checked against the first sentence-ish span only —
 * "impressive" is a fine word in the middle of a specific sentence and a tell as
 * an opening move.
 */
export const SLOP_OPENER_CHARS = 140;

export const SLOP_PATTERNS = /** @type {const} */ ([
  {
    id: "hope-well",
    label: '"hope this finds you well"',
    re: /\bhope\s+(?:that\s+)?(?:this|the|my)?\s*(?:e-?mail|message|note|letter)?\s*(?:finds?\s+you\s+well|you(?:'re|’re| are)\s+doing\s+well|all\s+is\s+well|you\s+are\s+well)\b/i,
  },
  {
    id: "came-across",
    label: '"I came across your profile"',
    re: /\bcame\s+across\s+(?:your|you’r?e?|the)\b/i,
  },
  {
    id: "stumbled-upon",
    label: '"I stumbled upon your…"',
    re: /\bstumbled\s+(?:up)?on\b/i,
  },
  {
    id: "reach-out",
    label: '"reaching out"',
    re: /\breach(?:ing|ed)?\s+out\b/i,
  },
  { id: "touch-base", label: '"touch base"', re: /\btouch\s+base\b/i },
  { id: "circle-back", label: '"circle back"', re: /\bcircle\s+back\b/i },
  { id: "pick-your-brain", label: '"pick your brain"', re: /\bpick\s+your\s+brain\b/i },
  { id: "as-a-fellow", label: '"as a fellow …"', re: /\bas\s+a\s+fellow\b/i },
  {
    id: "wanted-to-connect",
    label: '"just wanted to connect / introduce myself"',
    re: /\b(?:just\s+)?wanted\s+to\s+(?:connect|introduce\s+myself|reach\s+out)\b/i,
  },
  {
    id: "would-love-to",
    label: '"I\'d love to connect / learn more"',
    re: /\b(?:i’d|i'd|i\s+would)\s+love\s+to\s+(?:connect|chat|learn\s+more|hear\s+more|get\s+your\s+thoughts)\b/i,
  },
  {
    id: "know-youre-busy",
    label: '"I know you\'re busy"',
    re: /\bknow\s+(?:that\s+)?you(?:'re|’re| are)\s+(?:very\s+|super\s+)?busy\b/i,
  },
  {
    id: "corporate-filler",
    label: "corporate filler (synergy / value-add / passionate about)",
    re: /\b(?:synerg(?:y|ies|istic)|value[-\s]add(?:ed)?|leverage\s+my|circle\s+of\s+influence|passionate\s+about|in\s+today(?:'s|’s)\s+(?:fast[-\s]paced|ever[-\s]changing|competitive))\b/i,
  },
  {
    id: "superlative-opener",
    label: "superlative opener (huge fan / incredible / blown away)",
    openerOnly: true,
    re: /\b(?:huge\s+fan|big\s+fan|massive\s+fan|blown\s+away|incredible|amazing|inspiring|impressive|awe-?inspiring|love\s+what\s+you(?:'re|’re| are)\s+doing|admire\s+your)\b/i,
  },
]);

/**
 * Assess one parsed draft against the research contract.
 *
 * `grounding` carries the contact's own identifying strings — firm, seat, role —
 * so the last check can ask the question that actually matters: does this
 * message name anything about THIS PERSON, or would it read identically if you
 * swapped the name at the top? The contact's own name is deliberately excluded
 * from the grounding set: every draft opens with it, so counting it would make
 * the check pass on every template ever written.
 *
 * Returns `ok:false` with human-readable `reasons`. Those reasons are what the
 * API returns on refusal and what the board renders — a blocked draft says why
 * it is blocked, in the same words, in both places.
 */
export function assessDraftQuality(draft, grounding = {}) {
  const evidence = Array.isArray(draft.evidence) ? draft.evidence : [];
  const valid = evidence.filter((e) => e.valid);
  const kinds = new Set(valid.map((e) => e.kind));
  // The fund lane demotes `tie` — see ALUMNI_SPECIFIC_EVIDENCE_KINDS.
  const specificKinds = /** @type {string[]} */ (specificKindsFor(grounding.lane));
  const specific = specificKinds.filter((k) => kinds.has(k));

  /** @type {string[]} */
  const reasons = [];

  // Structural refusals — nothing to do with research, everything to do with
  // not queueing a message we cannot identify or deliver.
  if (draft.bodyAmbiguous) {
    reasons.push(
      `the section holds ${draft.quoteRuns} blockquotes and no **Subject:** line to say which is the message — ambiguous, refusing to guess which text goes out`,
    );
  }
  if (!String(draft.body || "").trim()) {
    reasons.push("no message body in this draft block");
  }
  if (draft.retired) {
    // Draft scope, deliberately. The heading retires this variant; the contact
    // is still workable through its live sibling. See RETIREMENT_MARKER.
    reasons.push(
      `this draft is retired by its own heading (“${String(draft.label || "").trim()}”) — it is kept for the diff and must not go out`,
    );
  }
  if (draft.channel === "unspecified") {
    // The queue line carries `channel`, and its consumer routes on it. A draft
    // that never states how it is delivered — or names two doors and picks
    // neither — cannot be queued. Inferring one is the same class of mistake as
    // inventing an email address.
    reasons.push(
      draft.channelAmbiguous
        ? "the **Channel:** declaration offers several channels and picks none — choose one; the queue routes on this field"
        : "no **Channel:** stated — the draft does not say how it is delivered",
    );
  }

  /** @type {string[]} */
  const evidenceReasons = [];
  if (evidence.length === 0) {
    evidenceReasons.push("no **Evidence:** block — the draft states no researched fact at all");
  } else if (valid.length < MIN_EVIDENCE_ITEMS) {
    const bad = evidence.length - valid.length;
    evidenceReasons.push(
      `only ${valid.length} of ${evidence.length} evidence item(s) validate (need ${MIN_EVIDENCE_ITEMS})` +
        (bad ? `; ${bad} malformed` : ""),
    );
  }
  if (valid.length >= MIN_EVIDENCE_ITEMS && specific.length === 0) {
    const restated =
      grounding.lane === "fund"
        ? "role/firm/tie — which only restate the pipeline row (every person in this lane is an alum)"
        : `${GENERIC_EVIDENCE_KINDS.join("/")}, which only restates the gate table`;
    evidenceReasons.push(
      `evidence is generic — every item is ${restated}. Need at least one of: ${specificKinds.join(", ")}`,
    );
  }
  const evidenceOk = evidenceReasons.length === 0;
  reasons.push(...evidenceReasons);

  const body = String(draft.body || "");
  const opener = body.slice(0, SLOP_OPENER_CHARS);
  const slop = [];
  for (const p of SLOP_PATTERNS) {
    const hay = p.openerOnly ? opener : body;
    const m = p.re.exec(hay);
    if (!m) continue;
    slop.push({ id: p.id, label: p.label, excerpt: m[0] });
  }
  for (const s of slop) reasons.push(`template phrase: ${s.label} — "${s.excerpt}"`);

  // Person-specific grounding. Built from the researched facts plus the
  // contact's firm/seat/role; the name is excluded (see the doc comment).
  const groundingSource = [
    grounding.firm || "",
    grounding.seat || "",
    grounding.role || "",
    ...valid.map((e) => e.fact),
  ].join(" ");
  const nameTokens = wordSet(grounding.name || "");
  const groundTokens = [...identifyingTokens(groundingSource)].filter((t) => !nameTokens.has(t));
  const bodyTokens = wordSet(body);
  const hits = groundTokens.filter((t) => bodyTokens.has(t));
  const grounded = hits.length > 0;
  if (!grounded) {
    reasons.push(
      "the message names nothing specific to this person — swap the name at the top and it reads the same",
    );
  }

  return {
    evidence,
    validCount: valid.length,
    kinds: [...kinds],
    specificKinds: specific,
    evidenceOk,
    slop,
    grounded,
    groundedBy: hits,
    ok: reasons.length === 0,
    reasons,
  };
}

/**
 * THE QUEUE REFUSAL. One function, called by the API and rendered by the board,
 * so the two can never disagree about whether a draft may go out.
 *
 * Returns null when the draft may be queued, or `{ code, headline, reasons }`
 * when it may not. `headline` is deliberately an instruction, not a status —
 * "unresearched — send back to extro" tells Kenneth what to DO with it, where
 * "blocked" or a silently missing button would just make it look broken.
 */
export function researchRefusal(draft) {
  const q = draft && draft.quality;
  if (!q) {
    return {
      code: "unassessed",
      headline: "unassessed — send back to extro",
      reasons: ["this draft was parsed without a quality assessment"],
    };
  }
  if (q.ok) return null;
  return {
    code: "unresearched",
    headline: "unresearched — send back to extro",
    reasons: q.reasons,
  };
}

// ── drafts ────────────────────────────────────────────────────────────────

/**
 * Reconstruct the real message from a hard-wrapped markdown blockquote.
 *
 * The source files wrap at ~78 columns, so a naive read reports the author's
 * line breaks as the message's. Two rules recover the true text: a line that
 * opens a list item always starts a new logical line, and any other line is a
 * continuation of the previous one whenever that previous line ran long enough
 * to have been wrapped (>= 60 chars). Short standalone lines — a signature, a
 * lead-in like "Two things:" — keep their break. Blank quote lines stay as
 * paragraph breaks. Single-line notes (every LinkedIn draft) pass through
 * untouched, so their character counts remain exact.
 */
function unwrapQuote(quoteLines) {
  const WRAP_COL = 60;
  const paras = [];
  let cur = [];
  for (const raw of quoteLines) {
    const line = raw.replace(/^>\s?/, "");
    if (!line.trim()) {
      if (cur.length) paras.push(cur);
      cur = [];
      continue;
    }
    const isListItem = /^\s*(\d+[.)]|[-*+])\s+/.test(line);
    const prev = cur.length ? cur[cur.length - 1] : null;
    if (cur.length && !isListItem && prev.length >= WRAP_COL) {
      cur[cur.length - 1] = `${prev} ${line.trim()}`;
    } else {
      cur.push(line.trimEnd());
    }
  }
  if (cur.length) paras.push(cur);
  return paras.map((p) => p.join("\n")).join("\n\n").trim();
}

/**
 * The channel forms a writer may DECLARE, matched against the opening of a
 * declaration — never against surrounding prose.
 *
 * Order matters only in that each pattern is anchored, so they cannot overlap.
 */
const CHANNEL_DECLARATIONS = /** @type {const} */ ([
  { channel: "linkedin", re: /^linked\s?-?in\b/ },
  { channel: "email", re: /^e-?mails?\b/ },
  { channel: "x", re: /^(?:x|twitter)\b/ },
  { channel: "dm", re: /^(?:dm|direct message)\b/ },
  { channel: "text", re: /^(?:text|sms|imessage)\b/ },
  { channel: "phone", re: /^(?:phone|call|voice)\b/ },
  { channel: "in-person", re: /^in[-\s]person\b/ },
]);

/**
 * A declaration's clauses, in order, lowercased.
 *
 * Not just the first one: these paragraphs routinely open with a status
 * preamble the writer added when the channel was resolved — "**Channel —
 * RESOLVED 2026-08-04: LinkedIn, https://…**". Reading only the leading clause
 * saw "resolved 2026-08-04" and declared nothing.
 */
function clauses(s) {
  return String(s || "")
    .replace(/^[\s*_`>]+/, "") // drop any residual emphasis marks before the value
    .split(/[.;:,()—–]|\s+-\s+/)
    .map((c) => c.trim().toLowerCase())
    .filter(Boolean);
}

/**
 * A clause that NEGATES is not a declaration.
 *
 * This is what keeps clause-scanning from reopening the bug it fixes: without
 * it, "RESOLVED. Email addresses are not published for this person." would
 * anchor-match `email` on the second clause and declare the very channel the
 * sentence says does not exist. `\bnot\b` deliberately does not match "note",
 * which appears in almost every LinkedIn declaration.
 */
const NEGATED_CLAUSE = /\b(?:no|not|never|none|cannot|can't|without|unavailable|unpublished)\b/i;

/**
 * The channel a draft DECLARES. Never a substring sniff over prose.
 *
 * THE BUG THIS REPLACES (found 2026-08-10): the old version lowercased the whole
 * `**Channel:**` paragraph plus the heading and tested `\bemail\b` anywhere in
 * it. The CRM's own standing anti-fabrication sentence — "No email address was
 * retrieved and none may be constructed" — therefore reclassified the draft it
 * appears in as `channel: "email"`. Measured on the live corpus: FOUR LinkedIn
 * connection notes were flipped to email, every one of them by the sentence that
 * exists to prevent fabricating an address. A queued line routes on this field,
 * so the sentence guaranteeing no address exists was what caused the draft to be
 * filed as one that needs one.
 *
 * Two places count as a declaration, and nothing else does:
 *   1. The opening clause of the `**Channel:**` paragraph — "LinkedIn connection
 *      request with note. No email address was retrieved…" declares LinkedIn and
 *      the rest of the paragraph is commentary the parser must not read.
 *   2. A channel token opening a parenthetical in the heading — "## Draft —
 *      first touch (email, OVERDUE since 2026-07-29)". This is the writer
 *      stating it too, and `chris-droussiotis.md` declares it only here (its
 *      channel paragraph is a retrieval instruction, not a declaration).
 *
 * Anything else is `unspecified`, which the quality gate refuses to queue. Same
 * doctrine as the ambiguous blockquote: an unrecognized channel is refused, not
 * guessed.
 */
function channelsInClause(clause) {
  // A declaration may offer ALTERNATIVES — "X DM or LinkedIn connection note".
  // Each alternative is matched anchored (so prose still cannot declare
  // anything), and a clause naming two different channels has not chosen one.
  const found = new Set();
  for (const alt of String(clause).split(/\s+or\s+|\s*\/\s*/)) {
    const a = alt.trim();
    for (const d of CHANNEL_DECLARATIONS) {
      if (d.re.test(a)) found.add(d.channel);
    }
  }
  return found;
}

/**
 * @returns {{channel: string, ambiguous: boolean}}
 */
function declaredChannel(channelText, heading) {
  // The `**Channel:**` paragraph WINS over the heading, and is read first.
  // Several files carry a heading written before the channel was pinned down
  // ("first touch (X DM or LinkedIn connection note)") and a paragraph added
  // later that resolves it ("RESOLVED 2026-08-05. X DM to @quintendf"). The
  // resolution is the answer; the heading is history.
  const headingClauses = [];
  for (const m of String(heading || "").matchAll(/\(([^)]*)\)/g)) {
    headingClauses.push(...clauses(m[1]));
  }

  for (const group of [clauses(channelText), headingClauses]) {
    for (const clause of group) {
      if (NEGATED_CLAUSE.test(clause)) continue;
      const found = channelsInClause(clause);
      if (found.size === 1) return { channel: [...found][0], ambiguous: false };
      if (found.size > 1) {
        // "X DM or LinkedIn connection note" — two doors, neither chosen. Taking
        // the first is exactly the guess this function exists to stop: the queue
        // line routes on `channel`, so a guessed value is a wrong-channel send.
        return { channel: "unspecified", ambiguous: true };
      }
    }
  }
  return { channel: "unspecified", ambiguous: false };
}

/**
 * Every `## Draft` block in a contact file. EACH HEADING IS ONE DRAFT — headings
 * are counted literally, which is the whole point (see doctrine 1 up top). The
 * "## Why no draft this pass" sections that several files carry are deliberately
 * NOT matched: staging notes are not drafts, and counting them would inflate the
 * queue with messages that were consciously not written.
 *
 * `grounding` ({ name, firm, seat, role }) is optional and only affects
 * `draft.quality`: without it the person-specific check runs on the evidence
 * facts alone, which is strictly harsher, so omitting it can never make a draft
 * queueable that would otherwise be blocked. `parseContact` always passes it.
 */
export function parseDrafts(sections, grounding = {}) {
  const drafts = [];
  for (const s of sections) {
    if (!/^Draft\b/i.test(s.title)) continue;
    const text = s.lines.join("\n");

    // The **Channel:** paragraph — it can run several lines (the Droussiotis
    // file spends three explaining that the address must come from the campus
    // directory rather than be guessed), so take the whole paragraph.
    let channelText = "";
    const chLines = [];
    let inCh = false;
    // `**Channel:**` is the canonical marker; `**Channel — …**` also occurs
    // (chris-droussiotis.md) and was previously not captured at all, so that
    // file's channel came entirely from its heading.
    // The closing `**` is optional and consumed when present: `**Channel:** X`
    // closes the bold before the value, while `**Channel — X**` carries it
    // inside. Leaving a stray `**` on the front of the value silently defeated
    // the anchored channel match, which is how every alumni draft read
    // `unspecified` on the first run of this parser.
    const CHANNEL_MARKER = /^\*\*Channel\s*(?::|—|–|-)\s*(?:\*\*)?\s*/;
    for (const line of s.lines) {
      if (CHANNEL_MARKER.test(line.trim())) {
        inCh = true;
        chLines.push(line.trim().replace(CHANNEL_MARKER, ""));
        continue;
      }
      if (inCh) {
        if (!line.trim()) break;
        chLines.push(line.trim());
      }
    }
    channelText = stripInlineMd(chLines.join(" "));

    const channelDecl = declaredChannel(channelText, s.title);

    const subjMatch = /^\*\*Subject:\*\*\s*(.+)$/m.exec(text);
    const subject = subjMatch ? stripInlineMd(subjMatch[1]) : "";

    // Parsed BEFORE the blockquote selection because the selection uses them:
    // a draft that states its own length has told us which quote is the message.
    const statedMatch = /\*\*(\d+)\s+characters\*\*|\b(\d+)\s+characters\b/.exec(text);
    const statedChars = statedMatch ? Number(statedMatch[1] || statedMatch[2]) : null;
    const limitMatch = /limit\s+(\d+)/i.exec(text);
    const limit = limitMatch ? Number(limitMatch[1]) : null;

    /**
     * WHICH BLOCKQUOTE IS THE MESSAGE.
     *
     * This used to take the FIRST contiguous blockquote run in the section, on
     * the assumption that a draft section holds exactly one quote. That stopped
     * being true: `chris-droussiotis.md` now opens with a quoted editorial note
     * ("**REWRITTEN 2026-07-31.** The original draft is preserved below…") and a
     * quoted channel instruction, and archives the superseded draft as a third
     * quote further down. Taking the first run meant the parsed "message" was an
     * editorial note — which is the text the card would have shown Kenneth and
     * the text `appendDraftQueue` would have written to the outbound queue.
     *
     * The rule now, in order:
     *   1. Exactly one run in the section — that is the message, unambiguously.
     *   2. Several runs and a `**Subject:**` line — the message is the first run
     *      that begins AFTER the subject. That is the email shape and it is
     *      unambiguous.
     *   3. Several runs, no subject line, but the section STATES the message's
     *      length ("**297 characters** (limit 300)") — the message is the one
     *      run that matches that count. This is not a guess: the file measured
     *      the string it intends to send and wrote the number down.
     *   4. Several runs, no subject and no stated count, but a channel limit —
     *      the message is the one run that could actually be sent under it.
     *   5. Otherwise AMBIGUOUS. Take the longest run so the board still has
     *      something to show, and flag it: an ambiguous draft is blocked from
     *      queueing by the quality gate. Guessing which of three quotes becomes
     *      an outbound message in Kenneth's name is exactly the guess this
     *      module is not allowed to make.
     *
     * WHY RULES 3 AND 4 EXIST. The fallback used to be "take the longest", and
     * on the CRM's dominant channel that was reliably backwards. A LinkedIn note
     * has no `**Subject:**` to anchor on and is capped at 300 characters, while
     * the operator annotations these files carry above the message (a retirement
     * notice, a corrected character count, the diff against a superseded
     * variant) run to four figures. So "longest" picked the annotation every
     * time: 8 of the CRM's 100 drafts rendered an editorial note where the
     * message should be, `vina-reddy.md` worst of all at 1197 parsed characters
     * against a stated 297. All 8 were LinkedIn, all 8 stated their own count,
     * and all 8 were blocked from the queue as "unresearched" — the board was
     * calling its most send-ready drafts unresearched because it was reading the
     * wrong paragraph. Note also that the message is the FIRST run in some files
     * (`dickson-pau.md`, `justin-schack.md`) and the LAST in others
     * (`vina-reddy.md`, `leah-traub.md`), so no positional rule can work here.
     * Only the count can.
     */
    const runs = [];
    let cur = null;
    s.lines.forEach((line, i) => {
      if (/^\s*>/.test(line)) {
        if (!cur) {
          cur = { start: i, lines: [] };
          runs.push(cur);
        }
        cur.lines.push(line.trim());
        return;
      }
      if (cur && line.trim() === "") {
        // A blank line may be interior to a quote — hold it as a paragraph
        // break and let the next line decide whether the run continues.
        cur.lines.push(">");
        return;
      }
      cur = null;
    });
    // Trim trailing paragraph-break placeholders left by the blank-line rule.
    for (const r of runs) {
      while (r.lines.length && r.lines[r.lines.length - 1] === ">") r.lines.pop();
    }
    const realRuns = runs.filter((r) => r.lines.length > 0);

    let chosen = null;
    let bodyAmbiguous = false;
    if (realRuns.length === 1) {
      chosen = realRuns[0];
    } else if (realRuns.length > 1) {
      const subjLine = s.lines.findIndex((l) => /^\*\*Subject:\*\*/.test(l.trim()));
      chosen = subjLine >= 0 ? realRuns.find((r) => r.start > subjLine) ?? null : null;

      // Rule 3 — the stated count names the message. Matched against the SAME
      // unwrapping the body goes through, so the number compared is the number
      // the board will display.
      if (!chosen && statedChars !== null) {
        const hits = realRuns.filter(
          (r) => Math.abs(unwrapQuote(r.lines).length - statedChars) <= STATED_COUNT_TOLERANCE,
        );
        // Exactly one, or it has not disambiguated anything. Two runs that both
        // match a stated count is a file that states one number for two
        // messages, which is ambiguous in the file, not just to the parser.
        if (hits.length === 1) chosen = hits[0];
      }

      // Rule 4 — no stated count, but only one run could be sent at all.
      if (!chosen && limit !== null) {
        const fits = realRuns.filter((r) => unwrapQuote(r.lines).length <= limit);
        if (fits.length === 1) chosen = fits[0];
      }

      if (!chosen) {
        bodyAmbiguous = true;
        chosen = realRuns.reduce((a, b) => (b.lines.join("").length > a.lines.join("").length ? b : a));
      }
    }
    const body = chosen ? unwrapQuote(chosen.lines) : "";

    const draft = {
      index: drafts.length,
      label: s.title,
      channel: channelDecl.channel,
      /** The declaration named several channels and chose none. */
      channelAmbiguous: channelDecl.ambiguous,
      channelNote: channelText,
      subject,
      body,
      chars: body.length,
      statedChars,
      limit,
      sendDate: firstDate(s.title),
      /** This variant is superseded and kept only for the diff. */
      retired: RETIREMENT_MARKER.test(s.title),
      /** Several candidate blockquotes and no subject line to disambiguate. */
      bodyAmbiguous,
      quoteRuns: realRuns.length,
      evidence: parseEvidence(s.lines),
      quality: null,
    };
    // Quality is computed here, once, so the board and the API can never
    // disagree about whether a draft is queueable — the same failure mode
    // `canApprove` is centralized to avoid.
    draft.quality = assessDraftQuality(draft, grounding);
    drafts.push(draft);
  }
  return drafts;
}

// ── contacts ──────────────────────────────────────────────────────────────

/** The five fields of the CRM README verification gate, in README order. */
const GATE_FIELDS = [
  ["fullName", /^full name$/i],
  ["firm", /^current firm$/i],
  ["seat", /^current seat$/i],
  ["whyThem", /^why.?them$/i],
  ["sourceUrl", /^source url$/i],
];

/** A cell containing only punctuation/whitespace: "-", "—", "???", "_". */
const PLACEHOLDER_SYMBOL = /^[\s?\-–—_.]*$/;
/**
 * Short placeholders matched ONLY as the whole cell. These are too short to be
 * safe as prefixes: `n\/?a\b` also matches the real firm name "NA Partners LLC".
 */
const PLACEHOLDER_EXACT = /^(?:n\/?a|na|nil|null|unk)$/i;
/**
 * Distinctive placeholder words that may be followed by an explanation, e.g.
 * "UNCONFIRMED - needs verification" or "unknown (not published)". The `\b`
 * keeps real values safe: "Nonesuch Capital" does not match `none\b`,
 * "Pendleton Advisors" does not match `pending\b`, and "Not-For-Profit Trust Co"
 * does not match `not\s+found` (hyphen, not whitespace).
 */
const PLACEHOLDER_PREFIX =
  /^(?:tbd|tbc|tba|unknown|unconfirmed|unverified|pending|none|not\s+(?:found|published|available|confirmed|stated|listed))\b/i;

/**
 * A gate field is UNRESOLVED when it is blank, punctuation-only, or opens with a
 * placeholder word.
 *
 * CRM-SPEC constraint 5 gates on an *unresolved* identity, not an *absent* one.
 * Checking only for a blank cell enforces "field present", which is narrower:
 * a contact extro could not verify and honestly annotated `Current firm: TBD` is
 * exactly the population the gate exists for, and it was fully approvable.
 */
function isUnresolvedGateValue(v) {
  const t = String(v ?? "").trim();
  if (!t) return true;
  return PLACEHOLDER_SYMBOL.test(t) || PLACEHOLDER_EXACT.test(t) || PLACEHOLDER_PREFIX.test(t);
}

/**
 * Which of the five gate keys are unresolved on a gate object. Exported so the
 * fund lane runs the SAME identity check as the contacts lane rather than a
 * second copy that can drift from it.
 */
export function unresolvedGateFields(gate) {
  return GATE_FIELDS.filter(([key]) => isUnresolvedGateValue((gate || {})[key])).map(([key]) => key);
}

/**
 * Why this contact is hard-blocked, or "" when it is not.
 *
 * POSITIVE-ASSERTION GATING. The previous version read one optional,
 * loosely-typed frontmatter key (`typeof blocked_by === "string"`), so
 * `blocked_by: true`, a bare `blocked_by:` (which the frontmatter parser coerces
 * to `[]`), and a block stated only in a `## HARD RULE` prose section all
 * yielded "not blocked" — the gate failed OPEN in three ordinary shapes.
 *
 * This is the control that stops Joseph Brecher's draft from queueing while the
 * Emily Wood thread is live — one door per house, into the same live Auctus
 * account. His file happens to state the rule twice, so the live case was safe;
 * the next contact extro blocks may only get one of the two, and an agent
 * writing `blocked_by: true` to mean "blocked" is completely ordinary. A control
 * that depends on one optional key a non-deterministic writer has to remember is
 * not a control, so any truthy value blocks and the prose is an independent
 * signal.
 *
 * Prose matching is on the SECTION TITLE only. Bodies routinely carry sentences
 * like "do not send a third unprompted message" (a follow-up rule, not a block),
 * so matching bodies would block nearly every contact.
 */
function blockReason(data, sections) {
  const raw = data.blocked_by;
  if (typeof raw === "string") {
    // An explicit empty string is the writer clearing the flag, matching the
    // `first_touch: ""` convention these files already use for "not yet".
    const t = raw.trim();
    if (t) return t;
  } else if (raw === true) {
    return "blocked_by: true";
  } else if (Array.isArray(raw)) {
    // A bare `blocked_by:` parses to []. Ambiguous, so it blocks — fail closed.
    return raw.length ? `blocked_by: ${raw.join(", ")}` : "blocked_by: (no value given)";
  } else if (raw !== undefined && raw !== false && raw !== null) {
    return `blocked_by: ${String(raw)}`;
  }

  // A `## Draft …` heading governs ITS OWN draft and cannot block the contact.
  // A retirement notice on a superseded variant is not a statement about the
  // person, and reading it as one blocked two contacts who each had a live,
  // send-ready draft underneath (see RETIREMENT_MARKER). Retired drafts are
  // still refused at the draft level by `assessDraftQuality`, so nothing that
  // was blocked before can now be queued — the block just lands on the right
  // object. Contact-level rules live in a non-Draft section, which is where the
  // CRM README already puts them.
  const proseRule = sections.find(
    (s) => !/^Draft\b/i.test(s.title) && /hard rule|do not (contact|send|touch)/i.test(s.title),
  );
  return proseRule ? `hard rule stated in prose: ${proseRule.title}` : "";
}

/**
 * Parse one `contacts/<slug>.md` into the read model.
 *
 * `canApprove` is the security-relevant output and is computed here, once, so
 * the UI and the API cannot disagree about it. It is false when any of the five
 * gate fields is missing, blank, or holds a placeholder like "TBD" (CRM-SPEC
 * hard constraint 5 — an UNRESOLVED gate field means an unconfirmed identity),
 * or when the file asserts a hard block in frontmatter or in prose (see
 * `blockReason`). Both halves fail closed.
 */
export function parseContact(slug, text) {
  const { data, body } = parseFrontmatter(text);
  const sections = parseSections(body);

  const gate = { fullName: "", firm: "", seat: "", whyThem: "", sourceUrl: "" };
  // Prefix match, not exact. `aliyah-sahqani.md` titles the section "Gate fields
  // — all five PASS. This contact is gated on channel, not on verification.",
  // and an exact `/^gate fields$/` missed the whole table: all five values read
  // blank, so a fully-verified contact was reported as an unconfirmed identity.
  // Fail-closed in the safe direction, but wrong — and it is the same lesson the
  // 2026-07-29 audit wrote up as P1-1: a control that depends on a
  // non-deterministic writer hitting one exact string is not a control.
  const gateSection = sections.find((s) => /^gate fields\b/i.test(s.title));
  if (gateSection) {
    for (const line of gateSection.lines) {
      if (!line.trim().startsWith("|") || isSeparatorRow(line)) continue;
      const cells = tableCells(line);
      if (cells.length < 2) continue;
      const field = stripInlineMd(cells[0]);
      const value = stripInlineMd(cells.slice(1).join(" | "));
      for (const [key, re] of GATE_FIELDS) {
        if (re.test(field)) gate[key] = value;
      }
    }
  }
  // "Present" is not "resolved" — a cell the agent filled with a placeholder is
  // an unconfirmed identity, which is exactly what the gate is for.
  const gateMissing = unresolvedGateFields(gate);
  const blockedBy = blockReason(data, sections);

  const touchpoints = [];
  const tpSection = sections.find((s) => /^touchpoints$/i.test(s.title));
  if (tpSection) {
    for (const line of tpSection.lines) {
      const m = /^-\s+(.*)$/.exec(line.trim());
      if (!m) continue;
      touchpoints.push({ date: firstDate(m[1]), text: stripInlineMd(m[1]) });
    }
  }

  const lane = typeof data.network === "string" ? data.network : "";
  const name = String(data.name || gate.fullName || slug);
  const role = String(data.role || "");
  const firm = String(data.firm || gate.firm || "");
  // What a hyper-personalized message is expected to actually reference. Passed
  // into the draft-quality check so "names nothing about this person" is asked
  // against this contact, not against a generic vocabulary.
  const grounding = { name, firm: `${firm} ${gate.firm}`, seat: gate.seat, role };

  return {
    slug,
    name,
    lane,
    role,
    firm,
    howMet: String(data.how_met || ""),
    status: String(data.status || ""),
    sourced: String(data.sourced || ""),
    firstTouch: String(data.first_touch || ""),
    plannedFirstTouch: String(data.planned_first_touch || ""),
    lastTouch: String(data.last_touch || ""),
    nextTouch: String(data.next_touch || ""),
    priority: String(data.priority || ""),
    pirateOverlap: data.pirate_overlap === true,
    blockedBy,
    sourceUrls: Array.isArray(data.source_urls) ? data.source_urls.map(String) : [],
    gate,
    gateMissing,
    gateComplete: gateMissing.length === 0,
    canApprove: gateMissing.length === 0 && !blockedBy,
    drafts: parseDrafts(sections, grounding),
    touchpoints,
    cadence: cadenceFor(lane),
    prose: {
      whyMatters: sectionText(sections, /^why this person matters$/i),
      cadence: sectionText(sections, /^cadence$/i),
      followUp: sectionText(sections, /^follow-up trigger$/i),
      notes: sectionText(sections, /^notes$/i),
      staging: sectionText(sections, /^why no draft this pass/i),
      overlap: sectionText(sections, /pirate overlap/i),
      hardRule: sectionText(sections, /hard rule/i),
    },
  };
}

/**
 * Due-now / gone-quiet state for one contact, as of `today`.
 *
 * Two independent triggers, per CRM-SPEC panel 1:
 *   - `scheduled` — next_touch (or planned_first_touch) is today or past.
 *   - `quiet`     — no touch has EVER been logged and the contact has sat
 *                   longer than its lane's cadence ceiling.
 * A hard-blocked contact is reported but never marked due: firing it would
 * break the rule in its own file.
 */
export function dueState(contact, today) {
  const target = contact.nextTouch || contact.plannedFirstTouch || "";
  const daysToTarget = daysBetween(today, target);
  const scheduled = Boolean(target) && daysToTarget !== null && daysToTarget <= 0;

  const anchor = contact.lastTouch || contact.firstTouch || contact.sourced || "";
  const ageDays = daysBetween(anchor, today);
  const ceiling = contact.cadence.maxDays;
  const untouched = !contact.lastTouch && !contact.firstTouch;
  // A null ceiling means the lane has no elapsed-time cadence at all (`work`,
  // `personal`). Those contacts can never go "quiet" — only an explicit date
  // Kenneth set himself can make them due.
  const quiet = ceiling !== null && untouched && ageDays !== null && ageDays > ceiling;

  return {
    target,
    daysToTarget,
    ageDays,
    ceiling,
    untouched,
    scheduled,
    quiet,
    overdueDays: scheduled && daysToTarget !== null ? -daysToTarget : 0,
    due: (scheduled || quiet) && !contact.blockedBy,
  };
}

// ── alumni (pirate) ───────────────────────────────────────────────────────

/** Verified rows from `alumni/pipeline.md` — the table under `## Pipeline`. */
export function parseAlumniPipeline(text) {
  const table = parseTables(text).find(
    (t) => /name/i.test(t.header[0] || "") && t.header.some((h) => /shu tie/i.test(h)),
  );
  if (!table) return [];
  return table.rows
    .filter((cells) => cells.length >= 5 && cells[0])
    .map((cells) => ({
      name: stripInlineMd(cells[0]),
      firm: stripInlineMd(cells[1]),
      seat: stripInlineMd(cells[2]),
      shuTie: stripInlineMd(cells[3]),
      status: stripInlineMd(cells[4]).toLowerCase(),
      lastTouch: stripInlineMd(cells[5] || ""),
      nextTouch: stripInlineMd(cells[6] || ""),
      source: stripInlineMd(cells[7] || ""),
      // Mirrors the network-outreach gate: a row counts as a verified person
      // only when all five gate cells are non-empty.
      verified: cells.slice(0, 5).every((c) => Boolean(c)),
    }));
}

/**
 * Normalized name key. Lowercase, parentheticals and class years dropped,
 * punctuation stripped. Used to join a `## Draft` heading to a pipeline row.
 */
export function alumniNameKey(s) {
  return String(s || "")
    .toLowerCase()
    .replace(/\([^)]*\)/g, " ")
    .replace(/['’]\d{2}\b/g, " ")
    .replace(/[^a-z\s]/g, " ")
    .replace(/\s+/g, " ")
    .trim();
}

/** Initials and one-letter middle names carry no matching weight. */
function nameTokens(s) {
  return alumniNameKey(s)
    .split(" ")
    .filter((t) => t.length > 1);
}

/**
 * Join a `## Draft — <Name>, <Firm> — <ask>` heading to a pipeline row.
 *
 * The heading is prose, so the match is on NAME TOKENS. FIRST AND LAST must both
 * appear in the heading; middle names and initials are scored but not required,
 * because the two sides spell them differently — the table carries "Kevin Thomas
 * Grier" and the heading says "Kevin Grier". Requiring every token dropped that
 * match and left a real, verified invitee looking unidentified.
 *
 * Ties are resolved by how many tokens matched, then by name length. **An
 * unbroken tie between two DIFFERENT people returns null**, not a coin flip:
 * this join decides who a fund invitation is addressed to, and guessing between
 * two alumni is worse than refusing.
 *
 * A draft that matches NO row is the important case and is returned with
 * `row: null`. It is never dropped and never guessed at — a `## Draft` heading
 * naming someone who is not in the verified pipeline is a message with no
 * confirmed recipient, and the gate refuses it.
 */
function matchAlumniRow(heading, rows) {
  const hay = ` ${alumniNameKey(heading)} `;
  const has = (t) => hay.includes(` ${t} `);
  let best = null;
  let bestScore = -1;
  let tied = false;
  for (const row of rows) {
    const toks = nameTokens(row.name);
    if (toks.length < 2) continue; // a single-token name is too weak to match on
    const first = toks[0];
    const last = toks[toks.length - 1];
    if (!has(first) || !has(last)) continue;
    const score = toks.filter(has).length * 100 + alumniNameKey(row.name).length;
    if (score > bestScore) {
      best = row;
      bestScore = score;
      tied = false;
    } else if (score === bestScore && best && alumniNameKey(best.name) !== alumniNameKey(row.name)) {
      tied = true;
    }
  }
  return tied ? null : best;
}

/**
 * Every `## Draft` block in `alumni/pipeline.md`, joined to its pipeline row.
 *
 * WHY THIS EXISTS (added 2026-08-10): `parseDrafts` ran only inside
 * `parseContact` over `contacts/*.md`, so pirate's drafts carried no `quality`
 * object and `recordDecision` enforced nothing on them. The board presented both
 * desks as governed by one contract while the fail-closed guarantee covered only
 * half of it — and pirate was compensating by running the exported gate
 * functions over this file itself, which puts enforcement in an agent's
 * discretion, precisely the shape the gate exists to remove.
 *
 * `pipeline.md` uses the same draft shape as a contact file (`## Draft — …`,
 * `**Channel:**`, `**Evidence:**`, a blockquote), so the same parser runs over
 * it. What differs is identity: there is no frontmatter and no per-person file,
 * so the recipient comes from the `## Pipeline` table and a draft that cannot be
 * joined to a verified row is not approvable.
 */
export function parseAlumniDrafts(text, rows = []) {
  const sections = parseSections(clean(text));
  const out = [];
  for (const s of sections) {
    if (!/^Draft\b/i.test(s.title)) continue;
    const row = matchAlumniRow(s.title, rows);
    const grounding = {
      lane: "fund",
      name: row ? row.name : "",
      firm: row ? row.firm : "",
      seat: row ? row.seat : "",
      role: row ? row.seat : "",
    };
    const [draft] = parseDrafts([s], grounding);
    if (!draft) continue;
    out.push({ ...draft, index: out.length, row });
  }
  return out;
}

/**
 * Blocked rows from `alumni/unverified.md`. Selected by HEADER, not position —
 * that file carries a second table ("Verified identity, out of scope") whose
 * rows are exclusions, not leads, and must never be counted as blocked names.
 */
export function parseAlumniUnverified(text) {
  const table = parseTables(text).find((t) => t.header.some((h) => /what.?s known/i.test(h)));
  if (!table) return [];
  return table.rows
    .filter((cells) => cells.length >= 3 && cells[0])
    .map((cells) => ({
      name: stripInlineMd(cells[0]),
      known: stripInlineMd(cells[1]),
      missing: stripInlineMd(cells[2]),
      source: stripInlineMd(cells[3] || ""),
    }));
}

/**
 * The event roster from `alumni/events.md`.
 *
 * Scoped to the `## Events` section on purpose: the same file records "Calendar
 * anchors" (the O'Brien Colloquium, the mentorship program) as `###` headings
 * too, and those are other people's events. Counting them would manufacture a
 * roster that does not exist — and the emptiness is the binding constraint the
 * spec says to state plainly, not hide.
 */
export function parseEvents(text) {
  const sections = parseSections(clean(text));
  const evSection = sections.find((s) => /^events$/i.test(s.title));
  const events = [];
  if (evSection) {
    for (const line of evSection.lines) {
      const m = /^###\s+(.*)$/.exec(line);
      if (m) events.push({ title: stripInlineMd(m[1]), date: firstDate(m[1]) });
    }
  }
  // The file states exactly what it needs to become non-empty; surface those
  // asks in the file's own words rather than paraphrasing them into a generic
  // empty state. Numbered items are hard-wrapped, so indented continuation lines
  // are folded back into their item — otherwise the panel shows half a sentence.
  const needs = [];
  if (evSection) {
    let cur = null;
    for (const raw of evSection.lines) {
      const item = /^\d+[.)]\s+(.*)$/.exec(raw.trim());
      if (item) {
        if (cur) needs.push(cur);
        cur = item[1];
        continue;
      }
      if (cur === null) continue;
      if (!raw.trim()) {
        needs.push(cur);
        cur = null;
        continue;
      }
      // Indented text continues the current item; a flush-left line ends the list.
      if (/^\s{2,}\S/.test(raw)) cur += ` ${raw.trim()}`;
      else {
        needs.push(cur);
        cur = null;
      }
    }
    if (cur) needs.push(cur);
  }
  return { events, needs: needs.map(stripInlineMd).filter(Boolean) };
}

// ── run state (extro / pirate) ────────────────────────────────────────────

/**
 * Parse a lane's `state.md` run log.
 *
 * `draftsToday` deliberately reproduces the counting in
 * `bin/loops/gates/network-outreach.ps1`: for every `<!-- draft-count: N -->`
 * marker, walk back to the nearest preceding run-log line and take N only when
 * that line's date is today. Matching the gate exactly is the point — the panel
 * has to show the number the gate will see, not a prettier one.
 */
export function parseRunState(text, today) {
  const lines = clean(text).split("\n");
  const RUN = /^-\s+\**(\d{4}-\d{2}-\d{2})/;

  let draftsToday = 0;
  const markers = [];
  for (let i = 0; i < lines.length; i++) {
    const m = /<!--\s*draft-count:\s*(\d+)\s*-->/.exec(lines[i]);
    if (!m) continue;
    const n = Number(m[1]);
    let date = "";
    for (let j = i; j >= 0; j--) {
      const d = RUN.exec(lines[j]);
      if (d) {
        date = d[1];
        break;
      }
    }
    markers.push({ date, count: n });
    if (date === today) draftsToday += n;
  }

  // Newest structured run line: "- <date> <time> | sourced N / drafted M | slug: x"
  //
  // The span between the sourced count and `/ drafted` is deliberately loose.
  // pirate's 2026-08-10 line reads "sourced 3 verified + 6 unverified + 4
  // exclusions / drafted 2", and a strict `sourced (\d+) / drafted` skipped it
  // — so `lastRun` reported 2026-08-06 while the lane had in fact run that
  // morning. That is the one number on this board whose whole job is to tell
  // Kenneth the rest of the board is stale, silently reporting the opposite.
  // The FIRST integer after `sourced` is the count, which is what the line's own
  // wording means by it; the qualifiers are prose.
  let lastRun = null;
  for (const line of lines) {
    const m =
      /^-\s+\**(\d{4}-\d{2}-\d{2})\**\s*(\d{2}:\d{2})?\s*\|\s*sourced\s+(\d+)\b[^/\n]*\/\s*drafted\s+(\d+)(?:\s*\|\s*slug:\s*(\S+))?/.exec(
        line.trim(),
      );
    if (m) {
      lastRun = {
        date: m[1],
        time: m[2] || "",
        sourced: Number(m[3]),
        drafted: Number(m[4]),
        slug: m[5] || "",
      };
    }
  }

  // Any dated log line, so a lane that ran but wrote prose still reports a date.
  let lastEntryDate = "";
  for (const line of lines) {
    const d = RUN.exec(line.trim());
    if (d) lastEntryDate = d[1];
  }

  return {
    lastRun,
    lastEntryDate,
    draftsToday,
    reportedDraftCount: markers.length ? markers[markers.length - 1].count : null,
    markers,
  };
}

/**
 * The `goals/network-outreach.md` gate, recomputed from artifacts.
 *
 * Deliberately NOT read from the agents' self-report: `people` is contact files
 * plus fully-populated pipeline rows, `draftsToday` is the summed markers dated
 * today. Note the shipped gate script counts `contacts/*.md` with a bare glob,
 * so it includes `README.md` and reads one person high; this counts the index
 * out, which is why the panel can legitimately show 18 where the script says 19.
 */
export function goalGate(contactCount, verifiedAlumniCount, draftsToday, minPeople = 20, minDrafts = 2) {
  const people = contactCount + verifiedAlumniCount;
  return {
    people,
    contacts: contactCount,
    alumni: verifiedAlumniCount,
    minPeople,
    draftsToday,
    minDrafts,
    peopleOk: people >= minPeople,
    draftsOk: draftsToday >= minDrafts,
    pass: people >= minPeople && draftsToday >= minDrafts,
  };
}

/** Contact-file slug from a filename. `README.md` is the index, never a contact. */
export function slugFromFilename(filename) {
  const base = String(filename).replace(/\.md$/i, "");
  if (/^readme$/i.test(base)) return null;
  return base.toLowerCase();
}

/** A slug the write path will accept: lowercase, hyphenated, no traversal. */
export function isSafeSlug(slug) {
  return typeof slug === "string" && /^[a-z0-9][a-z0-9-]{0,79}$/.test(slug);
}

/**
 * The `decisions.json` key: `"<slug>:<draft_index>"`.
 *
 * Keyed per DRAFT, not per contact. Emily Wood carries two drafts — a first
 * touch and a post-accept DM — and a contact-keyed store could only hold one
 * verdict for her, so approving the second would erase the record of the first.
 * The index therefore lives in the key.
 *
 * It deliberately does NOT also live in the value. Two copies of the same fact
 * can disagree — a record keyed `wood:0` whose body claims `draft_index: 1` has
 * no correct interpretation — so the key is the single source of truth and
 * consumers split on the last colon.
 */
export function decisionKey(slug, draftIndex) {
  return `${slug}:${draftIndex}`;
}

/** Inverse of `decisionKey`. Returns null for anything malformed — used to drop
 *  junk keys on read rather than letting them reach the UI. */
export function parseDecisionKey(key) {
  if (typeof key !== "string") return null;
  const at = key.lastIndexOf(":");
  if (at <= 0 || at === key.length - 1) return null;
  const slug = key.slice(0, at);
  const raw = key.slice(at + 1);
  if (!isSafeSlug(slug)) return null;
  if (!/^\d{1,2}$/.test(raw)) return null;
  return { slug, draftIndex: Number(raw) };
}
