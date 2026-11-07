// Mutants for the 2026-11-07 phone-first pass, round 1 (v1/PHONE.md, BUILDLOG), imported by
// scripts/mutation-check.mjs. Same shape: each edit's `find` must match exactly once.
// Every one is caught by tests/phone-sync.test.ts, which reads nothing outside the project (the
// mutation copy has no ../brand), so none can be "caught" for the wrong reason.

const SYNC = "lib/queue/sync.ts";
const DEV = "lib/push/devices.ts";
const HAND = "lib/send/handoff.ts";
const CLIENT = "lib/client/device.ts";
const T = ["tests/phone-sync.test.ts"];

export const PHONE_MUTATIONS = [
  // ---- G3: the version poll
  {
    id: "ph1",
    invariant: "the queue version moves when a decision's status changes (mutant: status left out of the hash)",
    tests: T,
    edits: [
      {
        file: SYNC,
        find: "  for (const r of d.rows) h.update(`d|${r.id}|${r.status}|${r.draft_version}|${r.due ? 1 : 0}\\n`);",
        replace: "  for (const r of d.rows) h.update(`d|${r.id}|${r.draft_version}|${r.due ? 1 : 0}\\n`);",
      },
    ],
  },
  {
    id: "ph2",
    invariant: "a hold coming due moves the version (mutant: the due flag is dropped)",
    tests: T,
    edits: [{ file: SYNC, find: "|${r.draft_version}|${r.due ? 1 : 0}\\n`);", replace: "|${r.draft_version}|0\\n`);" }],
  },
  {
    id: "ph3",
    invariant: "every new pass moves the version (mutant: the run count is a constant)",
    tests: T,
    edits: [{ file: SYNC, find: "`select (select count(*) from keel.worker_runs where user_id = $1)::text as id, status, finished_at", replace: "`select '1' as id, status, finished_at" }],
  },
  {
    id: "ph4",
    invariant: "a hold that came due is open again, not 'already decided' (mutant: the due check is gone)",
    tests: T,
    edits: [{ file: SYNC, find: "    if (row.status === \"held\" && row.held_until && new Date(row.held_until) <= now) return null;\n", replace: "" }],
  },
  {
    id: "ph5",
    invariant: "the lost-race answer for a hand-off says Keel opened nothing new (mutant: it claims a send)",
    tests: T,
    edits: [
      {
        file: "lib/copy.ts",
        find: "    ? `Already decided on another device or window: ${word}. Keel opened nothing new, and nothing was sent.`",
        replace: "    ? `Already decided on another device or window: ${word}. Keel sent it.`",
      },
    ],
  },
  {
    id: "ph6",
    invariant: "the race answer is only for 'not open any more' (mutant: any refusal, incl. send_disabled, becomes already_decided)",
    tests: T,
    edits: [
      {
        file: "app/api/decisions/[id]/decide/route.ts",
        find: `    if (!r.ok && (r.code === "decision_invalid" || r.code === "approval_invalid")) {`,
        replace: `    if (!r.ok) {`,
      },
    ],
  },
  // ---- Settings > Devices
  {
    id: "ph7",
    invariant: "a user removes only their own device (mutant: owner role, no user clause)",
    tests: T,
    edits: [
      { file: DEV, find: "  return withUser(db, userId, async (tx) => {\n    const r = await tx.query(\"delete", replace: "  return withService(db, async (tx) => {\n    const r = await tx.query(\"delete" },
      { file: DEV, find: `"delete from keel.push_subscriptions where id = $1 and user_id = $2 returning id", [deviceId, userId]`, replace: `"delete from keel.push_subscriptions where id = $1 returning id", [deviceId]` },
      { file: DEV, find: `import { type Db, isUuid, withUser } from "../db/client";`, replace: `import { type Db, isUuid, withService, withUser } from "../db/client";` },
    ],
  },
  {
    id: "ph8",
    invariant: "the device list never carries an endpoint (mutant: it does)",
    tests: T,
    edits: [{ file: DEV, find: "      tag: endpointTag(x.endpoint),\n", replace: "      tag: endpointTag(x.endpoint),\n      endpoint: x.endpoint,\n" }],
  },
  {
    id: "ph9",
    invariant: "the device tag is the 16-character sha256 prefix the device computes too (mutant: 12)",
    tests: T,
    edits: [{ file: DEV, find: `.digest("base64url").slice(0, 16);`, replace: `.digest("base64url").slice(0, 12);` }],
  },
  {
    id: "ph10",
    invariant: "a label names Edge before Chrome (mutant: the Edge check is gone)",
    tests: T,
    edits: [{ file: DEV, find: `  if (/\\bEdg(e|A|iOS)?\\//.test(ua)) return "Edge";\n`, replace: "" }],
  },
  // ---- the phone hand-off
  {
    id: "ph11",
    invariant: "mailto: line breaks are CRLF, as RFC 6068 asks (mutant: bare LF)",
    tests: T,
    edits: [{ file: HAND, find: `  if (p.body !== null) q.push(["body", p.body.replace(/\\r?\\n/g, "\\r\\n")]);`, replace: `  if (p.body !== null) q.push(["body", p.body]);` }],
  },
  {
    id: "ph12",
    invariant: "mailto: recipients are percent-encoded (mutant: raw)",
    tests: T,
    edits: [{ file: HAND, find: "  return `mailto:${p.to.map((a) => encodeURIComponent(a)).join(\",\")}?", replace: "  return `mailto:${p.to.join(\",\")}?" }],
  },
  {
    id: "ph13",
    invariant: "the Android fallback URL is one encoded value (mutant: raw, its own separators exposed)",
    tests: T,
    edits: [{ file: HAND, find: "S.browser_fallback_url=${encodeURIComponent(fallbackComposeUrl)};end`;", replace: "S.browser_fallback_url=${fallbackComposeUrl};end`;" }],
  },
  {
    id: "ph14",
    invariant: "the intent opens the Gmail app only (mutant: no package, any mail app)",
    tests: T,
    edits: [{ file: HAND, find: "#Intent;scheme=mailto;package=${GMAIL_ANDROID_PACKAGE};S.browser_fallback_url=", replace: "#Intent;scheme=mailto;S.browser_fallback_url=" }],
  },
  {
    id: "ph15",
    invariant: "copy mode keeps the body out of every phone link too (mutant: the bare links carry it)",
    tests: T,
    edits: [{ file: HAND, find: "links: { composeUrl: bare, mode: \"copy\", copyBody: body, eventUrl, ...phone(bare, null) },", replace: "links: { composeUrl: bare, mode: \"copy\", copyBody: body, eventUrl, ...phone(bare, body) }," }],
  },
  {
    id: "ph16",
    invariant: "a mouse-and-hover device is the computer whatever its UA (mutant: hover ignored)",
    tests: T,
    edits: [{ file: CLIENT, find: "  if (!s.coarse || s.hover) return \"gmail-web\";", replace: "  if (!s.coarse) return \"gmail-web\";" }],
  },
  {
    id: "ph17",
    invariant: "client hints win over the UA string (mutant: UA first)",
    tests: T,
    edits: [
      {
        file: CLIENT,
        find: "  const android = s.platform !== null ? /^android$/i.test(s.platform) : /\\bAndroid\\b/.test(s.ua);",
        replace: "  const android = /\\bAndroid\\b/.test(s.ua) || (s.platform !== null && /^android$/i.test(s.platform));",
      },
    ],
  },
  // ---- KP-07: the dev account's profile fixture
  {
    id: "ph18",
    invariant: "the dev sign-in reads the profile fixture (mutant: the plain demo inbox)",
    tests: T,
    edits: [{ file: "lib/connectors/resolve.ts", find: "return new FixtureConnector(devAccountSnapshot);", replace: "return new FixtureConnector();" }],
  },
  {
    id: "ph19",
    invariant: "the dev fixture carries sent mail, so people and style are derived (mutant: no sentMeta/sentSamples)",
    tests: T,
    edits: [{ file: "lib/connectors/fixture.ts", find: "    ...base,\n    sentMeta: [", replace: "    ...base,\n    sentMetaX: [" }],
  },
  // ---- the console (source pins; the harness measures the behavior)
  {
    id: "ph20",
    invariant: "a visible console polls every 30 s (mutant: 60 s, past the 35 s G3 window)",
    tests: T,
    // POLL_MS moved to lib/client/poll.ts in the 2026-11-07 morning pass (P3-1); same invariant.
    edits: [{ file: "lib/client/poll.ts", find: "export const POLL_MS = 30_000;", replace: "export const POLL_MS = 60_000;" }],
  },
  {
    id: "ph21",
    invariant: "a second tap while a decide is in flight is a no-op (mutant: the ref guard is gone)",
    tests: T,
    edits: [{ file: "components/Console.tsx", find: "      if (!current || busy || offline || deciding.current) return;", replace: "      if (!current || busy || offline) return;" }],
  },
  // ---- KQ-R1-01: a lost answer parks (round 2)
  {
    id: "ph22",
    invariant: "a lost answer parks on the tapped card (mutant: lost falls through to stepping ahead)",
    tests: T,
    edits: [{ file: "lib/client/after-decide.ts", find: `if (settled === "lost" || settled === "already_decided" || action === "approve")`, replace: `if (settled === "already_decided" || action === "approve")` }],
  },
  {
    id: "ph23",
    invariant: "the console's catch path parks (mutant: it only sets the error and reloads, as before KQ-R1-01)",
    tests: T,
    edits: [{ file: "components/Console.tsx", find: `        const next = afterDecide(action, "lost", pending, current.id);`, replace: `        const next = { parked: false, selectedId: null as string | null };` }],
  },
  {
    id: "ph24",
    invariant: "a hold the server answered steps to the next card first (mutant: neighbour order flipped)",
    tests: T,
    edits: [{ file: "lib/client/after-decide.ts", find: "(pending[idx + 1] ?? pending[idx - 1])", replace: "(pending[idx - 1] ?? pending[idx + 1])" }],
  },
];
