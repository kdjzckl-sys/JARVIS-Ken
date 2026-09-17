/**
 * End-to-end harness for the afferent capture path (lib/afferent.test.mjs).
 *
 * The unit tests above it prove the ROWS are right. This proves the WIRING is:
 * it drives the real `logCall` and `moveDeal` out of `lib/deals.ts` against a
 * throwaway vault and reports what actually landed on disk. Without it, every
 * assertion in this lane would be about functions nothing calls — which is the
 * precise failure `os/AFFERENT.md` catalogues over and over (the ground-truth
 * store at 0 bytes, `lead_signals` at 0 rows, the enricher tier with no
 * production call sites, the ultron loop that has never produced a run
 * directory). A capture layer that is never invoked reads exactly like one that
 * is, right up until someone counts the rows.
 *
 * `deals.ts` is TypeScript with `@/` aliases and the test runner is plain node,
 * so this runs under tsx and emits one JSON blob the .mjs test asserts on —
 * the same shape as `__dialQueueHarness.ts`.
 *
 * NOTHING HERE TOUCHES THE REAL VAULT. `JARVIS_VAULT_PATH` is repointed at a
 * temp directory BEFORE `deals.ts` is imported, and the deals are invented
 * companies. No real prospect PII enters this file.
 */
import { mkdtempSync, promises as fs } from "fs";
import os from "os";
import path from "path";

// Synchronous, and BEFORE anything else runs: `getVaultPath()` reads this env
// var, and every import below must resolve against the throwaway vault. tsx
// emits CJS here, so the rest of the file lives inside main().
const vault = mkdtempSync(path.join(os.tmpdir(), "afferent-vault-"));
process.env.JARVIS_VAULT_PATH = vault;

async function main() {
const lambo = path.join(vault, "areas", "auctus", "lambo");
await fs.mkdir(lambo, { recursive: true });
await fs.mkdir(path.join(vault, "areas", "sales-trainer", "ground-truth"), { recursive: true });

const deal = (id: string, title: string, stage: string, source: string) => ({
  id, title, stage, source,
  subtitle: "", acv: null, next_action: "", next_touch: "", priority: "none",
  qual: { fit: 0, intent: 0, score: 0, band: "", checklist: {}, disqualified: false, reason: "" },
  channels: { phone: "2015550100" },
  notes: "", created: "2026-09-01", updated: "2026-09-01",
});

await fs.writeFile(
  path.join(lambo, "deals.json"),
  JSON.stringify({
    pipeline: "auctus",
    updated: "2026-09-01",
    deals: [
      deal("acme-realty", "Acme Realty", "sourced", "bmw-re-nj"),
      deal("borough-brokers", "Borough Brokers", "contacted", "bmw-re-nj"),
      deal("harbor-title", "Harbor Title", "sourced", "bmw-title-nj"),
    ],
  }, null, 2),
  "utf8",
);
await fs.writeFile(
  path.join(lambo, "log.csv"),
  "date,company,event,from_stage,to_stage,acv,source,notes\n",
  "utf8",
);

// Imported AFTER the vault is repointed and seeded.
const { logCall, moveDeal } = await import("./deals");
const { CALLS_STORE, TRANSITIONS_STORE } = await import("./afferentStore");
const { DISPOSITION_BY_KEY } = await import("./dialer");

const disp = (key: string, gkOutcome?: string) => {
  const d = DISPOSITION_BY_KEY.get(key);
  if (!d) throw new Error(`no disposition ${key}`);
  return { ...d, dispositionKey: d.key, gkOutcome };
};

// 1. A dud. Voicemail is the single most common real outcome on the recovered
//    tape (44 of 99) and it must produce a full row, not a shrug.
await logCall("auctus", "acme-realty", disp("voicemail"), "left vm for the owner");

// 2. A dud that moves NO stage. `no-answer` has `stage: null`, so this must add
//    a call row and NOT a transition row — a transition store that logged
//    non-transitions would be counting dials, not funnel movement.
await logCall("auctus", "harbor-title", disp("no-answer"), "rang out");

// 3. The gatekeeper axis, carried end to end from the keypress.
await logCall("auctus", "borough-brokers", disp("gatekeeper", "deflect-email"),
  "spoke to the front desk, told me to email info@borough.example or call 973-555-0142");

// 4. A human stage move on the board.
await moveDeal("auctus", "harbor-title", "replied");

// 5. An AGENT stage move. Must file as a proxy, never as external evidence.
await moveDeal("auctus", "acme-realty", "replied", {
  actor: "dyno", surface: "agent", trigger: "auto-route",
});

const readRows = async (rel: string) => {
  const text = await fs.readFile(path.join(vault, rel), "utf8").catch(() => "");
  return text.split("\n").filter(Boolean).map((l) => JSON.parse(l));
};

const calls = await readRows(CALLS_STORE);
const transitions = await readRows(TRANSITIONS_STORE);
const logCsv = await fs.readFile(path.join(lambo, "log.csv"), "utf8");
const dealsRaw = await fs.readFile(path.join(lambo, "deals.json"), "utf8");

console.log(JSON.stringify({
  calls,
  transitions,
  // The CSV audit trail must be untouched by any of this — Lambo still
  // recomputes every funnel count from it and never trusts a number the UI wrote.
  csvCallRows: logCsv.split("\n").filter((l) => l.includes(",call,")).length,
  csvStageRows: logCsv.split("\n").filter((l) => l.includes(",stage-change,")).length,
  dealsFirstByte: dealsRaw.charCodeAt(0),
  stages: JSON.parse(dealsRaw).deals.map((d: { id: string; stage: string }) =>
    [d.id, d.stage]),
}));

await fs.rm(vault, { recursive: true, force: true });
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
