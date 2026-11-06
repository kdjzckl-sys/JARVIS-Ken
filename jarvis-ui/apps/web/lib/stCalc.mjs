/**
 * stCalc: exact finance arithmetic for the S&T Interview Desk and Kenny's /markets. Class C, no model.
 *
 * Kenneth, 2026-11-06, chose "fast model + calculator": the desk's free model (diffusiongemma-26b) scored 7/10
 * on ANVIL's finance bench (put-call parity wrong both runs; a convexity add-back wrong by 10x in a live lesson),
 * and the 10/10 models only got there by spending 10-20 s thinking. So the standard formulas are computed HERE
 * and the model is told to use the numbers verbatim and explain them.
 *
 * Three uses:
 *   1. workedExample(topic): the lesson's worked example, computed, for the formula topics
 *   2. practiceFor(topic, n): a templated practice question whose exact answer is known
 *   3. solve(text): parse a real question's inputs and compute the exact answer, or return null.
 *      It FAILS CLOSED: if any input it needs is missing or ambiguous, it returns null, and the desk says
 *      nothing rather than guess. A wrong "exact" number would be worse than none.
 *
 * Families: put-call parity (and the arbitrage when both legs are quoted), duration / DV01 / convexity, and
 * expected value (a two-outcome bet, two-dice sums, a fair die, a die with re-rolls). Conventions are reported,
 * never hidden: parity gives continuous AND annual discounting unless the question names one.
 */

const r2 = (x) => Math.round(x * 100) / 100;
const r4 = (x) => Math.round(x * 10000) / 10000;
const money = (x) => {
  const v = r2(Math.abs(x));
  const s = v.toLocaleString("en-US", { minimumFractionDigits: Number.isInteger(v) ? 0 : 2, maximumFractionDigits: 2 });
  return `${x < 0 ? "-" : ""}$${s}`;
};
const num = (x, d = 4) => {
  const v = Math.round(x * 10 ** d) / 10 ** d;
  return v.toLocaleString("en-US", { maximumFractionDigits: d });
};

/* ------------------------------------------------------------------ the formulas */

/** Discount factor for rate r (decimal) over T years. */
export function df(r, T, comp) {
  if (comp === "continuous") return Math.exp(-r * T);
  if (comp === "simple") return 1 / (1 + r * T);
  return 1 / Math.pow(1 + r, T); // annual
}

/**
 * Put-call parity on a non-dividend stock: C - P = S - K x DF. Solves the missing leg for each convention.
 * With both legs quoted, reports the mispricing and the arbitrage trade instead.
 */
export function parity({ S, K, T, r, C, P }) {
  const comps = r === 0 ? ["none"] : ["continuous", "annual"];
  const rows = comps.map((comp) => {
    const d = r === 0 ? 1 : df(r, T, comp);
    const pvK = K * d;
    const row = { comp, df: d, pvK };
    if (C !== undefined && P === undefined) row.put = C - S + pvK;
    if (P !== undefined && C === undefined) row.call = P + S - pvK;
    if (C !== undefined && P !== undefined) {
      row.lhs = C - P; // what the market says C - P is
      row.rhs = S - pvK; // what parity says it should be
      row.gap = row.lhs - row.rhs; // > 0: call rich vs put -> conversion
    }
    return row;
  });
  return { kind: "parity", inputs: { S, K, T, r, C, P }, rows };
}

/** Duration / DV01 / convexity for a yield move of dyBp basis points (+ = yields up). mv optional. */
export function bondMove({ mv, modDur, convexity, dyBp }) {
  const dy = dyBp / 10000;
  const pctDur = -modDur * dy; // fraction of value
  const pctCvx = convexity !== undefined ? 0.5 * convexity * dy * dy : 0;
  const out = { kind: "bond", inputs: { mv, modDur, convexity, dyBp }, pctDur, pctCvx, pctTotal: pctDur + pctCvx };
  if (mv !== undefined) {
    out.dv01 = mv * modDur * 0.0001;
    out.durChange = mv * pctDur;
    out.cvxAdj = mv * pctCvx;
    out.total = out.durChange + out.cvxAdj;
  }
  return out;
}

/** Expected value of a discrete bet: outcomes [{ p, x }], probabilities must sum to 1. */
export function expectedValue(outcomes) {
  const ps = outcomes.reduce((s, o) => s + o.p, 0);
  if (Math.abs(ps - 1) > 1e-9) throw new Error(`probabilities sum to ${ps}, not 1`);
  return { kind: "ev", outcomes, ev: outcomes.reduce((s, o) => s + o.p * o.x, 0) };
}

/** P(sum of `dice` fair six-sided dice = total), as a count over 6^dice. */
export function diceSum(dice, total) {
  let ways = [1];
  for (let i = 0; i < dice; i++) {
    const next = new Array(ways.length + 6).fill(0);
    ways.forEach((w, s) => {
      for (let f = 1; f <= 6; f++) next[s + f] += w;
    });
    ways = next;
  }
  const count = ways[total] || 0;
  const of = 6 ** dice;
  return { kind: "dice", dice, total, count, of, p: count / of };
}

/** EV of a fair n-sided die paying the face, with `rerolls` optional re-rolls played optimally. */
export function dieValue(n = 6, rerolls = 0) {
  let v = (n + 1) / 2; // no re-rolls left: take what you roll
  const steps = [v];
  for (let i = 0; i < rerolls; i++) {
    let s = 0;
    for (let f = 1; f <= n; f++) s += Math.max(f, v); // keep f if it beats the value of rolling on
    v = s / n;
    steps.push(v);
  }
  return { kind: "die", n, rerolls, ev: v, steps };
}

/* ------------------------------------------------------------------ parsing real questions */

const NUM = String.raw`\$?\s*(\d+(?:,\d{3})*(?:\.\d+)?)`;
const toNum = (s) => Number(String(s).replace(/,/g, ""));
const SCALE = { thousand: 1e3, k: 1e3, million: 1e6, mm: 1e6, m: 1e6, billion: 1e9, bn: 1e9, b: 1e9 };

/** Years from "1-year", "90-day", "6 month", "3m" (months only with a word). null when absent. */
export function parseTenor(text) {
  const m = String(text).match(/(\d+(?:\.\d+)?)\s*[- ]?\s*(years?|yrs?|months?|days?)\b/i);
  if (!m) return null;
  const n = Number(m[1]);
  const unit = m[2].toLowerCase();
  if (unit.startsWith("y")) return n;
  if (unit.startsWith("m")) return n / 12;
  return n / 365;
}

/** Rate as a decimal, plus a compounding hint. "zero rates" -> 0. null when absent. */
export function parseRate(text) {
  const t = String(text);
  if (/\bzero (interest )?rates?\b|\brates? (are|of|at) zero\b|\br\s*=\s*0\b|\bno interest\b/i.test(t)) return { r: 0, comp: "none" };
  const m = t.match(/(\d+(?:\.\d+)?)\s*%/);
  if (!m) return null;
  const comp = /continuous/i.test(t) ? "continuous" : /annual|annually|annualised|annualized|\bp\.?a\b/i.test(t) ? "annual" : null;
  return { r: Number(m[1]) / 100, comp };
}

/**
 * Parity inputs from a question. Numbers that are tenors ("1-year", "90-day") or rates ("5%") are removed
 * first; a number next to "strike" is K; each remaining number goes to the nearest preceding call / put /
 * stock word. "ATM" sets K = S. Returns null unless S, K and at least one option leg are all found, plus a
 * rate (and a tenor whenever the rate isn't zero).
 */
export function parseParity(text) {
  const t = String(text);
  if (!/\bcall\b/i.test(t) || !/\bput\b/i.test(t)) return null;
  const rate = parseRate(t);
  const T = parseTenor(t);
  let s = t
    .replace(/(\d+(?:\.\d+)?)\s*[- ]?\s*(years?|yrs?|months?|days?)\b/gi, " TENOR ")
    .replace(/(\d+(?:\.\d+)?)\s*%/g, " RATE ");
  let K;
  const kAfter = s.match(new RegExp(String.raw`strike(?:\s+price)?(?:\s+(?:of|at|is))?\s*[:=]?\s*${NUM}`, "i"));
  const kBefore = s.match(new RegExp(String.raw`${NUM}\s*[- ]?\s*strike`, "i"));
  if (kBefore) {
    K = toNum(kBefore[1]);
    s = s.replace(kBefore[0], " STRIKE ");
  } else if (kAfter) {
    K = toNum(kAfter[1]);
    s = s.replace(kAfter[0], " STRIKE ");
  }
  const found = {};
  const re = /\b(call|put|stock|spot|underlying|share)s?\b|\$?\s*(\d+(?:,\d{3})*(?:\.\d+)?)/gi;
  let last = null;
  let m;
  while ((m = re.exec(s))) {
    if (m[1]) {
      const w = m[1].toLowerCase();
      last = w === "call" ? "C" : w === "put" ? "P" : "S";
      continue;
    }
    if (last && found[last] === undefined) found[last] = toNum(m[2]);
  }
  const S = found.S;
  if (K === undefined && /\bATM\b|at[- ]the[- ]money/i.test(t) && S !== undefined) K = S;
  const C = found.C;
  const P = found.P;
  if (S === undefined || K === undefined || (C === undefined && P === undefined) || !rate) return null;
  if (rate.r !== 0 && T === null) return null;
  return { S, K, T: T ?? 0, r: rate.r, comp: rate.comp, C, P };
}

/** Bond-move inputs. Needs a (modified) duration and a bp or % yield move with a direction. mv / convexity optional. */
export function parseBondMove(text) {
  const t = String(text);
  const d = t.match(/(?:modified\s+)?duration(?:\s+(?:of|is))?\s*[:=]?\s*(\d+(?:\.\d+)?)/i);
  if (!d) return null;
  const bp = t.match(/(\d+(?:\.\d+)?)\s*(?:bp|bps|basis[- ]points?)\b/i);
  const pct = t.match(/yields?[^.%\d]{0,25}?(?:by\s+)?(\d+(?:\.\d+)?)\s*%/i);
  let dyBp = bp ? Number(bp[1]) : pct ? Number(pct[1]) * 100 : null;
  if (dyBp === null) return null;
  const up = /\b(rise|rises|rose|up|increase|increases|higher|sell[- ]?off)\b/i.test(t);
  const down = /\b(fall|falls|fell|drop|drops|down|decline|declines|lower|rally|rallies)\b/i.test(t);
  if (up === down) return null; // no direction, or both: ambiguous, fail closed
  if (down) dyBp = -dyBp;
  const c = t.match(/convexity(?:\s+(?:of|is))?\s*[:=]?\s*(\d+(?:\.\d+)?)/i);
  const mvm = t.match(new RegExp(String.raw`${NUM}\s*(thousand|million|billion|mm|bn|k|m|b)?\b(?=[^.]*\b(?:position|market value|par|notional|portfolio|book|bond)\b)`, "i"));
  let mv;
  if (mvm) mv = toNum(mvm[1]) * (mvm[2] ? SCALE[mvm[2].toLowerCase()] : 1);
  if (mv !== undefined && mv < 1000) mv = undefined; // "a bond with duration 7" is not a $7 position
  return { modDur: Number(d[1]), dyBp, convexity: c ? Number(c[1]) : undefined, mv };
}

/** EV inputs: "p% heads, win $X ..., lose $Y ..." (two outcomes); "N dice ... total of S"; a fair die. */
export function parseEV(text) {
  const t = String(text);
  const dice = t.match(/\b(two|three|2|3)\s+dice\b[^.?]*?\b(?:total|sum)\s+(?:of\s+)?(\d+)/i);
  if (dice) return { kind: "dice", dice: { two: 2, three: 3, 2: 2, 3: 3 }[dice[1].toLowerCase()], total: Number(dice[2]) };
  const p = t.match(/(\d+(?:\.\d+)?)\s*%\s*(?:chance of\s+)?heads/i);
  const win = t.match(new RegExp(String.raw`win\s+${NUM}`, "i"));
  const lose = t.match(new RegExp(String.raw`lose\s+${NUM}`, "i"));
  if (p && win && lose) {
    const ph = Number(p[1]) / 100;
    const headsWins = /win[^.]*?heads/i.test(t) || !/win[^.]*?tails/i.test(t);
    return headsWins
      ? { kind: "ev", outcomes: [{ p: ph, x: toNum(win[1]) }, { p: 1 - ph, x: -toNum(lose[1]) }] }
      : { kind: "ev", outcomes: [{ p: 1 - ph, x: toNum(win[1]) }, { p: ph, x: -toNum(lose[1]) }] };
  }
  if (/\b(?:fair\s+)?(?:six[- ]sided\s+)?die\b[^.?]*\bpays?\b[^.?]*\b(?:face|number|value)\b/i.test(t)) {
    const rr = t.match(/\b(one|two|1|2)\s+re-?rolls?\b|\bre-?roll\s+(once|twice)\b/i);
    const k = rr ? { one: 1, two: 2, 1: 1, 2: 2, once: 1, twice: 2 }[(rr[1] || rr[2]).toLowerCase()] : 0;
    return { kind: "die", n: 6, rerolls: k };
  }
  return null;
}

/* ------------------------------------------------------------------ explaining the numbers */

function parityLines(res, comp) {
  const { S, K, T, r, C, P } = res.inputs;
  const rows = comp && comp !== "none" ? res.rows.filter((x) => x.comp === comp) : res.rows;
  const lines = [`Put-call parity (non-dividend stock): C - P = S - K x DF.  S = ${money(S)}, K = ${money(K)}, T = ${num(T, 4)} years, r = ${num(r * 100, 3)}%.`];
  for (const row of rows) {
    const label = row.comp === "none" ? "zero rates (DF = 1)" : `${row.comp} compounding (DF = ${num(row.df, 6)})`;
    const pv = `PV(K) = ${money(K)} x ${num(row.df, 6)} = ${money(row.pvK)}`;
    if (row.put !== undefined) lines.push(`- ${label}: ${pv}; put = C - S + PV(K) = ${money(C)} - ${money(S)} + ${money(row.pvK)} = ${money(row.put)}`);
    if (row.call !== undefined) lines.push(`- ${label}: ${pv}; call = P + S - PV(K) = ${money(P)} + ${money(S)} - ${money(row.pvK)} = ${money(row.call)}`);
    if (row.gap !== undefined) {
      const trade =
        Math.abs(row.gap) < 0.005
          ? "no arbitrage: parity holds"
          : row.gap > 0
            ? `the call is rich vs the put by ${money(row.gap)}: sell the call, buy the put, buy the stock (a conversion), locking in ${money(row.gap)} per share`
            : `the put is rich vs the call by ${money(-row.gap)}: buy the call, sell the put, short the stock (a reversal), locking in ${money(-row.gap)} per share`;
      lines.push(`- ${label}: market C - P = ${money(C)} - ${money(P)} = ${money(row.lhs)}; parity S - PV(K) = ${money(S)} - ${money(row.pvK)} = ${money(row.rhs)}; ${trade}`);
    }
  }
  return lines;
}

function bondLines(res) {
  const { mv, modDur, convexity, dyBp } = res.inputs;
  const dy = dyBp / 10000;
  const dir = dyBp >= 0 ? "up" : "down";
  const lines = [`Yields ${dir} ${num(Math.abs(dyBp), 2)}bp (dy = ${num(dy, 4)}), modified duration ${num(modDur, 3)}${convexity !== undefined ? `, convexity ${num(convexity, 3)}` : ""}.`];
  lines.push(`- Duration effect: -D x dy = -${num(modDur, 3)} x ${num(dy, 4)} = ${num(res.pctDur * 100, 4)}% of value`);
  if (convexity !== undefined) {
    lines.push(`- Convexity effect: +0.5 x C x dy^2 = 0.5 x ${num(convexity, 3)} x ${num(dy, 4)}^2 = +${num(res.pctCvx * 100, 4)}% of value (always positive for a long bond)`);
    lines.push(`- Total: ${num(res.pctTotal * 100, 4)}% of value`);
  }
  if (mv !== undefined) {
    lines.push(`- DV01 = value x D x 0.0001 = ${money(mv)} x ${num(modDur, 3)} x 0.0001 = ${money(res.dv01)} per bp`);
    lines.push(`- Duration-only change = ${money(mv)} x ${num(res.pctDur, 6)} = ${money(res.durChange)}`);
    if (convexity !== undefined) {
      lines.push(`- Convexity adjustment = ${money(mv)} x ${num(res.pctCvx, 6)} = +${money(res.cvxAdj)}`);
      lines.push(`- Total change = ${money(res.durChange)} + ${money(res.cvxAdj)} = ${money(res.total)}`);
    }
  }
  return lines;
}

function evLines(res) {
  if (res.kind === "dice") {
    return [`${res.dice} fair dice, P(total = ${res.total}) = ${res.count} / ${res.of} = ${num(res.count / res.of, 4)} (${num(res.p * 100, 2)}%)`];
  }
  if (res.kind === "die") {
    const lines = [`Fair ${res.n}-sided die paying the face. No re-roll: EV = (1 + ${res.n}) / 2 = ${num(res.steps[0], 4)}.`];
    for (let i = 1; i < res.steps.length; i++) {
      const prev = res.steps[i - 1];
      lines.push(`- With ${i} re-roll${i > 1 ? "s" : ""}: keep any face above ${num(prev, 4)}, re-roll the rest. EV = ${num(res.steps[i], 4)}`);
    }
    return lines;
  }
  const terms = res.outcomes.map((o) => `${num(o.p, 4)} x ${money(o.x)}`).join(" + ");
  return [`EV = ${terms} = ${money(res.ev)}${res.ev > 0 ? " (positive: take the bet if you can size it)" : res.ev < 0 ? " (negative: pass)" : " (fair)"}`];
}

/** Parse and solve a real question. Returns { kind, lines, answer } or null (fail closed). */
export function solve(text) {
  const p = parseParity(text);
  if (p) {
    const res = parity(p);
    return { kind: "parity", lines: parityLines(res, p.comp), answer: res };
  }
  const b = parseBondMove(text);
  if (b) {
    const res = bondMove(b);
    return { kind: "bond", lines: bondLines(res), answer: res };
  }
  const e = parseEV(text);
  if (e) {
    try {
      const res = e.kind === "dice" ? diceSum(e.dice, e.total) : e.kind === "die" ? dieValue(e.n, e.rerolls) : expectedValue(e.outcomes);
      return { kind: res.kind, lines: evLines(res), answer: res };
    } catch {
      return null;
    }
  }
  return null;
}

/* ------------------------------------------------------------------ checking HIS numbers */

/** The headline numbers of a solution, labelled. */
export function keyNumbers(sol) {
  if (!sol) return [];
  const a = sol.answer;
  if (sol.kind === "parity") {
    return a.rows.flatMap((row) => {
      const tag = row.comp === "none" ? "" : ` (${row.comp})`;
      if (row.put !== undefined) return [{ label: `put${tag}`, value: row.put, money: true }];
      if (row.call !== undefined) return [{ label: `call${tag}`, value: row.call, money: true }];
      if (row.gap !== undefined) return [{ label: `arbitrage per share${tag}`, value: Math.abs(row.gap), money: true }];
      return [];
    });
  }
  if (sol.kind === "bond") {
    // With a dollar position the dollar figures ARE the answer; the % only counts when no position was given.
    if (a.dv01 === undefined) return [{ label: "price change (%)", value: a.pctTotal * 100, money: false }];
    const out = [];
    out.push({ label: "DV01", value: a.dv01, money: true });
    if (a.durChange !== undefined) out.push({ label: "duration-only change", value: a.durChange, money: true });
    if (a.cvxAdj !== undefined && a.inputs.convexity !== undefined) out.push({ label: "convexity adjustment", value: a.cvxAdj, money: true });
    if (a.total !== undefined && a.inputs.convexity !== undefined) out.push({ label: "total change", value: a.total, money: true });
    return out;
  }
  if (sol.kind === "ev") return [{ label: "expected value", value: a.ev, money: true }];
  if (sol.kind === "dice") return [{ label: "probability", value: a.p, money: false }, { label: "probability (%)", value: a.p * 100, money: false }];
  if (sol.kind === "die") return [{ label: "expected value", value: a.ev, money: false }];
  return [];
}

/** Every number written in a free-text answer ("$5.12", "-750k", "3.5%", "1/6"), as plain values. */
export function numbersIn(text) {
  const out = [];
  const t = String(text || "").replace(/,(?=\d{3}\b)/g, "");
  for (const m of t.matchAll(/(\d+)\s*\/\s*(\d+)/g)) if (Number(m[2])) out.push(Number(m[1]) / Number(m[2]));
  for (const m of t.matchAll(/(-|−)?\s*\$?\s*(\d+(?:\.\d+)?)\s*(k|thousand|m|mm|million|bn|billion)?\b/gi)) {
    let v = Number(m[2]);
    const unit = (m[3] || "").toLowerCase();
    v *= unit.startsWith("k") || unit === "thousand" ? 1e3 : unit === "m" || unit === "mm" || unit === "million" ? 1e6 : unit.startsWith("b") ? 1e9 : 1;
    out.push(m[1] ? -v : v);
  }
  return out;
}

/**
 * Does his answer contain each headline number? Sign-insensitive (people say "drops $750k" without a minus);
 * a match is within 1% relative or 0.01 absolute, whichever is larger. So a 10x slip can never pass.
 */
export function checkAnswer(sol, answerText) {
  const keys = keyNumbers(sol);
  const his = numbersIn(answerText).map(Math.abs);
  const close = (a, b) => Math.abs(a - b) <= Math.max(0.01, Math.abs(b) * 0.01);
  const matched = [];
  const missed = [];
  for (const k of keys) (his.some((h) => close(h, Math.abs(k.value))) ? matched : missed).push(k);
  return { matched, missed, any: matched.length > 0 };
}

/** A deterministic footer for a graded rep: the exact answer, and whether his numbers hit it. */
export function verdictLines(sol, answerText) {
  if (!sol) return [];
  const { matched, missed } = checkAnswer(sol, answerText);
  const fmt = (k) => `${k.label} ${k.money ? money(k.value) : num(k.value, 4)}`;
  const lines = ["**Calculator (exact, computed in code):**", ...sol.lines.map((l) => (l.startsWith("- ") ? l : `- ${l}`))];
  if (matched.length) lines.push(`- Your numbers hit: ${matched.map(fmt).join("; ")}.`);
  if (missed.length) lines.push(`- Not in your answer: ${missed.map(fmt).join("; ")}.`);
  return lines;
}

/* ------------------------------------------------------------------ lessons and practice */

export const CALC_TOPICS = ["duration-dv01", "bond-basics", "put-call-parity", "options-basics", "expected-value"];

/** The lesson's worked example for a formula topic, computed. null for other topics. */
export function workedExample(topic) {
  if (topic === "duration-dv01" || topic === "bond-basics") {
    const q = "A bond position has $10,000,000 market value, modified duration 8 and convexity 100. Yields rise 100bp.";
    return { question: q, lines: bondLines(bondMove({ mv: 10_000_000, modDur: 8, convexity: 100, dyBp: 100 })) };
  }
  if (topic === "put-call-parity" || topic === "options-basics") {
    const q = "A non-dividend stock is at $100. A 1-year $100-strike European call costs $10. The risk-free rate is 5%. What is the put worth?";
    return { question: q, lines: parityLines(parity({ S: 100, K: 100, T: 1, r: 0.05, C: 10 })) };
  }
  if (topic === "expected-value") {
    const q = "A coin lands heads 60% of the time. You win $100 on heads and lose $50 on tails. Separately: a fair die pays its face, with one optional re-roll.";
    return {
      question: q,
      lines: [...evLines(expectedValue([{ p: 0.6, x: 100 }, { p: 0.4, x: -50 }])), ...evLines(dieValue(6, 1))],
    };
  }
  return null;
}

/** A templated practice question with an exact answer, varied by n (0, 1, 2, ...). null for other topics. */
export function practiceFor(topic, n = 0) {
  const i = Math.abs(Math.trunc(n)) % 4;
  if (topic === "duration-dv01" || topic === "bond-basics") {
    const mv = [5, 10, 20, 25][i] * 1_000_000;
    const d = [4.5, 6, 7.2, 9][i];
    const c = [30, 50, 80, 120][i];
    const bp = [25, 50, 75, 100][i];
    const dir = i % 2 ? "fall" : "rise";
    const q = `A bond position has $${mv.toLocaleString("en-US")} market value, modified duration ${d} and convexity ${c}. Yields ${dir} ${bp}bp. What is the DV01, the duration-only price change, the convexity adjustment, and the total change?`;
    return { question: q, solution: solve(q) };
  }
  if (topic === "put-call-parity" || topic === "options-basics") {
    const S = [100, 50, 80, 120][i];
    const K = [100, 55, 75, 120][i];
    const C = [10, 4, 9, 12][i];
    const r = [5, 4, 3, 2][i];
    const ten = ["1-year", "6-month", "1-year", "90-day"][i];
    const q = `A non-dividend stock is at $${S}. A ${ten} $${K}-strike European call costs $${C}, and the risk-free rate is ${r}%. Using put-call parity, what should the put cost?`;
    return { question: q, solution: solve(q) };
  }
  if (topic === "expected-value") {
    const ph = [60, 55, 40, 70][i];
    const w = [100, 200, 300, 50][i];
    const l = [50, 220, 150, 100][i];
    const q = `A coin is biased ${ph}% heads. You win $${w} if heads and lose $${l} if tails. What's the expected value, and would you play?`;
    return { question: q, solution: solve(q) };
  }
  return null;
}

export const _internal = { money, num, r2, r4 };
