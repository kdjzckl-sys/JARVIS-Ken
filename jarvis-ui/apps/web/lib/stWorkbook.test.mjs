// Tests for stWorkbook.mjs (the redacted workbook export, as the desk uses it). Class C.
//   node --test lib/stWorkbook.test.mjs        (from jarvis-ui/apps/web)
import test from "node:test";
import assert from "node:assert/strict";
import path from "node:path";
import { fileURLToPath } from "node:url";
import {
  normalizeWorkbook, loadWorkbook, answerKeyFor, kbNotesFor, firmIntel, workbookQuestions, similarity, fmtKey, fmtFirm,
  EMPTY_WORKBOOK, MATCH_MIN,
} from "./stWorkbook.mjs";
import { qid, TOPIC_KEYS, GENERAL } from "./stDesk.mjs";

const here = path.dirname(fileURLToPath(import.meta.url));
const REPO = process.env.STDESK_REPO || path.resolve(here, "..", "..", "..", "..");

const RAW = {
  meta: { exported: "2026-11-06" },
  question_bank: [
    { col: "1", category: "Rates", difficulty: "2", question: "What is the DV01 of a 10-year Treasury and how do you hedge it?",
      what_they_re_testing: "bond math", a_strong_answer_hits: "P x modified duration x 1bp; hedge with futures", red_flags: "sign error" },
    { col: "2", category: "Fit", question: "Why sales and trading over banking?", a_strong_answer_hits: "real-time P&L" },
    { col: "3", category: "Fit", question: "Why sales and trading over banking?" }, // duplicate: dropped
    { col: "4", category: "Options" }, // no question: dropped
  ],
  rubric: [{ score: "8", meaning: "Offer-grade" }],
  banks: [
    { firm: "Goldman Sachs / GS", type: "Bulge", hq: "NYC", known_for_in_markets: "FICC", your_angle: "Hall Street Fund",
      smart_question_to_ask_interviewer: "How does the desk use the strats?", recent_context_verify_before_using: "Q3 record equities" },
  ],
  products: [{ asset_class: "Rates", product: "Treasury futures", key_risk_measure: "DV01, CTD switch" }],
  glossary: [{ term: "Convexity", meaning: "second-order price sensitivity to yield" }],
  formulas: [{ concept: "DV01", formula: "P x D_mod x 0.0001" }],
};

test("normalizeWorkbook: drops empty and duplicate questions, keeps keys, maps topics", () => {
  const wb = normalizeWorkbook(RAW);
  assert.equal(wb.questions.length, 2);
  const dv01 = wb.questions[0];
  assert.equal(dv01.id, qid(RAW.question_bank[0].question));
  assert.equal(dv01.topic, "duration-dv01");
  assert.equal(dv01.hits, "P x modified duration x 1bp; hedge with futures");
  assert.equal(wb.questions[1].topic, "why-st", "Fit -> why-st via the category map");
  assert.deepEqual(wb.questions.map((q) => q.rank), [1, 2]);
  assert.equal(wb.exported, "2026-11-06");
});
test("normalizeWorkbook: garbage in, empty workbook out", () => {
  assert.deepEqual(normalizeWorkbook(null), EMPTY_WORKBOOK);
  assert.equal(normalizeWorkbook({ question_bank: "nope" }).questions.length, 0);
});
test("answerKeyFor: exact id wins; similar text matches; unrelated text doesn't", () => {
  const wb = normalizeWorkbook(RAW);
  const id = wb.questions[0].id;
  assert.equal(answerKeyFor(wb, "anything", id).id, id);
  assert.equal(answerKeyFor(wb, "What's the DV01 of a 10-year Treasury, and how would you hedge it?")?.id, id);
  assert.equal(answerKeyFor(wb, "Walk me through a basis trade in crude oil futures"), null);
  assert.ok(MATCH_MIN >= 0.4, "the bar stays meaningful");
});
test("kbNotesFor: title matches outrank body matches; nothing for an empty or off-desk subject", () => {
  const wb = normalizeWorkbook(RAW);
  const notes = kbNotesFor(wb, "DV01 and convexity");
  assert.ok(notes.length >= 2);
  assert.ok(["DV01", "Convexity"].includes(notes[0].title), `top note ${notes[0].title}`);
  assert.equal(kbNotesFor(wb, "").length, 0);
  assert.equal(kbNotesFor(wb, "pasta recipes").length, 0);
});
test("firmIntel: exact, alias after '/', and word-boundary prefix; unknown is null", () => {
  const wb = normalizeWorkbook(RAW);
  assert.equal(firmIntel(wb, "Goldman Sachs / GS")?.firm, "Goldman Sachs / GS");
  assert.equal(firmIntel(wb, "GS")?.firm, "Goldman Sachs / GS");
  assert.equal(firmIntel(wb, "goldman")?.firm, "Goldman Sachs / GS");
  assert.equal(firmIntel(wb, "Gold"), null, "a partial word is not a match");
  assert.equal(firmIntel(wb, "Nonexistent Bank"), null);
  const f = fmtFirm(firmIntel(wb, "GS"));
  assert.match(f, /Recent context \(VERIFY before using\): Q3 record equities/);
  assert.match(f, /Smart question to ask: How does the desk use the strats\?/);
});
test("fmtKey carries the three answer-key fields", () => {
  const k = fmtKey(normalizeWorkbook(RAW).questions[0]);
  assert.match(k, /What they're testing: bond math/);
  assert.match(k, /A strong answer hits: P x modified duration/);
  assert.match(k, /Red flags: sign error/);
});
test("similarity is a proper Jaccard", () => {
  assert.equal(similarity("dv01 hedge", "dv01 hedge"), 1);
  assert.equal(similarity("", "dv01"), 0);
});
test("missing export file -> the empty workbook, never a throw", async () => {
  assert.deepEqual(await loadWorkbook(path.join(REPO, "does-not-exist")), EMPTY_WORKBOOK);
});

// ---------------------------------------------------------------- the live export (read-only)
test("live export: 83 questions with keys, 32 firms, KB rows; every question files under a known topic", async () => {
  const wb = await loadWorkbook(REPO);
  assert.ok(wb.questions.length >= 80, `questions ${wb.questions.length}`);
  assert.ok(wb.banks.length >= 30, `firms ${wb.banks.length}`);
  assert.ok(wb.kb.length >= 100, `kb rows ${wb.kb.length}`);
  assert.ok(wb.questions.filter((q) => q.hits).length / wb.questions.length > 0.9, "answer keys present");
  for (const q of wb.questions) assert.ok(TOPIC_KEYS.includes(q.topic) || q.topic === GENERAL, q.topic);
  assert.ok(firmIntel(wb, "Goldman Sachs") || firmIntel(wb, "Goldman"), "Goldman is in his firm intel");
  assert.ok(workbookQuestions(wb, "duration-dv01").length >= 1);
  const blob = JSON.stringify(wb.questions) + JSON.stringify(wb.banks);
  assert.ok(!/[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}/.test(blob), "no email reached the desk's export");
});
