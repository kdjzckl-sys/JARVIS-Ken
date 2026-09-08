/**
 * Recruiting sheet — the projection layer.
 *
 * Turns the markdown that is already the source of truth into the tab/row
 * shape the Google Sheet holds. It is a PROJECTION and nothing else: it reads,
 * it never writes to `areas/`, and the sheet sits downstream of the markdown
 * the same way the `/network` cockpit does.
 *
 * ## Why this imports the cockpit's parsers instead of writing its own
 *
 * `jarvis-ui/apps/web/lib/network-parse.mjs` (1731 lines, tested) and
 * `career-parse.mjs` already parse exactly these files, and the UI ships on
 * them. A second parser here would put two readers on one contract, and this
 * repo has paid for that mistake more than once — the dial console shipped two
 * lead comparators until `lib/leadOrder.mjs` collapsed them into one, and two
 * stat paths until `pipelineStats.mjs` did the same.
 *
 * So: one parser, two renderers. If the sheet and the cockpit ever disagree
 * about a person, it is a rendering bug, never a parsing one.
 *
 * ## The action queue is COMPUTED, not copied
 *
 * `areas/career/state.md` records the board's worst failure to date, on
 * 2026-09-07: three roles scoring 84-86 with deadlines inside 21 days were
 * sourced, verified, scored and packeted — and then left off `apply-queue.md`,
 * because the queue was assembled by hand from what the pass remembered
 * writing. The page still rendered as complete.
 *
 * The fix that file asks for is mechanical, and this is it. The Action Queue
 * tab is built by QUERY over the role files — live AND `score >= PACKET_BAR`,
 * dated ones sorted by `closes`, then the ROLLING qualifiers ranked by score —
 * and it reports every role the hand-written queue omitted. A queue that can
 * silently drop a role is worse than no queue.
 *
 * The rolling block is there because the first cut of this tab did not have it,
 * and filtering on a dated `closes` hid 21 live qualifying roles including PGIM
 * at 87 and 83. A deadline sort cannot order a role with no deadline; that is a
 * reason to list it separately, never a reason to drop it.
 */

import { promises as fs } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import {
  parseContact,
  dueState,
  slugFromFilename,
  parseAlumniPipeline,
  parseAlumniUnverified,
  alumniNameKey,
  researchRefusal,
} from "../../jarvis-ui/apps/web/lib/network-parse.mjs";
import {
  parseRole,
  parseApplyQueue,
  employerKeys,
  PACKET_BAR,
} from "../../jarvis-ui/apps/web/lib/career-parse.mjs";
import { extractContactPoints, summarizePoints } from "./contactPoints.mjs";

export const REPO = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..", "..");

const CONTACTS_DIR = (repo) => path.join(repo, "areas", "network", "contacts");
const ALUMNI_DIR = (repo) => path.join(repo, "areas", "network", "alumni");
const ROLES_DIR = (repo) => path.join(repo, "areas", "career", "roles");
const APPLY_QUEUE = (repo) => path.join(repo, "areas", "career", "apply-queue.md");

/** Read a file, returning the fallback rather than throwing when it is absent. */
async function readOr(file, fallback = "") {
  try {
    return await fs.readFile(file, "utf8");
  } catch {
    return fallback;
  }
}

async function listMd(dir) {
  let names = [];
  try {
    names = await fs.readdir(dir);
  } catch {
    return [];
  }
  return names.filter((n) => n.endsWith(".md") && n.toLowerCase() !== "readme.md").sort();
}

/**
 * Today in Eastern time — Kenneth's day, not UTC's.
 *
 * `lib/day.mjs` exists because "today" was UTC in ten places, and after 20:00
 * ET the usage panel read $0 on a $151 day. A deadline board is the last thing
 * that should compute "days left" off the wrong midnight.
 */
export function todayET(now = new Date()) {
  return new Intl.DateTimeFormat("en-CA", {
    timeZone: "America/New_York",
    year: "numeric",
    month: "2-digit",
    day: "2-digit",
  }).format(now);
}

/* ------------------------------------------------------------------ people */

export async function loadContacts(repo, today) {
  const dir = CONTACTS_DIR(repo);
  const files = await listMd(dir);
  const out = [];
  for (const file of files) {
    const slug = slugFromFilename(file);
    if (!slug) continue;
    const text = await readOr(path.join(dir, file));
    if (!text.trim()) continue;
    const contact = parseContact(slug, text);
    const points = extractContactPoints(text);
    out.push({ contact, points, due: dueState(contact, today) });
  }
  return out;
}

export const PEOPLE_HEADERS = [
  "key",
  "name", "firm", "role", "lane", "priority", "status",
  "email", "email_confidence", "linkedin", "x", "phone",
  "channels", "reachable", "why_them",
  "sourced", "first_touch", "last_touch", "next_touch",
  "days_to_next", "overdue_days", "due_now", "gone_quiet",
  "drafts", "sendable_drafts", "blocked_reason",
  "gate_complete", "source_url", "file",
];

/** Sentinel the Sync tab counts on. Kept as a constant so the two agree. */
export const NO_ADDRESS = "NO - no usable address";

export function peopleRows(loaded) {
  return loaded.map(({ contact: c, points, due }) => {
    const s = summarizePoints(points);
    const sendable = c.drafts.filter((d) => !d.retired && !researchRefusal(d));
    const blocked = c.drafts
      .filter((d) => !d.retired && researchRefusal(d))
      .map((d) => researchRefusal(d).headline);
    return [
      c.slug,
      c.name, c.firm, c.role, c.lane, c.priority, c.status,
      s.email, s.emailConfidence, s.linkedin, s.x, s.phone,
      s.channels, s.reachable ? "yes" : NO_ADDRESS,
      c.gate.whyThem,
      c.sourced, c.firstTouch, c.lastTouch, due.target,
      due.daysToTarget ?? "", due.overdueDays,
      due.due ? "YES" : "", due.quiet ? "quiet" : "",
      c.drafts.length, sendable.length,
      [...new Set(blocked)].join(" | "),
      c.gateComplete ? "yes" : `missing: ${c.gateMissing.join(", ")}`,
      c.sourceUrls[0] || "",
      `areas/network/contacts/${c.slug}.md`,
    ];
  });
}

/* ---------------------------------------------------------------- messages */

export const MESSAGE_HEADERS = [
  "key",
  "person", "firm", "lane", "priority", "draft", "channel",
  "send_to", "send_to_confidence",
  "subject", "message", "chars", "limit",
  "send_on", "ready_to_send", "blocked_because", "evidence_count",
  "file", "draft_index",
];

/**
 * One row per draft — the "message to send out" half of the sheet.
 *
 * `ready_to_send` is the SAME gate the cockpit enforces server-side
 * (`researchRefusal`), not a second opinion. A draft the cockpit refuses to
 * queue must never read as sendable here: a sheet that disagrees with the
 * cockpit about what is safe to send is a sheet that will get one sent.
 */
export function messageRows(loaded) {
  const rows = [];
  for (const { contact: c, points } of loaded) {
    const s = summarizePoints(points);
    for (const d of c.drafts) {
      const refusal = d.retired ? null : researchRefusal(d);
      const blocked = d.retired
        ? "retired - do not send"
        : refusal
          ? [refusal.headline, ...refusal.reasons].join(" | ")
          : "";
      // Route the address by the draft's own declared channel; never assume email.
      const sendTo =
        d.channel === "linkedin" ? s.linkedin
        : d.channel === "email" ? s.email
        : d.channel === "x" ? s.x
        : "";
      const conf = d.channel === "email" ? s.emailConfidence : sendTo ? "found" : "";
      rows.push([
        `${c.slug}:${d.index}`,
        c.name, c.firm, c.lane, c.priority, d.label, d.channel,
        sendTo, conf,
        d.subject, d.body, d.chars, d.limit ?? "",
        d.sendDate, blocked ? "" : "YES", blocked,
        d.evidence.filter((e) => e.valid).length,
        `areas/network/contacts/${c.slug}.md`, d.index,
      ]);
    }
  }
  return rows;
}

/* ------------------------------------------------------------ applications */

export async function loadRoles(repo, today) {
  const dir = ROLES_DIR(repo);
  const files = await listMd(dir);
  const out = [];
  for (const file of files) {
    const text = await readOr(path.join(dir, file));
    if (!text.trim()) continue;
    out.push(parseRole(file.replace(/\.md$/, ""), text, today));
  }
  return out;
}

export const APPLICATION_HEADERS = [
  "key",
  "employer", "role", "lane", "term", "status", "eligible",
  "opens", "closes", "days_left", "date_confidence",
  "score", "packet", "applied", "apply_url",
  "class_years", "location",
  "referral_path", "crm_link", "score_note",
  "gate_complete", "source_url", "revisit", "file",
];

export function applicationRows(roles) {
  return roles.map((r) => [
    r.slug,
    r.employer, r.role, r.lane, r.term, r.status, r.eligible,
    r.opens, r.rolling ? "rolling" : r.closes,
    r.daysToClose ?? "", r.dateConfidence,
    r.score ?? "", r.packet, r.applied, r.applyUrl,
    r.classYears, r.location,
    r.referralNone
      ? "none in CRM"
      : r.referralContacts.filter((c) => !c.barred).map((c) => c.slug).join(", "),
    r.crmLink, r.scoreNote,
    r.gateComplete ? "yes" : `missing: ${r.gateMissing.join(", ")}`,
    r.sourceUrls[0] || "", r.revisit,
    `areas/career/roles/${r.slug}.md`,
  ]);
}

/* -------------------------------------------------------------- the queue */

export const QUEUE_HEADERS = [
  "key",
  "n", "employer", "role", "closes", "days_left", "score",
  "status", "packet", "applied", "apply_url", "blocker", "file",
];

/**
 * The queue, by query. See the module header for why this is not a copy.
 *
 * `onBoardOnly` is the exact failure that cost the board on 2026-09-07: roles
 * that PASS the query and are missing from the hand-written page.
 */
export function actionQueue(roles, markdownQueue) {
  const eligible = roles
    .filter((r) => r.live && r.closesDate && (r.score ?? 0) >= PACKET_BAR)
    .sort((a, b) => a.closesDate.localeCompare(b.closesDate));

  /**
   * ROLLING QUALIFIERS — the deadline sort's blind spot.
   *
   * The queue is ordered by close date, so a role with no dated `closes:` can
   * never enter it however good it is. On 2026-09-08 hunter found what that
   * costs: PGIM's 2027 Sophomore Externships, scoring 87 and 83, open, in
   * Kenneth's exact graduation window, Workday `endDate` null — qualifying on
   * every axis except the one the sort needs, and therefore invisible.
   *
   * That is the SAME defect class as 2026-09-07, which this tab exists to
   * prevent: work already paid for that the action page cannot see. Filtering
   * them out silently would have made this tab reproduce the failure it was
   * built to catch, one column over.
   *
   * They are listed, ranked by score, AFTER the dated rows — because they are
   * real work with no clock, and a clock is the only thing the sort above can
   * order by. `days_left` is blank rather than zero: unknown is not urgent.
   */
  const rolling = roles
    .filter((r) => r.live && !r.closesDate && (r.score ?? 0) >= PACKET_BAR)
    .sort((a, b) => (b.score ?? 0) - (a.score ?? 0));

  const rowFor = (r, i, isRolling) => [
    r.slug,
    i + 1, r.employer, r.role,
    isRolling ? "rolling — no stated close" : r.closes,
    isRolling ? "" : r.daysToClose ?? "",
    r.score ?? "",
    r.status, r.packet, r.applied, r.applyUrl,
    isRolling
      ? "ROLLING — not deadline-sortable; place or defer it deliberately"
      : r.packet === "none" ? "no packet written" : r.applyUrl ? "" : "no apply_url",
    `areas/career/roles/${r.slug}.md`,
  ];

  const rows = [
    ...eligible.map((r, i) => rowFor(r, i, false)),
    ...rolling.map((r, i) => rowFor(r, eligible.length + i, true)),
  ];

  /**
   * Match employers the way the rest of the career layer does.
   *
   * Exact string equality is wrong here: the role file says "Deutsche Bank AG
   * (Deutsche Bank Americas)" and the queue page says "Deutsche Bank", and an
   * exact comparison reports that as BOTH a missing role and a phantom queue
   * item — two false alarms for one correctly-tracked application. A warning
   * that cries wolf gets ignored, and this one has to be believed the day it is
   * right. `employerKeys` already strips corporate suffixes for exactly this.
   */
  const keysOf = (e) => employerKeys(e);
  const sameEmployer = (a, b) => {
    const ka = keysOf(a);
    const kb = keysOf(b);
    return ka.some((x) => kb.some((y) => x === y || x.includes(y) || y.includes(x)));
  };
  const items = markdownQueue?.items || [];
  const onBoardOnly = eligible
    .filter((r) => !items.some((i) => sameEmployer(r.employer, i.employer)))
    .map((r) => `${r.employer} - ${r.role} (score ${r.score}, closes ${r.closes})`);
  const queueOnly = items
    .filter((i) => !eligible.some((r) => sameEmployer(r.employer, i.employer)))
    .map((i) => `${i.employer} - ${i.role}`);

  return {
    rows,
    dated: eligible.length,
    rolling: rolling.length,
    onBoardOnly,
    queueOnly,
    agrees: !onBoardOnly.length && !queueOnly.length,
  };
}

/* --------------------------------------------------------------- alumni */

export const ALUMNI_HEADERS = [
  "key",
  "name", "firm", "seat", "shu_tie", "status", "last_touch", "next_touch", "verified", "source",
];

export async function loadAlumni(repo) {
  return {
    rows: parseAlumniPipeline(await readOr(path.join(ALUMNI_DIR(repo), "pipeline.md"))),
    unverified: parseAlumniUnverified(await readOr(path.join(ALUMNI_DIR(repo), "unverified.md"))),
  };
}

export function alumniRows(alumni) {
  const live = alumni.rows.map((a) => [
    `alum:${alumniNameKey(a.name)}`,
    a.name, a.firm, a.seat, a.shuTie, a.status, a.lastTouch, a.nextTouch,
    a.verified ? "yes" : "no", a.source,
  ]);
  // Blocked rows are shown, not hidden — the CRM spec is explicit that the UI
  // must render emptiness and failure honestly rather than tidying them away.
  const blocked = alumni.unverified.map((u) => [
    `unver:${alumniNameKey(u.name)}`,
    u.name, "", "", u.known, "UNVERIFIED - blocked", "", "",
    "no", `${u.source} - missing: ${u.missing}`,
  ]);
  return [...live, ...blocked];
}

/* ------------------------------------------------------------- the build */

/**
 * Build every tab. Pure data — no network, no model, no writes to `areas/`.
 */
export async function buildWorkbook({ repo = REPO, today = todayET(), now = new Date() } = {}) {
  const [contacts, roles, alumni, queueText] = await Promise.all([
    loadContacts(repo, today),
    loadRoles(repo, today),
    loadAlumni(repo),
    readOr(APPLY_QUEUE(repo)),
  ]);

  const mdQueue = queueText ? parseApplyQueue(queueText, today) : null;
  const queue = actionQueue(roles, mdQueue);

  const people = peopleRows(contacts);
  const messages = messageRows(contacts);
  const applications = applicationRows(roles);

  const warnings = [];
  if (queue.onBoardOnly.length) {
    warnings.push(
      `ACTION QUEUE DISAGREES WITH apply-queue.md - ${queue.onBoardOnly.length} role(s) pass the query (live, dated, score >= ${PACKET_BAR}) and are MISSING from the written queue: ${queue.onBoardOnly.join("; ")}`,
    );
  }
  if (queue.queueOnly.length) {
    warnings.push(
      `apply-queue.md lists ${queue.queueOnly.length} item(s) the query does not return (closed, undated, or below score ${PACKET_BAR}): ${queue.queueOnly.join("; ")}`,
    );
  }
  const unreachableIdx = PEOPLE_HEADERS.indexOf("reachable");
  const unreachable = people.filter((r) => r[unreachableIdx] === NO_ADDRESS).length;
  if (unreachable) {
    warnings.push(`${unreachable} of ${people.length} people have no usable address - sourced but not contactable.`);
  }
  const untouched = contacts.filter(({ contact }) => !contact.lastTouch).length;
  if (contacts.length && untouched === contacts.length) {
    warnings.push(`last_touch is empty on ALL ${contacts.length} contacts - warmth is uncomputable until the first send is logged.`);
  }
  const readyIdx = MESSAGE_HEADERS.indexOf("ready_to_send");
  const sendable = messages.filter((r) => r[readyIdx] === "YES").length;

  const stats = {
    people: people.length,
    reachable: people.length - unreachable,
    messages: messages.length,
    sendable,
    applications: applications.length,
    open: roles.filter((r) => r.live).length,
    applied: roles.filter((r) => r.applied).length,
    queue: queue.rows.length,
    alumni: alumni.rows.length,
  };

  const sync = [
    ["generated_at", now.toISOString()],
    ["today_et", today],
    ["source_of_truth", "areas/network/contacts, areas/network/alumni, areas/career/roles - the markdown, not this sheet"],
    ["people", stats.people],
    ["people_with_an_address", stats.reachable],
    ["messages_drafted", stats.messages],
    ["messages_ready_to_send", stats.sendable],
    ["applications_tracked", stats.applications],
    ["applications_open", stats.open],
    ["applications_submitted", stats.applied],
    ["action_queue_length", stats.queue],
    ["action_queue_dated", queue.dated],
    ["action_queue_rolling_no_deadline", queue.rolling],
    ["action_queue_agrees_with_markdown", queue.agrees ? "yes" : "NO - see warnings"],
    ["alumni_rows", stats.alumni],
    ...warnings.map((w, i) => [`warning_${i + 1}`, w]),
  ];

  return {
    generatedAt: now.toISOString(),
    today,
    warnings,
    stats,
    tabs: [
      { name: "Action Queue", headers: QUEUE_HEADERS, rows: queue.rows },
      { name: "Applications", headers: APPLICATION_HEADERS, rows: applications },
      { name: "People", headers: PEOPLE_HEADERS, rows: people },
      { name: "Messages", headers: MESSAGE_HEADERS, rows: messages },
      { name: "Alumni", headers: ALUMNI_HEADERS, rows: alumniRows(alumni) },
      { name: "Sync", headers: ["field", "value"], rows: sync },
    ],
  };
}
