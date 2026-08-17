// @ts-check
/**
 * Pure read-model parsers for hunter's career board (`areas/career/`).
 *
 * Same shape and same doctrine as `network-parse.mjs`: zero fs, zero deps, every
 * function takes file TEXT and returns plain data, so the same code runs in the
 * server reader and under `node --test lib/career-parse.test.mjs`.
 *
 * WHY THIS LIVES BESIDE THE NETWORK PARSER AT ALL. hunter and extro are separate
 * agents with separate files, but they share one question: **who do I already
 * know at this employer?** hunter answers it every pass by grepping
 * `areas/network/contacts/` and writing the result into a role file's
 * `## Referral path` section — and until now that answer died in a markdown file
 * nobody opens. The `/network` board is where Kenneth looks at relationships, so
 * that is where hunter's read of them belongs.
 *
 * THREE DOCTRINES, carried over verbatim because they are the same failure modes:
 *
 *   1. NEVER TRUST THE AGENT'S OWN COUNT. `live_items: 5` in the apply-queue
 *      frontmatter is a claim; the number of parsed `## N — ` headings is the
 *      fact. Where they disagree the caller shows the parsed number and flags it.
 *
 *   2. NEVER INVENT A FIELD. ROLE-SPEC's five-field gate (employer, role,
 *      eligibility, dates, first-party source URL) is checked here. A role
 *      missing one renders with the hole visible, never filled in with a guess.
 *
 *   3. A BARRED CONTACT IS NOT A REFERRAL PATH. hunter records ecosystem-adjacent
 *      contacts specifically so a future pass does not "discover" them and burn
 *      the relationship — `aaron-price.md` (blocked_by), `joseph-sellitto.md`
 *      (hard-gated, explicitly *"not a resume, an internship request, or a
 *      referral ask"*), `david-silber.md` (employer-CLASS adjacency, not a
 *      referral). Surfacing those next to real paths without the bar would take
 *      a warning and render it as an opportunity, which is worse than not
 *      showing them at all. So the bar is parsed, and it travels with the name.
 */

import {
  daysBetween,
  parseFrontmatter,
  parseSections,
  stripInlineMd,
  stripUnicodeControls,
} from "./network-parse.mjs";

/** The six role lanes ROLE-SPEC defines, plus its catch-all. */
export const ROLE_LANES = /** @type {const} */ ([
  "ai",
  "pe-vc",
  "s-and-t",
  "sales",
  "corp-dev",
  "founder-edge",
  "fit-other",
]);

/**
 * Statuses that represent a role Kenneth could still act on.
 *
 * `unverified` is LIVE, deliberately. OpenAI Campus Leads sat at `unverified`
 * with a real deadline for three passes because Cloudflare 403'd every fetcher —
 * the gate correctly kept it out of the apply queue, but it was still the most
 * time-critical thing on the board. A board that showed only `open` would have
 * hidden it.
 */
export const LIVE_STATUSES = /** @type {const} */ (["open", "unverified"]);

/** ROLE-SPEC's packet-eligible bar. At or above this a role may enter the queue. */
export const PACKET_BAR = 70;

function clean(text) {
  const s = typeof text === "string" ? text : "";
  return stripUnicodeControls(s.charCodeAt(0) === 0xfeff ? s.slice(1) : s).replace(/\r\n?/g, "\n");
}

function str(v) {
  return typeof v === "string" ? v.trim() : "";
}

function list(v) {
  if (Array.isArray(v)) return v.map((x) => String(x).trim()).filter(Boolean);
  const s = str(v);
  return s ? [s] : [];
}

/**
 * Phrases that mean "this contact is NOT a path in".
 *
 * Every one is lifted from a real role file rather than imagined. `blocked_by`
 * is the CRM's own field name and appears inline in the prose; the rest are
 * hunter's standing vocabulary for a relationship it refuses to spend.
 *
 * This list is a REASON detector, not the safety mechanism. See `barredVerdict`
 * for why it cannot be the safety mechanism: on 2026-08-10 an earlier version of
 * this list was the only check, and it read BOTH live warnings on the board as
 * open referral paths — *"He is **not** an Optiver referral and must not be used
 * as one"* and *"She is not a recruiter and must not be treated as one"*. Both
 * are unmistakable to a human and neither matched `not a referral` or `do not
 * use`. Pattern lists lose that game; the default has to carry it.
 */
export const BAR_PATTERNS = [
  /\bbarred\b/i,
  /\bblocked_by\b/i,
  /\bhard-?gated\b/i,
  /\bnot an? [a-z' ]{0,24}\breferral\b/i,
  /\bnot an? (?:opportunity|path|recruiter|door)\b/i,
  /\bnot a resume\b/i,
  /\bmust not be (?:used|treated|routed|contacted|approached)\b/i,
  /\bdo not (?:use|contact|burn|route|approach|treat)\b/i,
  /\bburn (?:a|an|the|his|her|their)[a-z ]{0,24}relationship\b/i,
  /\bnone usable\b/i,
  /\bsame employer\s*\**\s*class\b/i,
  /employer[- ]class adjacency/i,
];

/**
 * Phrases that affirmatively describe a way IN.
 *
 * A referral path is a positive claim — someone will make an introduction, pass
 * a resume, vouch. Absent language like this, a name appearing in a
 * `## Referral path` section is context, not a door.
 */
export const PATH_PATTERNS = [
  /\bintro(?:duction|duce[sd]?|s)?\b/i,
  /\brefer(?:red|s|ring)?\s+(?:him|kenneth|us|me|to)\b/i,
  /\boffered to\b/i,
  /\bwilling to (?:intro|connect|forward|refer|pass|vouch)/i,
  /\bhappy to (?:intro|connect|forward|refer|pass|vouch)/i,
  /\bconnect (?:him|kenneth|us|me)\b/i,
  /\bforward (?:his|the|a|an)\b/i,
  /\bvouch(?:es|ed)? for\b/i,
  /\bwarm (?:intro|lead|door)\b/i,
  /\bthe ask\b/i,
];

/** True when a chunk of referral prose bars the contact named in it. */
export function isBarred(text) {
  const t = String(text || "");
  return BAR_PATTERNS.some((re) => re.test(t));
}

/** True when a chunk affirmatively describes a way in. */
export function hasPathSignal(text) {
  const t = String(text || "");
  return PATH_PATTERNS.some((re) => re.test(t));
}

/**
 * The section's own topic sentence saying no path exists.
 *
 * hunter opens a `## Referral path` section with its verdict — "**None in
 * CRM.**", "None usable.", "No referral path." — and only then lists the
 * near-misses it is recording so a future pass does not mistake them for doors.
 * That sentence is the section's meaning, and it governs every name below it.
 */
export function declaresNoPath(sectionText) {
  const t = String(sectionText || "");
  return (
    /^\s*\**\s*none\b/im.test(t) ||
    /\bnone (?:in crm|usable|available|found)\b/i.test(t) ||
    /\bno (?:referral|usable) path\b/i.test(t) ||
    /\bzero matches\b/i.test(t)
  );
}

/**
 * THE VERDICT, and it FAILS CLOSED.
 *
 * A mention is a path only when all three hold: the section does not declare
 * "none", the prose around the name affirmatively describes a way in, and
 * nothing in it bars the contact. Anything else is barred.
 *
 * The asymmetry is the whole argument. A path shown as barred costs Kenneth one
 * file open — the desk names the role, he reads hunter's actual sentence, he
 * proceeds. A bar shown as a path costs him a relationship: `joseph-sellitto` is
 * hard-gated until 2026-10-13 and explicitly *"not a resume, an internship
 * request, or a referral ask"*, `cheryl-glory` is a genuine alumni tie hunter
 * refused to spend on application logistics, `david-silber` is a market-maker
 * door being protected from an Optiver ask he has no standing to make. Those
 * three warnings were written for exactly one reader, and rendering any of them
 * as an opportunity would defeat the purpose of having written them.
 *
 * Every other gate on this board fails closed — the identity gate, the research
 * gate, the decisions store. This one does too.
 */
export function barredVerdict(chunk, sectionDeclaresNone) {
  if (isBarred(chunk)) return true;
  if (sectionDeclaresNone) return true;
  return !hasPathSignal(chunk);
}

/**
 * Pull contact references out of a `## Referral path` section.
 *
 * Two forms are recognised because hunter writes both: the full repo path
 * (`areas/network/contacts/aaron-price.md`) and the bare backticked filename
 * (`` `sari-azout.md` ``). The bare form is only accepted inside this section —
 * elsewhere in a role file `state.md` and `memory.md` are backticked the same
 * way and are not people.
 *
 * The verdict is computed per CHUNK — the bullet or paragraph the mention sits
 * in — so a section that bars one contact does not thereby bar another named two
 * paragraphs down. The one thing that IS section-wide is hunter's own "none"
 * declaration, because that is the section's topic sentence rather than a fact
 * about one person.
 */
export function parseReferralContacts(sectionText) {
  const text = clean(sectionText);
  if (!text.trim()) return [];
  const sectionDeclaresNone = declaresNoPath(text);

  // Split into bullets/paragraphs. A bullet runs until the next bullet or a
  // blank line, so a wrapped two-line bullet stays one chunk.
  /** @type {string[]} */
  const chunks = [];
  let cur = [];
  for (const line of text.split("\n")) {
    const startsBullet = /^\s*[-*]\s+/.test(line);
    const blank = line.trim() === "";
    if (startsBullet || blank) {
      if (cur.length) chunks.push(cur.join(" "));
      cur = blank ? [] : [line];
      continue;
    }
    cur.push(line);
  }
  if (cur.length) chunks.push(cur.join(" "));

  /** @type {Map<string, {slug: string, barred: boolean, note: string}>} */
  const found = new Map();
  const PATH = /areas\/network\/contacts\/([a-z0-9][a-z0-9-]{0,79})\.md/gi;
  const BARE = /`([a-z0-9][a-z0-9-]{0,79})\.md`/gi;

  for (const chunk of chunks) {
    /** @type {string[]} */
    const slugs = [];
    for (const m of chunk.matchAll(PATH)) slugs.push(m[1].toLowerCase());
    for (const m of chunk.matchAll(BARE)) slugs.push(m[1].toLowerCase());
    if (!slugs.length) continue;
    const barred = barredVerdict(chunk, sectionDeclaresNone);
    const note = stripInlineMd(chunk).slice(0, 400);
    for (const slug of slugs) {
      // A repo file that is not a person. `state.md`/`memory.md`/`compass.md`
      // are backticked in role prose exactly like a contact filename is.
      if (["state", "memory", "compass", "readme", "index"].includes(slug)) continue;
      const prior = found.get(slug);
      // A contact named twice in one section keeps the STRICTER verdict: if any
      // mention bars them, they are barred. Fail closed on a relationship.
      if (prior) {
        prior.barred = prior.barred || barred;
        continue;
      }
      found.set(slug, { slug, barred, note });
    }
  }
  return [...found.values()];
}

/**
 * Parse one `areas/career/roles/<slug>.md` into the board's row.
 *
 * `daysToClose` is computed against `today` rather than trusted from prose: the
 * apply queue writes "0 DAYS" into a heading and that string is correct only on
 * the day it was written.
 */
export function parseRole(slug, text, today) {
  const src = clean(text);
  const { data, body } = parseFrontmatter(src);
  const sections = parseSections(body);

  const referralSection = sections.find((s) => /^referral path/i.test(s.title));
  const referralText = referralSection ? referralSection.lines.join("\n").trim() : "";
  const referralContacts = parseReferralContacts(referralText);

  const closes = str(data.closes);
  const rolling = /^rolling$/i.test(closes);
  const closesDate = /^\d{4}-\d{2}-\d{2}$/.test(closes) ? closes : "";
  const scoreRaw = data.score;
  const score = Number.isFinite(Number(scoreRaw)) ? Number(scoreRaw) : null;
  const sourceUrls = list(data.source_urls);
  const status = str(data.status).toLowerCase();

  /**
   * ROLE-SPEC's five-field gate, re-checked here rather than assumed.
   *
   * hunter enforces it on the way in; this checks it on the way out, because a
   * role file is hand-editable and a board that renders an ungated role as
   * verified is making a claim its own spec says it cannot make. `eligibility`
   * counts as present when the file states it — including the explicit
   * `stated: none`, which IS the statement, not a hole.
   */
  const gateMissing = [];
  if (!str(data.employer)) gateMissing.push("employer");
  if (!str(data.role)) gateMissing.push("role title");
  if (!str(data.class_years)) gateMissing.push("eligibility");
  if (!closes && !str(data.opens)) gateMissing.push("dates");
  if (!sourceUrls.length) gateMissing.push("first-party source url");

  return {
    slug,
    employer: str(data.employer),
    role: str(data.role),
    lane: str(data.lane).toLowerCase(),
    status,
    term: str(data.term),
    classYears: str(data.class_years),
    eligible: str(data.eligible).toLowerCase(),
    location: str(data.location),
    opens: str(data.opens),
    closes,
    closesDate,
    rolling,
    dateConfidence: str(data.date_confidence).toLowerCase(),
    score,
    scoreNote: str(data.score_note),
    applyUrl: str(data.apply_url),
    sourceUrls,
    leadUrls: list(data.lead_urls),
    /** ROLE-SPEC's own pointer at the CRM. Empty on every role as of 2026-08-10. */
    crmLink: str(data.crm_link),
    packet: str(data.packet).toLowerCase(),
    sourced: str(data.sourced),
    applied: str(data.applied),
    revisit: str(data.revisit),
    referralText,
    referralContacts,
    /** hunter's literal verdict, so the board quotes it instead of inferring it. */
    referralNone: declaresNoPath(referralText),
    daysToClose: closesDate ? daysBetween(today, closesDate) : null,
    live: LIVE_STATUSES.includes(/** @type {any} */ (status)),
    gateMissing,
    gateComplete: gateMissing.length === 0,
  };
}

/**
 * hunter's run log (`areas/career/hunter/state.md`).
 *
 * NOT `parseRunState` from the network parser, and the difference is the point:
 * extro's marker is `<!-- draft-count: N -->` and its run line reads
 * `sourced N / drafted M`. hunter's are `<!-- packet-count: N -->` and
 * `sourced N / packets M / submitted K`. Running extro's regex over hunter's log
 * matches nothing, so `lastRun` would read null and the strip would report a
 * lane that runs daily as "never run". Worse, aliasing "packets" to "drafted"
 * would put a number under a word that means something else — a packet is a
 * ready-to-submit application, a draft is an unsent message.
 *
 * `submitted` is parsed and displayed precisely because it has been 0 on every
 * pass since 2026-08-01. That is the board's real finding and it should not be
 * possible to miss it.
 */
export function parseHunterRun(text, today) {
  const lines = clean(text).split("\n");
  const DATED = /^-\s+\**(\d{4}-\d{2}-\d{2})/;

  let packetsToday = 0;
  /** @type {{date: string, count: number}[]} */
  const markers = [];
  for (let i = 0; i < lines.length; i++) {
    const m = /<!--\s*packet-count:\s*(\d+)\s*-->/.exec(lines[i]);
    if (!m) continue;
    const n = Number(m[1]);
    let date = "";
    for (let j = i; j >= 0; j--) {
      const d = DATED.exec(lines[j]);
      if (d) {
        date = d[1];
        break;
      }
    }
    markers.push({ date, count: n });
    if (date === today) packetsToday += n;
  }

  let lastRun = null;
  for (const line of lines) {
    const m =
      /^-\s+\**(\d{4}-\d{2}-\d{2})\**\s*(\d{2}:\d{2})?\s*\|\s*sourced\s+(\d+)\b[^/\n]*\/\s*packets\s+(\d+)\b[^/\n]*(?:\/\s*submitted\s+(\d+))?(?:\s*\|\s*slug:\s*(\S+))?/.exec(
        line.trim(),
      );
    if (m) {
      lastRun = {
        date: m[1],
        time: m[2] || "",
        sourced: Number(m[3]),
        packets: Number(m[4]),
        submitted: m[5] === undefined ? null : Number(m[5]),
        slug: m[6] || "",
      };
    }
  }

  let lastEntryDate = "";
  for (const line of lines) {
    const d = DATED.exec(line.trim());
    if (d) lastEntryDate = d[1];
  }

  return {
    lastRun,
    lastEntryDate,
    packetsToday,
    reportedPacketCount: markers.length ? markers[markers.length - 1].count : null,
    ranToday: (lastRun?.date || lastEntryDate) === today,
  };
}

/**
 * `areas/career/apply-queue.md` — the five live items, from their own headings.
 *
 * Heading form: `## <emoji> <n> — <Employer> · <Role> · <clock>`. Only numbered
 * headings are items; the file's other `##` sections are the clock banner, the
 * manual-check callout and the housekeeping notes, and counting those would
 * inflate the queue past its own cap.
 *
 * The queue's PACKET BODIES are deliberately not parsed. They are ~600 lines of
 * paste-ready application text whose entire design goal is that Kenneth opens
 * ONE file to apply; mirroring them into a board pane would create a second copy
 * that drifts from the file the moment hunter rewrites it. The board links; the
 * file is read.
 */
export function parseApplyQueue(text, today) {
  const src = clean(text);
  const { data, body } = parseFrontmatter(src);

  /** @type {{n: number, employer: string, role: string, clock: string, closesDate: string, daysToClose: number|null, heading: string}[]} */
  const items = [];
  for (const line of body.split("\n")) {
    const h = /^##\s+(?:[^\w\s]+\s+)?(\d{1,2})\s+[—–-]\s+(.+)$/.exec(line);
    if (!h) continue;
    const heading = stripInlineMd(h[2]);
    const parts = heading.split("·").map((p) => p.trim());
    const closesDate = (/(\d{4}-\d{2}-\d{2})/.exec(heading) || [])[1] || "";
    items.push({
      n: Number(h[1]),
      employer: parts[0] || heading,
      role: parts[1] || "",
      clock: parts.slice(2).join(" · "),
      closesDate,
      daysToClose: closesDate ? daysBetween(today, closesDate) : null,
      heading,
    });
  }
  items.sort((a, b) => a.n - b.n);

  const reported = Number(data.live_items);
  const capRaw = Number(data.cap);
  const cap = Number.isFinite(capRaw) ? capRaw : 5;
  return {
    owner: str(data.owner),
    updated: str(data.updated),
    cap,
    items,
    reportedLiveItems: Number.isFinite(reported) ? reported : null,
    /** Parsed vs self-reported. Same doctrine as extro's draft count. */
    mismatch: Number.isFinite(reported) && reported !== items.length,
    /** The file's own cap, checked against what is actually in it. */
    overCap: items.length > cap,
  };
}

/**
 * Normalise an employer name into the substrings worth grepping contact prose
 * for.
 *
 * NEVER PRODUCES A SINGLE-WORD KEY FROM A MULTI-WORD NAME, and the constraint is
 * load-bearing rather than fussy. The first version took a "distinctive enough"
 * leading token — five characters or more — which turned **Scale AI** into
 * `scale`, and `scale` appears in ordinary networking prose ("hard to scale",
 * "at scale") in files that have nothing to do with the company. The failure is
 * asymmetric: a false positive tells Kenneth he has a door into an employer when
 * he does not, which is the one claim this whole pane exists to make correctly.
 * `Thrive Capital` → `thrive` and `Collide Capital` → `collide` fail the same
 * way. A missed bare "Quadrillion" costs a hint the UI already labels as a hint;
 * a phantom door costs a real decision.
 *
 * So: the full normalised name always, plus the suffix-stripped form only while
 * it still carries two or more words ("First Round Capital" → "first round").
 *
 * This is a coverage HINT either way. The role file's own `## Referral path`
 * line — written by an agent that read the whole contact file — remains the
 * authority on whether a path exists.
 */
const CORP_SUFFIX =
  /\b(inc|llc|ltd|lp|corp|corporation|company|co|group|partners|capital|ventures|labs|technologies|holdings)\b/g;

export function employerKeys(employer) {
  const full = stripInlineMd(String(employer || ""))
    .toLowerCase()
    .replace(/[^a-z0-9 &]+/g, " ")
    .replace(/\s+/g, " ")
    .trim();
  if (!full) return [];
  const keys = [full];
  const stripped = full.replace(CORP_SUFFIX, " ").replace(/\s+/g, " ").trim();
  if (stripped && stripped !== full && stripped.split(" ").length >= 2) keys.push(stripped);
  return keys;
}

/**
 * Which contacts, if any, mention an employer.
 *
 * `haystacks` is `{slug, name, text}` per contact file — the SAME input hunter
 * greps. Deriving it from parsed fields instead (firm, seat) would make the
 * board's answer differ from the brief's for the same question, and then neither
 * could be trusted.
 */
export function contactsMentioning(employer, haystacks) {
  const keys = employerKeys(employer);
  if (!keys.length) return [];
  const out = [];
  for (const h of haystacks) {
    const text = String(h.text || "").toLowerCase();
    if (keys.some((k) => text.includes(k))) out.push({ slug: h.slug, name: h.name });
  }
  return out;
}

/**
 * The board's actual product: employers hunter is working that Kenneth has no
 * door into.
 *
 * This is the inversion that makes the career board worth putting on the network
 * tab. hunter has written "**None in CRM**" on essentially every role for five
 * passes, and each of those is a networking target with a score and a clock
 * attached — the most qualified target list on the whole system, sitting in a
 * directory the network board never opened.
 *
 * Only LIVE roles at or above the packet bar produce a gap. A `watch` role with
 * a 2027 revisit does not need a door today, and listing it would bury the four
 * that do.
 */
export function coverageGaps(roles, haystacks, today) {
  const gaps = [];
  for (const r of roles) {
    if (!r.live) continue;
    if (r.score === null || r.score < PACKET_BAR) continue;
    // A real referral path already exists — not a gap.
    if (r.referralContacts.some((c) => !c.barred)) continue;
    if (r.crmLink) continue;
    const mentions = contactsMentioning(r.employer, haystacks);
    gaps.push({
      slug: r.slug,
      employer: r.employer,
      role: r.role,
      lane: r.lane,
      score: r.score,
      status: r.status,
      closes: r.closes,
      daysToClose: r.daysToClose,
      rolling: r.rolling,
      /**
       * Contacts whose file mentions the employer even though hunter recorded no
       * path. Not a contradiction and not presented as one: hunter's sweep reads
       * the whole file and applies judgment (an investor list, an employer-class
       * adjacency), this is a substring match. A hit here means "worth opening
       * the file", nothing stronger.
       */
      mentions,
      /** hunter's own barred adjacencies for this role, carried so the board
       *  can show WHY the obvious-looking contact is not the answer. */
      barred: r.referralContacts.filter((c) => c.barred),
    });
  }
  // Clocked first, soonest close first, then by score. A rolling role with no
  // deadline never outranks one with days on it.
  return gaps.sort((a, b) => {
    const ad = a.daysToClose ?? 9999;
    const bd = b.daysToClose ?? 9999;
    if (ad !== bd) return ad - bd;
    return (b.score ?? 0) - (a.score ?? 0);
  });
}

/**
 * Invert the roles into a contact-keyed index: for a given person, every role
 * hunter has named them on.
 *
 * This is what the extro desk reads. A contact who appears here is one hunter
 * has already considered as a door, and Kenneth should know that before he
 * spends the relationship on something else — especially when the entry is a
 * bar, which is a warning written specifically so it would be seen.
 */
export function referralIndex(roles) {
  /** @type {Record<string, {slug: string, employer: string, role: string, score: number|null, status: string, barred: boolean, note: string}[]>} */
  const index = {};
  for (const r of roles) {
    for (const c of r.referralContacts) {
      (index[c.slug] ||= []).push({
        slug: r.slug,
        employer: r.employer,
        role: r.role,
        score: r.score,
        status: r.status,
        barred: c.barred,
        note: c.note,
      });
    }
  }
  for (const hits of Object.values(index)) {
    // Live paths before bars, then by score — a real door outranks a warning.
    hits.sort((a, b) => {
      if (a.barred !== b.barred) return a.barred ? 1 : -1;
      return (b.score ?? 0) - (a.score ?? 0);
    });
  }
  return index;
}

/** Board-level split by status, for the desk header. Counts, not claims. */
export function boardSplit(roles) {
  /** @type {Record<string, number>} */
  const split = {};
  for (const r of roles) split[r.status || "unstated"] = (split[r.status || "unstated"] || 0) + 1;
  return split;
}
