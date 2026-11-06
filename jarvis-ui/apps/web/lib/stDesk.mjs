/**
 * stDesk: the S&T Interview Desk core. Pure logic plus the bank loader. Class C, no model.
 *
 * Bank: os/career/interview-lab/bank.json: 390 S&T interview questions harvested from public sources
 * by OUTCRY's learn.py, each with URLs and a rank by independent-source frequency (see that folder's
 * README for the honest frame: frequency is not probability). The desk QUIZZES from this bank instead of
 * letting a model invent questions, so every quiz question is one a real desk has been reported asking.
 *
 * Topics: the 14 S&T skills the desk teaches. Each maps onto bank questions by the bank's own concept
 * tags first, then by a text pattern, so every topic has real questions behind it (tested against the
 * live bank). The topic keys are the skill keys of the "st-interview" track in tracks.json, so a miss
 * on the desk shows up in the /learn HUD and /playground under the same skill.
 */
import { promises as fs } from "node:fs";
import path from "node:path";
import crypto from "node:crypto";

export const TRACK = "st-interview";
export const PASS_SCORE = 7; // the desk's bar for "correct" on the spaced-rep deck (8+ = offer-grade)
export const BANK_REL = path.join("os", "career", "interview-lab", "bank.json");

// Each topic: `strong` = an exact phrase that settles it outright (checked before concept tags, because the
// bank's tags are coarse: its one explicit put-call-parity question is tagged "dividends"); `concepts` =
// the bank's own tags; `re` = the broader pattern. topicOf() also falls back on the bank's category, then
// its desk, before "general" (see CATEGORY_TOPIC / DESK_TOPIC below).
export const TOPICS = [
  { key: "options-greeks", name: "Options & the greeks", desk: "equity-derivatives", strong: /\b(gamma|theta|vega)\b|\bthe greeks\b/i, concepts: ["greeks"], re: /\b(delta|gamma|theta|vega|greeks?|hedg\w*)\b/i, prereqs: [] },
  { key: "vol-skew", name: "Volatility & skew", desk: "equity-derivatives", strong: /implied vol|\bskew\b|vol smile|\bstraddle\b|\bstrangle\b/i, concepts: ["vol", "skew"], re: /\b(volatility|vol|smile|vix)\b/i, prereqs: ["options-greeks"] },
  { key: "put-call-parity", name: "Put-call parity & synthetics", desk: "equity-derivatives", strong: /put[- ]call parity|synthetic (long|short|stock|forward)/i, concepts: [], re: /\bconversion\b|\breversal\b|call spread|put spread|box spread/i, prereqs: ["options-greeks"] },
  { key: "market-making", name: "Market making & the bid-ask", desk: "cash-equities", strong: /bid[- ]ask|market[- ]mak/i, concepts: ["market-maker"], re: /market[- ]mak|bid[- ]ask|\binventory\b|\bmake (me )?a market\b|\bquote\b/i, prereqs: [] },
  { key: "delta-one-etf", name: "Delta one, ETFs & program trading", desk: "delta-one", strong: /delta[- ]one|program trad|etf creation|creation\/redemption|index arb/i, concepts: ["etf-create", "dividends"], re: /\betfs?\b|delta[- ]one|program trad|\bbasket\b|index arb|\bvwap\b|\btwap\b|securities lending/i, prereqs: ["market-making"] },
  { key: "duration-dv01", name: "Duration, DV01 & convexity", desk: "rates", strong: /\bdv01\b|\bpv01\b|modified duration|\bconvexity\b/i, concepts: ["duration", "convexity"], re: /\bduration\b|\bdv01\b|\bpv01\b|convexity|bond price/i, prereqs: [] },
  { key: "curve-fed", name: "The curve & the Fed", desk: "rates", strong: /yield curve|steepen|flatten|\bfomc\b|2s10s/i, concepts: ["curve", "fed"], re: /yield curve|steepen|flatten|invert|\bfed\b|\bfomc\b|rate (cut|hike)|treasur/i, prereqs: ["duration-dv01"] },
  { key: "swaps", name: "Swaps", desk: "rates", strong: /interest rate swaps?|\bsofr\b|swap spread/i, concepts: ["swap"], re: /\bswaps?\b|\bsofr\b|\blibor\b/i, prereqs: ["duration-dv01"] },
  { key: "futures-basis", name: "Futures, basis & carry", desk: "commodities", strong: /contango|backwardation|cost of carry|roll yield/i, concepts: ["futures-basis", "contango", "storage", "oil", "gold"], re: /contango|backwardation|\bbasis\b|\bfutures?\b|\bstorage\b|cost of carry|roll yield|\boil\b|\bgold\b/i, prereqs: [] },
  { key: "fx-drivers", name: "FX drivers & carry", desk: "fx", strong: /carry trade|interest rate parity/i, concepts: ["fx-drivers"], re: /\bfx\b|currenc|\bdollar\b|\byen\b|\beuro\b|carry trade|interest rate parity/i, prereqs: ["curve-fed"] },
  { key: "expected-value", name: "Expected value, odds & mental math", desk: "math", strong: /expected value/i, concepts: ["expected-value", "mental-math", "estimation"], re: /expected value|\bdice\b|\bdie\b|\bcoins?\b|\bcards?\b|probabilit|\bodds\b|\bbet\b|how many|\bestimate\b|what is \d/i, prereqs: [] },
  { key: "pitch-a-trade", name: "Pitching a trade or a stock", desk: "general-markets", concepts: ["pitch-trade", "pitch-stock"], re: /\bpitch\b|trade idea|stock you like|what would you (buy|short|trade)|position would you/i, prereqs: ["curve-fed"] },
  { key: "why-st", name: "Why S&T, why this desk, your story", desk: "fit", concepts: ["why-st", "why-firm", "resume"], re: /why (s&t|sales|trading|markets|this desk|our desk|this firm|our firm|this bank)|walk me through your resume|tell me about yourself/i, prereqs: [] },
  { key: "sales-vs-trading", name: "Sales vs trading", desk: "fit", concepts: [], re: /sales (or|vs\.?|versus) trading|salesperson|\bclients?\b|\bsales\b/i, prereqs: ["why-st"] },
  // Basic technicals (Kenneth, 2026-11-06: "anything related to S&T and basic technicals"). They come LAST
  // and carry no `strong` phrase on purpose: a desk question that mentions "call option" or "present value"
  // must still file under its desk topic, so the basics only catch what no desk topic claimed.
  { key: "accounting-basics", group: "basics", name: "Accounting & the three statements", desk: "general-markets", concepts: [], re: /three (financial )?statements|income statement|balance sheet|cash flow statement|\bdepreciation\b|working capital|\baccounting\b|\bebitda\b|net income|free cash flow/i, prereqs: [] },
  { key: "valuation-basics", group: "basics", name: "Valuation: EV, multiples & DCF intuition", desk: "general-markets", concepts: [], re: /enterprise value|\bdcf\b|discounted cash flow|\bp\/e\b|\bmultiples?\b|\bvaluation\b|\bwacc\b|cost of capital|undervalued|overvalued/i, prereqs: ["accounting-basics"] },
  { key: "bond-basics", group: "basics", name: "Bond math & time value", desk: "rates", concepts: [], re: /time value of money|yield to maturity|\bytm\b|present value|\bcoupon\b|\bbonds?\b|discount rate|\bcompound/i, prereqs: [] },
  { key: "options-basics", group: "basics", name: "Options basics: calls, puts & payoffs", desk: "equity-derivatives", concepts: [], re: /call option|put option|\bpayoffs?\b|in[- ]the[- ]money|out[- ]of[- ]the[- ]money|\bstrike\b|\bpremium\b|\boptions?\b|\bexpir/i, prereqs: [] },
  { key: "macro-basics", group: "basics", name: "Macro: inflation, jobs, GDP & central banks", desk: "general-markets", concepts: [], re: /\bcpi\b|\bppi\b|non[- ]?farm|payrolls|jobs report|\binflation\b|\bgdp\b|unemployment|recession|\bqe\b|\bqt\b|central bank|\becb\b|\bboj\b/i, prereqs: [] },
  { key: "credit-basics", group: "basics", name: "Credit: spreads, ratings & CDS", desk: "credit", concepts: [], re: /\bcds\b|credit default swap|credit spread|high[- ]yield|investment[- ]grade|\bdefault\b|\bratings?\b|\bjunk\b/i, prereqs: ["bond-basics"] },
];
for (const t of TOPICS) if (!t.group) t.group = t.desk === "fit" ? "fit" : "desk";
export const GROUPS = [
  { key: "desk", name: "S&T desks & markets" },
  { key: "basics", name: "Basic technicals" },
  { key: "fit", name: "Fit" },
];
export const TOPIC_KEYS = TOPICS.map((t) => t.key);
export const GENERAL = "general";
export const CATEGORIES = ["technical", "markets", "desk-scenario", "trade-pitch", "math", "brainteaser", "fit"];
export const DESKS = ["rates", "equity-derivatives", "cash-equities", "delta-one", "commodities", "general-markets", "fx", "credit"];

const ID_RE = /^st-[0-9a-f]{10}$/;
export const isQid = (s) => typeof s === "string" && ID_RE.test(s);

/** Stable id for a question: whitespace- and case-insensitive. */
export function qid(text) {
  const norm = String(text || "").trim().toLowerCase().replace(/\s+/g, " ");
  return "st-" + crypto.createHash("sha1").update(norm).digest("hex").slice(0, 10);
}

/** Where an unmatched question goes by the bank's category, then by its desk. */
export const CATEGORY_TOPIC = { fit: "why-st", math: "expected-value", brainteaser: "expected-value", "trade-pitch": "pitch-a-trade" };
export const DESK_TOPIC = {
  "equity-derivatives": "options-greeks", rates: "curve-fed", commodities: "futures-basis", fx: "fx-drivers",
  "delta-one": "delta-one-etf", "cash-equities": "market-making", fit: "why-st", math: "expected-value", brainteaser: "expected-value",
  credit: "credit-basics",
};

/**
 * The topic a bank question belongs to. Precedence: an exact phrase (`strong`), the bank's concept tags,
 * the broader pattern, the bank's category, the bank's desk, else "general".
 */
export function topicOf(question, concepts, category, desk) {
  const q = String(question || "");
  const cs = new Set(Array.isArray(concepts) ? concepts : []);
  for (const t of TOPICS) if (t.strong && t.strong.test(q)) return t.key;
  for (const t of TOPICS) if (t.concepts.some((c) => cs.has(c))) return t.key;
  for (const t of TOPICS) if (t.re.test(q)) return t.key;
  if (category && CATEGORY_TOPIC[category]) return CATEGORY_TOPIC[category];
  if (desk && DESK_TOPIC[desk]) return DESK_TOPIC[desk];
  return GENERAL;
}

/** Normalize the raw bank file into desk items. Rows without a question are dropped. */
export function normalizeBank(raw) {
  const rows = Array.isArray(raw) ? raw : raw && Array.isArray(raw.questions) ? raw.questions : [];
  const out = [];
  const seen = new Set();
  for (const r of rows) {
    const q = typeof r?.q === "string" ? r.q.trim() : "";
    if (!q) continue;
    const id = qid(q);
    if (seen.has(id)) continue;
    seen.add(id);
    const concepts = Array.isArray(r.concepts) ? r.concepts.filter((c) => typeof c === "string") : [];
    const urls = Array.isArray(r.urls) ? r.urls.filter((u) => typeof u === "string") : [];
    const desk = typeof r.desk === "string" ? r.desk : "general-markets";
    const category = typeof r.category === "string" ? r.category : "technical";
    out.push({
      id,
      q,
      desk,
      category,
      rank: Number.isFinite(Number(r.rank)) && Number(r.rank) > 0 ? Number(r.rank) : rows.length,
      concepts,
      sources: urls.length || (Number.isFinite(Number(r.sources)) ? Number(r.sources) : 0),
      reported: Number(r.reported_asked) || 0,
      urls: urls.slice(0, 3),
      topic: topicOf(q, concepts, category, desk),
    });
  }
  return out.sort((a, b) => a.rank - b.rank);
}

let cache = null;
/** Load + normalize the bank under `root`, cached by mtime so a rebuilt bank is picked up without a restart. */
export async function loadBank(root) {
  const file = path.join(root, BANK_REL);
  const st = await fs.stat(file);
  if (cache && cache.file === file && cache.mtimeMs === st.mtimeMs) return cache.items;
  const items = normalizeBank(JSON.parse((await fs.readFile(file, "utf8")).replace(/^﻿/, "")));
  cache = { file, mtimeMs: st.mtimeMs, items };
  return items;
}

/** Filter bank items. Any filter left empty or "all" is ignored. */
export function filterBank(items, { category, desk, topic } = {}) {
  const on = (v) => typeof v === "string" && v && v !== "all";
  return items.filter(
    (it) =>
      (!on(category) || it.category === category) &&
      (!on(desk) || it.desk === desk) &&
      (!on(topic) || it.topic === topic),
  );
}

/**
 * Pick one item, weighted toward the top of the rank (weight 1/sqrt(rank)), skipping `exclude` ids.
 * If everything is excluded, the exclusion is dropped rather than returning nothing.
 */
export function pickQuestion(items, { exclude, rng = Math.random } = {}) {
  if (!items.length) return null;
  const ex = exclude instanceof Set ? exclude : new Set(Array.isArray(exclude) ? exclude : []);
  let pool = items.filter((it) => !ex.has(it.id));
  if (!pool.length) pool = items;
  const weights = pool.map((it) => 1 / Math.sqrt(Math.max(1, it.rank)));
  const total = weights.reduce((s, w) => s + w, 0);
  let x = rng() * total;
  for (let i = 0; i < pool.length; i++) {
    x -= weights[i];
    if (x < 0) return pool[i];
  }
  return pool[pool.length - 1];
}

/** The top-ranked real questions for a topic: how the desk actually asks it. */
export function realQuestionsFor(items, topic, n = 3) {
  return items.filter((it) => it.topic === topic).slice(0, n);
}

/** A free-text subject, made safe to put in a prompt: no fence tags or control chars, one line, capped. */
export function cleanSubject(s) {
  return String(s || "")
    .replace(/<\/?context>/gi, "")
    .replace(/[\u0000-\u001f\u007f]/g, " ")
    .replace(/\s+/g, " ")
    .trim()
    .slice(0, 120);
}

const STOP = new Set(
  ("the and for with what how why does did do work works explain about into from that this are you your can when which who its " +
    "is an of to in on me my we teach learn basics basic make mean means between vs versus difference walk through tell describe " +
    "think would could should move moves happen happens affect affects impact really actually").split(" "),
);
const SHORT_KEEP = new Set(["fx", "ev", "pe", "qe", "qt"]);
const tokenize = (s) =>
  [...new Set(String(s || "").toLowerCase().match(/[a-z0-9&/]+/g) || [])].filter(
    (w) => !STOP.has(w) && (w.length >= 3 || SHORT_KEEP.has(w) || (w.length === 2 && /\d/.test(w))),
  );
const wordRe = (w) => new RegExp(`(^|[^a-z0-9])${w.replace(/[.*+?^${}()|[\]\\/]/g, "\\$&")}([^a-z0-9]|$)`);

// Document frequency per bank, so words that appear everywhere ("trading", "options") can't carry a match.
const dfCache = new WeakMap();
function docFreq(items) {
  let df = dfCache.get(items);
  if (!df) {
    df = new Map();
    for (const it of items) for (const w of tokenize(it.q)) df.set(w, (df.get(w) || 0) + 1);
    dfCache.set(items, df);
  }
  return df;
}
export const COMMON_SHARE = 0.06; // a word in more than 6% of bank questions is too common to match on

/**
 * Real bank questions related to a free-text subject ("repo", "how do CDS work", "the three statements").
 * Stopwords and bank-common words are dropped; a one- or two-word subject must match every remaining word,
 * a longer one at least 60% of them. Ties go to more words matched, then the higher-ranked question. If
 * that finds fewer than n, fill from the topic the subject itself maps to. An off-desk subject finds nothing.
 */
export function relatedQuestions(items, subject, n = 3) {
  const df = docFreq(items);
  const cap = Math.max(3, items.length * COMMON_SHARE);
  const words = tokenize(subject).filter((w) => (df.get(w) || 0) <= cap);
  const out = [];
  if (words.length) {
    const need = words.length <= 2 ? words.length : Math.ceil(words.length * 0.6);
    const res = words.map(wordRe);
    const scored = [];
    for (const it of items) {
      const q = it.q.toLowerCase();
      const hits = res.filter((r) => r.test(q)).length;
      if (hits >= need) scored.push({ it, hits });
    }
    scored.sort((a, b) => b.hits - a.hits || a.it.rank - b.it.rank);
    out.push(...scored.slice(0, n).map((s) => s.it));
  }
  if (out.length < n) {
    const topic = topicOf(subject, []);
    if (topic !== GENERAL) for (const it of realQuestionsFor(items, topic, n)) if (out.length < n && !out.includes(it)) out.push(it);
  }
  return out;
}

/** One or two top-ranked candidates per category, for grounding a mock superday. */
export function mockCandidates(items, perCategory = 2, exclude = []) {
  const ex = new Set(exclude.map((s) => String(s).trim().toLowerCase()));
  const out = [];
  for (const cat of CATEGORIES) {
    out.push(...items.filter((it) => it.category === cat && !ex.has(it.q.toLowerCase())).slice(0, perCategory));
  }
  return out;
}

/** "**Score: 7/10**", "Score 6.5 / 10", "score: 8 out of 10" -> number in [0,10], else null. */
export function parseScore(text) {
  const m = String(text || "").match(/score\s*[:=]?\s*\**\s*(\d{1,2}(?:\.\d+)?)\s*\**\s*(?:\/|out of)\s*10/i);
  if (!m) return null;
  const n = Number(m[1]);
  return Number.isFinite(n) ? Math.max(0, Math.min(10, n)) : null;
}

/** Text of a bold-labelled section ("**Model answer**" ...) up to the next bold label, capped. */
export function parseSection(text, label, cap = 700) {
  const s = String(text || "");
  const esc = label.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
  const start = s.match(new RegExp(`\\*\\*\\s*${esc}\\s*:?\\s*\\*\\*\\s*[:—–-]?\\s*`, "i"));
  if (!start || start.index === undefined) return "";
  const rest = s.slice(start.index + start[0].length);
  const end = rest.search(/\n\s*(?:[-*]\s*)?\*\*[A-Z][^*\n]{1,40}\*\*/);
  return (end >= 0 ? rest.slice(0, end) : rest).trim().slice(0, cap);
}

/** The check question at the end of a lesson ("**Check:** ..."). */
export function parseCheck(lesson) {
  const m = String(lesson || "").match(/\*\*\s*Check\s*:?\s*\*\*\s*:?\s*([\s\S]+?)\s*$/i);
  return m ? m[1].trim().slice(0, 600) : "";
}

/** Due cards on the desk's track, oldest due first, then most-missed. */
export function dueCards(cards, today, track = TRACK) {
  return cards
    .filter((c) => c && c.track === track && typeof c.due === "string" && c.due <= today)
    .sort((a, b) => (a.due < b.due ? -1 : a.due > b.due ? 1 : (b.misses || 0) - (a.misses || 0)));
}

/** The tracks.json entry for the desk (registered once; kept here so the two can't drift). */
export function trackDef(created) {
  return {
    track: TRACK,
    title: "S&T Interview",
    status: "active",
    created,
    skills: [
      ...TOPICS.map((t) => ({ key: t.key, name: t.name, prereqs: t.prereqs, hardest: false })),
      { key: GENERAL, name: "General markets questions", prereqs: [], hardest: false },
    ],
  };
}
