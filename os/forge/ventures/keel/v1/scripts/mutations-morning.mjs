// Mutants for the 2026-11-07 morning pass (STARK-MORNING-PASS-BRIEF items 1-6, ultron's 11-07 gate P2-1 and
// P3-1..P3-4), imported by scripts/mutation-check.mjs. Same shape: each edit's `find` must match exactly once.

const PUB = "scripts/publish-repo.mjs";
const PT = ["tests/publish-repo.test.ts"];

export const MORNING_MUTATIONS = [
  // ---- item 1, P2-1: publish-repo.mjs
  {
    id: "pr7",
    invariant: "P2-1 the remote is parsed at the host (mutant: the old unanchored substring match)",
    tests: PT,
    edits: [
      {
        file: PUB,
        find: String.raw`/^(?:https:\/\/github\.com\/|git@github\.com:|ssh:\/\/git@github\.com\/)([A-Za-z0-9-]+)\/([A-Za-z0-9._-]+?)(?:\.git)?\/?$/i`,
        replace: String.raw`/github\.com[:/]+([^/\s]+)\/([^/\s]+?)(?:\.git)?\/?$/i`,
      },
    ],
  },
  {
    id: "pr8",
    invariant: "P2-1 every push URL is checked, not just the fetch URL (mutant: push URLs dropped)",
    tests: PT,
    edits: [{ file: PUB, find: "  return [fetchUrl, ...pushUrls];", replace: "  return [fetchUrl];" }],
  },
  {
    id: "pr9",
    invariant: "P2-1 a non-empty folder that is not a repo is refused (mutant: it is git-inited and committed)",
    tests: PT,
    edits: [{ file: PUB, find: "  if (entries.length > 0) {", replace: "  if (false) {" }],
  },
  {
    id: "pr10",
    invariant: "P2-1 the index must equal the tracked list before a commit (mutant: the check is skipped)",
    tests: PT,
    edits: [{ file: PUB, find: "  if (bad) throw new PublishStop(`${bad}; nothing committed.`);", replace: "  void bad;" }],
  },
  {
    id: "pr11",
    invariant: "P2-1 *.env is refused by path, so keel-prod.env never publishes (mutant: rule gone)",
    tests: PT,
    edits: [{ file: PUB, find: `  if (base.endsWith(".env")) return "env file (*.env)";\n`, replace: `` }],
  },
  {
    id: "pr12",
    invariant: "P2-1 .dev.vars* is refused by path (mutant: rule gone)",
    tests: PT,
    edits: [{ file: PUB, find: `  if (base.startsWith(".dev.vars")) return "Worker secrets file (.dev.vars)";\n`, replace: `` }],
  },
  {
    id: "pr13",
    invariant: "P2-1 anything under .wrangler/ is refused by path (mutant: rule gone)",
    tests: PT,
    edits: [{ file: PUB, find: `  if (parts.includes(".wrangler")) return "wrangler state (.wrangler)";\n`, replace: `` }],
  },
  {
    id: "pr14",
    invariant: "P2-1 a Google client secret (GOCSPX-) is refused by content (mutant: rule gone)",
    tests: PT,
    edits: [{ file: PUB, find: `  ["Google OAuth client secret (GOCSPX-)", /GOCSPX-[A-Za-z0-9_-]{10,}/],\n`, replace: `` }],
  },
  {
    id: "pr15",
    invariant: "P2-1 a postgres URL with a password is refused by content (mutant: rule gone)",
    tests: PT,
    edits: [{ file: PUB, find: "  [\"Postgres URL with a password\", /postgres(?:ql)?:\\/\\/[^\\s:@/'\"`]+:[^\\s@/'\"`]{4,}@/i],\n", replace: `` }],
  },
  {
    id: "pr16",
    invariant: "P2-1 a Neon password (npg_) is refused by content (mutant: rule gone)",
    tests: PT,
    edits: [{ file: PUB, find: `  ["Neon password (npg_)", /npg_[A-Za-z0-9]{8,}/],\n`, replace: `` }],
  },
  {
    id: "pr17",
    invariant: "P2-1 the URLs are read again right before the push (mutant: the re-check is skipped)",
    tests: PT,
    edits: [{ file: PUB, find: "  if (v !== \"ok\") throw new PublishStop(`${v} ${committed ? \"Committed locally\" : \"Nothing new committed\"}, NOT pushed.`);", replace: "  void v;" }],
  },
];
