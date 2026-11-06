// node --test lib/streamClean.test.mjs
import test from "node:test";
import assert from "node:assert/strict";
import { cleanChunk, finish } from "./streamClean.mjs";

const run = (chunks) => {
  let carry = "";
  let out = "";
  for (const c of chunks) {
    const r = cleanChunk(carry, c);
    carry = r.carry;
    out += r.emit;
  }
  return out + finish(carry);
};

test("a whole token in one chunk is stripped (the 11-06 /markets leak)", () => {
  assert.equal(run(["<channel|>The put price is **$5.12**."]), "The put price is **$5.12**.");
});
test("a token split across chunks is still stripped", () => {
  assert.equal(run(["Answer: <chan", "nel|>5.12"]), "Answer: 5.12");
  assert.equal(run(["<", "|message|", ">ok"]), "ok");
});
test("ordinary < in maths and HTML-ish text survives", () => {
  assert.equal(run(["if delta < 0.5 then", " sell; a <b> tag stays"]), "if delta < 0.5 then sell; a <b> tag stays");
  assert.equal(run(["x < y"]), "x < y");
});
test("a dangling partial at the very end is flushed, not lost", () => {
  assert.equal(run(["rates < "]), "rates < ");
});
