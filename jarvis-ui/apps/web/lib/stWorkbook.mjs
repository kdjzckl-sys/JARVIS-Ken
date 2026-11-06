/**
 * stWorkbook: the interview half of Kenneth's S&T recruiting workbook, for the Interview Desk. Class C, no model.
 *
 * Source: os/career/interview-lab/workbook.json, written by os/career/interview-lab/export_workbook.py. That
 * exporter reads an ALLOWLIST of interview tabs only (Question Bank, Rubric, Banks - Interview Intel, KB tabs),
 * never the recruiting tabs, and passes every string through the Muse egress filter (other people's names,
 * emails and phones redacted). This module never opens the .xlsx. The desk's model is third-party, so the
 * export, not the workbook, is the boundary.
 *
 * What the desk does with it:
 *   - grading: a question that matches one of his 83 hand-written questions is graded against its answer key
 *     ("what they're testing", "a strong answer hits", "red flags") and his rubric
 *   - teaching: lessons get his own KB rows (products, formulas, glossary, seats, calendar, trader types)
 *   - quiz: "my workbook" is a question source of its own
 *   - mock: a named target firm brings its intel (known for, unique things to say, culture, his angle)
 */
import { promises as fs } from "node:fs";
import path from "node:path";
import { qid, topicOf } from "./stDesk.mjs";

export const WORKBOOK_REL = path.join("os", "career", "interview-lab", "workbook.json");
export const MATCH_MIN = 0.5; // token-set similarity needed to treat a quiz question as one of his workbook questions

// Workbook categories -> the bank's category/desk, so topicOf() can file his questions under the same 20 topics.
const WB_MAP = {
  fit: { category: "fit" },
  math: { category: "math" },
  options: { desk: "equity-derivatives" },
  rates: { desk: "rates" },
  commodities: { desk: "commodities" },
  fx: { desk: "fx" },
  equities: { desk: "cash-equities" },
  credit: { desk: "credit" },
};
const KB_KINDS = [
  ["seats", "seat"],
  ["products", "product"],
  ["trader_types", "trader type"],
  ["calendar", "data calendar"],
  ["formulas", "formula"],
  ["glossary", "glossary"],
  ["firm_notes", "firm note"],
];

const STOP = new Set(
  "the and for with what how why does did do work works explain about into from that this are you your can when which who its is an of to in on me my we teach learn basics basic make mean means between vs versus difference walk through tell describe would could should".split(" "),
);
export const tokens = (s) =>
  new Set((String(s || "").toLowerCase().match(/[a-z0-9&/]+/g) || []).filter((w) => !STOP.has(w) && (w.length >= 3 || /\d/.test(w) || ["fx", "ev", "pe"].includes(w))));
const str = (v) => (typeof v === "string" ? v.trim() : typeof v === "number" ? String(v) : "");
const pick = (r, ...ks) => {
  for (const k of ks) if (str(r?.[k])) return str(r[k]);
  return "";
};
const norm = (s) => String(s || "").toLowerCase().replace(/[^a-z0-9& ]+/g, " ").replace(/\s+/g, " ").trim();

export const EMPTY_WORKBOOK = Object.freeze({ exported: null, questions: [], rubric: [], banks: [], kb: [] });

/** Normalize the exporter's JSON into the shapes the desk uses. Unknown or missing tabs become empty lists. */
export function normalizeWorkbook(raw) {
  if (!raw || typeof raw !== "object") return EMPTY_WORKBOOK;
  const questions = [];
  const seen = new Set();
  for (const r of Array.isArray(raw.question_bank) ? raw.question_bank : []) {
    const q = pick(r, "question");
    if (!q) continue;
    const id = qid(q);
    if (seen.has(id)) continue;
    seen.add(id);
    const category = pick(r, "category");
    const m = WB_MAP[category.toLowerCase()] || {};
    questions.push({
      id,
      q,
      category,
      difficulty: pick(r, "difficulty"),
      testing: pick(r, "what_they_re_testing", "what_they_are_testing"),
      hits: pick(r, "a_strong_answer_hits"),
      redFlags: pick(r, "red_flags"),
      mine: pick(r, "your_answer"),
      topic: topicOf(q, [], m.category, m.desk),
      rank: questions.length + 1, // workbook order, so stDesk.pickQuestion / relatedQuestions work on these too
      sources: 0,
    });
  }
  const banks = (Array.isArray(raw.banks) ? raw.banks : [])
    .map((r) => ({
      firm: pick(r, "firm"),
      target: pick(r, "target"),
      type: pick(r, "type"),
      hq: pick(r, "hq"),
      knownFor: pick(r, "known_for_in_markets"),
      unique: pick(r, "unique_things_to_say"),
      recent: Object.keys(r || {}).filter((k) => k.startsWith("recent_context")).map((k) => str(r[k])).find(Boolean) || "",
      culture: pick(r, "interview_culture"),
      angle: pick(r, "your_angle"),
      smartQuestion: Object.keys(r || {}).filter((k) => k.startsWith("smart_question")).map((k) => str(r[k])).find(Boolean) || "",
    }))
    .filter((b) => b.firm);
  const kb = [];
  for (const [key, kind] of KB_KINDS) {
    for (const r of Array.isArray(raw[key]) ? raw[key] : []) {
      const vals = Object.entries(r || {}).filter(([, v]) => str(v));
      if (!vals.length) continue;
      const title = str(vals[0][1]);
      const text = vals.slice(1).map(([k, v]) => `${k.replace(/_/g, " ")}: ${str(v)}`).join("; ");
      kb.push({ kind, title, text, titleTokens: tokens(title), allTokens: tokens(`${title} ${text}`) });
    }
  }
  const rubric = (Array.isArray(raw.rubric) ? raw.rubric : [])
    .map((r) => Object.values(r || {}).map(str).filter(Boolean).join(" | "))
    .filter(Boolean);
  return { exported: str(raw.meta?.exported) || null, questions, rubric, banks, kb };
}

let cache = null;
/** Load the export under `root`, cached by mtime. A missing export is an empty workbook, never an error. */
export async function loadWorkbook(root) {
  const file = path.join(root, WORKBOOK_REL);
  let st;
  try {
    st = await fs.stat(file);
  } catch {
    return EMPTY_WORKBOOK;
  }
  if (cache && cache.file === file && cache.mtimeMs === st.mtimeMs) return cache.wb;
  let wb = EMPTY_WORKBOOK;
  try {
    wb = normalizeWorkbook(JSON.parse((await fs.readFile(file, "utf8")).replace(/^﻿/, "")));
  } catch {
    wb = EMPTY_WORKBOOK;
  }
  cache = { file, mtimeMs: st.mtimeMs, wb };
  return wb;
}

/** Jaccard similarity of two token sets. */
export function similarity(a, b) {
  const A = a instanceof Set ? a : tokens(a);
  const B = b instanceof Set ? b : tokens(b);
  if (!A.size || !B.size) return 0;
  let inter = 0;
  for (const w of A) if (B.has(w)) inter++;
  return inter / (A.size + B.size - inter);
}

/** His workbook question for this text: an exact id match, else the most similar one at or above MATCH_MIN. */
export function answerKeyFor(wb, questionText, id) {
  if (id) {
    const exact = wb.questions.find((x) => x.id === id);
    if (exact) return exact;
  }
  const T = tokens(questionText);
  let best = null;
  let bestScore = 0;
  for (const x of wb.questions) {
    const s = similarity(T, tokens(x.q));
    if (s > bestScore) {
      best = x;
      bestScore = s;
    }
  }
  return bestScore >= MATCH_MIN ? best : null;
}

/** His KB rows most relevant to a topic or subject: a title match counts 3, a body match 1. */
export function kbNotesFor(wb, text, n = 6) {
  const T = tokens(text);
  if (!T.size) return [];
  return wb.kb
    .map((e) => {
      let s = 0;
      for (const w of T) {
        if (e.titleTokens.has(w)) s += 3;
        else if (e.allTokens.has(w)) s += 1;
      }
      return { e, s };
    })
    .filter((x) => x.s > 0)
    .sort((a, b) => b.s - a.s)
    .slice(0, n)
    .map((x) => x.e);
}

/** One firm's intel by name: exact (normalized) first, then a word-boundary prefix ("Goldman" -> "Goldman Sachs"). */
export function firmIntel(wb, name) {
  const n = norm(name);
  if (!n) return null;
  return (
    wb.banks.find((b) => norm(b.firm) === n) ||
    wb.banks.find((b) => norm(b.firm).startsWith(n + " ") || b.firm.split("/").map(norm).some((p) => p === n)) ||
    null
  );
}

/** Workbook questions for a topic (or all), in workbook order. */
export function workbookQuestions(wb, topic) {
  return topic ? wb.questions.filter((x) => x.topic === topic) : wb.questions.slice();
}

export const fmtKey = (k) =>
  [`Question: ${k.q}`, k.testing && `What they're testing: ${k.testing}`, k.hits && `A strong answer hits: ${k.hits}`, k.redFlags && `Red flags: ${k.redFlags}`]
    .filter(Boolean)
    .join("\n");
export const fmtNote = (e) => `- [${e.kind}] ${e.title}${e.text ? `: ${e.text}` : ""}`.slice(0, 320);
export const fmtFirm = (b) =>
  [
    `Firm: ${b.firm}${b.type ? ` (${b.type}${b.hq ? `, ${b.hq}` : ""})` : ""}`,
    b.knownFor && `Known for in markets: ${b.knownFor}`,
    b.unique && `Unique things to say: ${b.unique}`,
    b.recent && `Recent context (VERIFY before using): ${b.recent}`,
    b.culture && `Interview / culture: ${b.culture}`,
    b.angle && `Kenneth's angle: ${b.angle}`,
    b.smartQuestion && `Smart question to ask: ${b.smartQuestion}`,
  ]
    .filter(Boolean)
    .join("\n");
