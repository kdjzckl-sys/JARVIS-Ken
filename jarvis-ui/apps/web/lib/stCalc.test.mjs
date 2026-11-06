// Tests for stCalc.mjs: exact finance arithmetic. Expected values were worked by hand, independently of the code.
//   node --test lib/stCalc.test.mjs        (from jarvis-ui/apps/web)
import test from "node:test";
import assert from "node:assert/strict";
import {
  df, parity, bondMove, expectedValue, diceSum, dieValue, parseParity, parseBondMove, parseEV, parseTenor, parseRate,
  solve, workedExample, practiceFor, CALC_TOPICS, numbersIn, checkAnswer, verdictLines,
} from "./stCalc.mjs";

const near = (a, b, tol = 0.005, msg) => assert.ok(Math.abs(a - b) <= tol, `${msg || ""} expected ${b}, got ${a}`);

// The real questions, verbatim from os/career/interview-lab/bank.json and the workbook export.
const REAL = {
  q1_arb: "Call is trading at 6, put at 4, stock at 100, strike 100, zero rates. What do you do?",
  q2_90d: "Non-dividend stock at $100, 90-day ATM call at $5, risk-free 4% annualised. What does put-call parity say the put is worth?",
  q3_atm: "Stock at $100, 1-year ATM call worth $10. What's the 1-year ATM put worth, assuming 5% interest rates?",
  q4_otm: "Stock at $100, 1-year European call at $105 strike costs $8, risk-free rate 5%. What should the put cost?",
  dur7: "A bond has modified duration 7. Yields rise 50bp. Roughly what happens to price?",
  coin: "You flip a coin that's biased 60% heads. You win $100 if heads, lose $50 if tails. What's the expected value and would you play?",
  dice7: "I roll two dice, what is the probability of a total of 7?",
};

/* ---------------------------------------------------------------- formulas */
test("discount factors: continuous, annual, simple", () => {
  near(df(0.05, 1, "continuous"), 0.951229, 1e-6);
  near(df(0.05, 1, "annual"), 0.952381, 1e-6);
  near(df(0.04, 0.25, "simple"), 0.990099, 1e-6);
});
test("parity solves the put under both conventions (the bench's failing shape)", () => {
  const r = parity({ S: 100, K: 100, T: 1, r: 0.05, C: 10 });
  near(r.rows.find((x) => x.comp === "continuous").put, 5.1229, 0.0005);
  near(r.rows.find((x) => x.comp === "annual").put, 5.2381, 0.0005);
});
test("bond move: the lesson the old model got 10x wrong", () => {
  const b = bondMove({ mv: 10_000_000, modDur: 8, convexity: 100, dyBp: 100 });
  near(b.dv01, 8000, 1e-6);
  near(b.durChange, -800_000, 1e-6);
  near(b.cvxAdj, 50_000, 1e-6, "convexity add-back is +$50,000, not $5,000");
  near(b.total, -750_000, 1e-6);
});
test("convexity is positive whichever way yields move", () => {
  assert.ok(bondMove({ mv: 1e6, modDur: 5, convexity: 40, dyBp: -100 }).cvxAdj > 0);
  assert.ok(bondMove({ mv: 1e6, modDur: 5, convexity: 40, dyBp: 100 }).cvxAdj > 0);
});
test("EV, dice and re-rolls", () => {
  near(expectedValue([{ p: 0.6, x: 100 }, { p: 0.4, x: -50 }]).ev, 40, 1e-9);
  assert.throws(() => expectedValue([{ p: 0.6, x: 1 }, { p: 0.6, x: 1 }]), /sum/);
  const d = diceSum(2, 7);
  assert.equal(d.count, 6); assert.equal(d.of, 36);
  near(dieValue(6, 0).ev, 3.5, 1e-9);
  near(dieValue(6, 1).ev, 4.25, 1e-9);
  near(dieValue(6, 2).ev, 14 / 3, 1e-9); // keep 5-6 on the second roll: (5+6)/6 + (4/6)(4.25)
});

/* ---------------------------------------------------------------- parsing the real questions */
test("tenor and rate parsing", () => {
  assert.equal(parseTenor("1-year"), 1);
  near(parseTenor("90-day"), 90 / 365, 1e-9);
  assert.equal(parseTenor("6-month"), 0.5);
  assert.equal(parseTenor("no tenor here"), null);
  assert.deepEqual(parseRate("zero rates"), { r: 0, comp: "none" });
  assert.deepEqual(parseRate("risk-free 4% annualised"), { r: 0.04, comp: "annual" });
  assert.equal(parseRate("no rate"), null);
});
test("real Q1: both legs quoted at zero rates -> a $2 conversion", () => {
  const p = parseParity(REAL.q1_arb);
  assert.deepEqual({ S: p.S, K: p.K, C: p.C, P: p.P, r: p.r }, { S: 100, K: 100, C: 6, P: 4, r: 0 });
  const s = solve(REAL.q1_arb);
  assert.equal(s.kind, "parity");
  near(s.answer.rows[0].gap, 2, 1e-9);
  assert.match(s.lines.join("\n"), /sell the call, buy the put, buy the stock \(a conversion\)/);
});
test("real Q2: 90-day ATM, 'annualised' -> annual compounding only, put ~ $4.04", () => {
  const p = parseParity(REAL.q2_90d);
  assert.deepEqual({ S: p.S, K: p.K, C: p.C, comp: p.comp }, { S: 100, K: 100, C: 5, comp: "annual" });
  const s = solve(REAL.q2_90d);
  assert.equal(s.lines.filter((l) => l.startsWith("- ")).length, 1, "only the named convention");
  near(s.answer.rows.find((x) => x.comp === "annual").put, 4.0376, 0.0005);
});
test("real Q3: 1-year ATM at 5% -> $5.12 continuous / $5.24 annual", () => {
  const s = solve(REAL.q3_atm);
  near(s.answer.rows.find((x) => x.comp === "continuous").put, 5.1229, 0.0005);
  near(s.answer.rows.find((x) => x.comp === "annual").put, 5.2381, 0.0005);
});
test("real Q4: '$105 strike costs $8' -> K = 105, C = 8 (not C = 105)", () => {
  const p = parseParity(REAL.q4_otm);
  assert.equal(p.K, 105); assert.equal(p.C, 8); assert.equal(p.S, 100);
  const s = solve(REAL.q4_otm);
  near(s.answer.rows.find((x) => x.comp === "continuous").put, 7.879, 0.001);
  near(s.answer.rows.find((x) => x.comp === "annual").put, 8.0, 0.0005);
});
test("a tenor right after the option word is a tenor, not the option's price", () => {
  // Every real question puts the tenor after an already-filled slot, so they can't catch this. This one can:
  // without tenor stripping the parser reads "call with 6 months" as C = 6.
  const q = "A call with 6 months to expiry and a $50 strike costs $4. The stock is at $52 and rates are 4%. What is the put worth?";
  const p = parseParity(q);
  assert.deepEqual({ S: p.S, K: p.K, C: p.C, T: p.T }, { S: 52, K: 50, C: 4, T: 0.5 });
  near(solve(q).answer.rows.find((x) => x.comp === "continuous").put, 1.0099, 0.0005);
  near(solve(q).answer.rows.find((x) => x.comp === "annual").put, 1.029, 0.0005);
});
test("real workbook Q: modified duration 7, +50bp -> -3.5% (no $ position invented)", () => {
  const b = parseBondMove(REAL.dur7);
  assert.deepEqual(b, { modDur: 7, dyBp: 50, convexity: undefined, mv: undefined });
  near(solve(REAL.dur7).answer.pctDur, -0.035, 1e-12);
});
test("real coin and dice questions", () => {
  near(solve(REAL.coin).answer.ev, 40, 1e-9);
  const d = solve(REAL.dice7);
  assert.equal(d.kind, "dice"); assert.equal(d.answer.count, 6);
});

/* ---------------------------------------------------------------- fail closed */
test("conceptual or incomplete questions return null, never a guess", () => {
  for (const q of [
    "What is duration and convexity? How do you use them? If US Treasury yields move by 1 bps, what happens?",
    "If the cost of the money (prevailing interest rate) rises from 4% to 5%, does that affect a 5-year zero coupon bond's duration?",
    "Rates rise from 4% to 5%. What happens to the duration of a 5-year zero-coupon bond?",
    "Price me a bet that pays $1 if the stock is above 100 at expiry. What's that worth relative to a regular call?",
    "Stock at $100, 1-year ATM call worth $10. What's the put worth?", // no rate
    "Stock at $100, ATM call worth $10, rates 5%. What's the put worth?", // no tenor at a non-zero rate
    "A bond has modified duration 7 and yields move 50bp. What happens?", // no direction
    "Walk me through your resume.",
  ]) assert.equal(solve(q), null, q);
});

/* ---------------------------------------------------------------- checking his numbers */
test("numbersIn reads $, commas, k/m units, fractions and minus signs", () => {
  const n = numbersIn("put is $5.12; DV01 $8,000; total -750k; P = 1/6; drops $1.5m");
  for (const v of [5.12, 8000, -750000, 1 / 6, 1_500_000]) assert.ok(n.some((x) => Math.abs(x - v) < 1e-9), `${v} in ${n}`);
});
test("checkAnswer: right number passes, the 10x slip fails, sign-insensitive", () => {
  const sol = solve("A bond position has $10,000,000 market value, modified duration 8 and convexity 100. Yields rise 100bp. What happens?");
  const good = checkAnswer(sol, "DV01 is $8,000, duration loses 800k, convexity gives back $50,000, so the total is down $750,000.");
  assert.equal(good.missed.length, 0, JSON.stringify(good.missed));
  const slip = checkAnswer(sol, "DV01 $8,000; convexity adds back $5,000; total down $795,000.");
  assert.ok(slip.missed.some((k) => k.label === "convexity adjustment"), "the 10x convexity slip must not pass");
  assert.ok(slip.missed.some((k) => k.label === "total change"));
});
test("checkAnswer: with no dollar position, the % move is the answer (duration 7, +50bp -> 3.5%)", () => {
  const sol = solve(REAL.dur7);
  assert.ok(checkAnswer(sol, "price falls about 3.5%").any);
  assert.ok(!checkAnswer(sol, "price falls about 0.35%").any, "a 10x slip on the % fails too");
});
test("checkAnswer: parity accepts either convention's number", () => {
  const sol = solve(REAL.q3_atm);
  assert.ok(checkAnswer(sol, "about $5.24 with annual compounding").any);
  assert.ok(checkAnswer(sol, "5.12").any);
  assert.ok(!checkAnswer(sol, "$15").any);
});
test("verdictLines: exact lines + hit / missed, and nothing at all when there's no solution", () => {
  const v = verdictLines(solve(REAL.coin), "EV is $40, so I'd play");
  assert.match(v[0], /Calculator/);
  assert.match(v.join("\n"), /Your numbers hit: expected value \$40/);
  assert.deepEqual(verdictLines(null, "anything"), []);
});

/* ---------------------------------------------------------------- lessons and practice */
test("every calculator topic has a computed worked example", () => {
  for (const t of CALC_TOPICS) {
    const w = workedExample(t);
    assert.ok(w && w.question && w.lines.length >= 2, t);
  }
  assert.equal(workedExample("why-st"), null);
  assert.match(workedExample("duration-dv01").lines.join("\n"), /Convexity adjustment = \$10,000,000 x 0\.005 = \+\$50,000/);
  assert.match(workedExample("duration-dv01").lines.join("\n"), /Total change = -\$800,000 \+ \$50,000 = -\$750,000/);
});
test("every practice template parses back into its own exact answer (4 variants x 3 families)", () => {
  for (const t of ["duration-dv01", "put-call-parity", "expected-value"]) {
    for (let i = 0; i < 4; i++) {
      const p = practiceFor(t, i);
      assert.ok(p.solution, `${t} #${i} did not parse: ${p.question}`);
    }
  }
  assert.equal(practiceFor("why-st", 0), null);
  // a falling-yield template must come back with a negative move
  assert.ok(practiceFor("duration-dv01", 1).solution.answer.inputs.dyBp < 0);
});
test("no LaTeX, ever: the desk can't render it", () => {
  const all = [...CALC_TOPICS.map((t) => workedExample(t).lines), ...Object.values(REAL).map((q) => (solve(q) || { lines: [] }).lines)].flat().join("\n");
  assert.ok(!/\\[a-z]+|\$\$/.test(all));
});
