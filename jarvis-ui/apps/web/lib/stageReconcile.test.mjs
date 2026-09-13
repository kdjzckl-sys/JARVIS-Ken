import test from "node:test";
import assert from "node:assert";
import fs from "node:fs";
import path from "node:path";
import { isStageRow, shouldApplyLoggedStage } from "./stageReconcile.mjs";

// The Auctus ladder, verbatim from config/pipelines.ts — `lost` sits AFTER
// `won`, which is the whole reason this module exists.
const STAGES = ["sourced", "contacted", "replied", "meeting", "proposal", "won", "lost"];
const idx = (s) => STAGES.indexOf(s);

test("a correction row replays — it is a stage move, not an audit note", () => {
  assert.equal(isStageRow("stage-change"), true);
  assert.equal(isStageRow("correction"), true);
  assert.equal(isStageRow("Correction"), true);
  assert.equal(isStageRow("note"), false);
  assert.equal(isStageRow("drafted"), false);
  assert.equal(isStageRow(""), false);
  assert.equal(isStageRow(undefined), false);
});

test("THE REGRESSION: a logged lost -> won correction reopens the deal", () => {
  // Stanton: store said `lost`, the log's latest row said `won`. Under the old
  // forward-only rule index(won)=5 was not > index(lost)=6, so the correction
  // was dropped — four times.
  assert.equal(shouldApplyLoggedStage("lost", "won", idx), true);
});

test("lost is not forward progress — it wins on recency, both directions", () => {
  assert.equal(shouldApplyLoggedStage("won", "lost", idx), true);
  assert.equal(shouldApplyLoggedStage("proposal", "lost", idx), true);
  assert.equal(shouldApplyLoggedStage("proposal", "won", idx), true);
});

test("a closed deal is never dragged back onto the ladder", () => {
  assert.equal(shouldApplyLoggedStage("won", "proposal", idx), false);
  assert.equal(shouldApplyLoggedStage("won", "sourced", idx), false);
  assert.equal(shouldApplyLoggedStage("lost", "contacted", idx), false);
});

test("ladder moves stay forward-only recovery", () => {
  assert.equal(shouldApplyLoggedStage("sourced", "contacted", idx), true);
  assert.equal(shouldApplyLoggedStage("contacted", "meeting", idx), true);
  assert.equal(shouldApplyLoggedStage("meeting", "contacted", idx), false);
  assert.equal(shouldApplyLoggedStage("proposal", "sourced", idx), false);
});

test("idempotent: an already-applied stage never writes again", () => {
  for (const s of STAGES) assert.equal(shouldApplyLoggedStage(s, s, idx), false);
  // Which is what keeps a 24/7 board poll from churning deals.json.
});

test("an unknown or empty logged stage is ignored, not applied", () => {
  assert.equal(shouldApplyLoggedStage("contacted", "nurture", idx), false);
  assert.equal(shouldApplyLoggedStage("contacted", "", idx), false);
  assert.equal(shouldApplyLoggedStage("contacted", undefined, idx), false);
});

test("case and whitespace in the log don't decide a deal's fate", () => {
  assert.equal(shouldApplyLoggedStage("lost", " Won ", idx), true);
  assert.equal(shouldApplyLoggedStage(" LOST ", "won", idx), true);
});

test("LIVE: the store agrees with the latest logged stage for every closed deal", () => {
  // The defect was invisible for three weeks because nothing compared the two
  // surfaces. This asserts the invariant against the real files.
  const root = path.resolve(process.cwd(), "../../..");
  const dealsPath = path.join(root, "areas/auctus/lambo/deals.json");
  const logPath = path.join(root, "areas/auctus/lambo/log.csv");
  if (!fs.existsSync(dealsPath) || !fs.existsSync(logPath)) return; // not the vault

  const key = (s) => String(s || "").trim().toLowerCase().replace(/[^a-z0-9]+/g, "");
  const latest = new Map();
  const lines = fs.readFileSync(logPath, "utf8").split(/\r?\n/);
  for (let i = 1; i < lines.length; i++) {
    if (!lines[i].trim()) continue;
    const c = lines[i].split(","); // terminal rows have no embedded commas before col 5
    if (!isStageRow(c[2])) continue;
    const to = String(c[4] || "").trim().toLowerCase();
    if (idx(to) < 0) continue;
    const k = key(c[1]);
    const date = String(c[0] || "").trim();
    const prev = latest.get(k);
    if (!prev || date >= prev.date) latest.set(k, { stage: to, date });
  }

  const store = JSON.parse(fs.readFileSync(dealsPath, "utf8"));
  const deals = Array.isArray(store) ? store : store.deals || [];
  const drift = [];
  for (const d of deals) {
    const logged = latest.get(key(d.title));
    if (!logged) continue;
    if (shouldApplyLoggedStage(d.stage, logged.stage, idx)) {
      drift.push(`${d.title}: store=${d.stage} log=${logged.stage} (${logged.date})`);
    }
  }
  assert.deepEqual(drift, [], `deals.json is behind the log:\n  ${drift.join("\n  ")}`);
});
