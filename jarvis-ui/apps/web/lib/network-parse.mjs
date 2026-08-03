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

/** Classify a channel from its stated text, then its heading. Never guesses. */
function classifyChannel(channelText, heading) {
  const hay = `${channelText} ${heading}`.toLowerCase();
  if (/\bemail\b|\bsubject\b/.test(hay)) return "email";
  if (/linkedin/.test(hay)) return "linkedin";
  if (/\bx dm\b|\btwitter\b/.test(hay)) return "x";
  if (/\bdm\b/.test(hay)) return "dm";
  return "unspecified";
}

/**
 * Every `## Draft` block in a contact file. EACH HEADING IS ONE DRAFT — headings
 * are counted literally, which is the whole point (see doctrine 1 up top). The
 * "## Why no draft this pass" sections that several files carry are deliberately
 * NOT matched: staging notes are not drafts, and counting them would inflate the
 * queue with messages that were consciously not written.
 */
export function parseDrafts(sections) {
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
    for (const line of s.lines) {
      if (/^\*\*Channel:\*\*/.test(line.trim())) {
        inCh = true;
        chLines.push(line.trim().replace(/^\*\*Channel:\*\*\s*/, ""));
        continue;
      }
      if (inCh) {
        if (!line.trim()) break;
        chLines.push(line.trim());
      }
    }
    channelText = stripInlineMd(chLines.join(" "));

    const subjMatch = /^\*\*Subject:\*\*\s*(.+)$/m.exec(text);
    const subject = subjMatch ? stripInlineMd(subjMatch[1]) : "";

    // First contiguous blockquote run = the message body. Later quotes in the
    // file (follow-up triggers) live in their own sections and never land here.
    const quote = [];
    let started = false;
    for (const line of s.lines) {
      const isQuote = /^\s*>/.test(line);
      if (isQuote) {
        started = true;
        quote.push(line.trim());
      } else if (started && line.trim() === "") {
        // A blank line may be interior to the quote; peek is handled by the
        // loop continuing — a following non-quote line ends it.
        quote.push(">");
      } else if (started) {
        break;
      }
    }
    const body = unwrapQuote(quote);

    const statedMatch = /\*\*(\d+)\s+characters\*\*|\b(\d+)\s+characters\b/.exec(text);
    const statedChars = statedMatch ? Number(statedMatch[1] || statedMatch[2]) : null;
    const limitMatch = /limit\s+(\d+)/i.exec(text);

    drafts.push({
      index: drafts.length,
      label: s.title,
      channel: classifyChannel(channelText, s.title),
      channelNote: channelText,
      subject,
      body,
      chars: body.length,
      statedChars,
      limit: limitMatch ? Number(limitMatch[1]) : null,
      sendDate: firstDate(s.title),
    });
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

  const proseRule = sections.find((s) => /hard rule|do not (contact|send|touch)/i.test(s.title));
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
  const gateSection = sections.find((s) => /^gate fields$/i.test(s.title));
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
  const gateMissing = GATE_FIELDS.filter(([key]) => isUnresolvedGateValue(gate[key])).map(
    ([key]) => key,
  );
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
  return {
    slug,
    name: String(data.name || gate.fullName || slug),
    lane,
    role: String(data.role || ""),
    firm: String(data.firm || gate.firm || ""),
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
    drafts: parseDrafts(sections),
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
  let lastRun = null;
  for (const line of lines) {
    const m =
      /^-\s+\**(\d{4}-\d{2}-\d{2})\**\s*(\d{2}:\d{2})?\s*\|\s*sourced\s+(\d+)\s*\/\s*drafted\s+(\d+)(?:\s*\|\s*slug:\s*(\S+))?/.exec(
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
