import test from "node:test";
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import path from "node:path";
import {
  tallyCalls,
  dispositionOf,
  parseCsvLine,
  CONNECTED_DISPOSITIONS,
} from "./callTally.mjs";

const REPO = path.resolve(import.meta.dirname, "../../..");
const LOG = path.join(REPO, "areas/auctus/lambo/log.csv");
const HEADER = "date,company,event,from_stage,to_stage,acv,source,notes\n";

const row = (date, company, event, note) =>
  `${date},${company},${event},contacted,,,src,"${note}"\n`;

test("a day's calls tally by dials, connects and meetings", () => {
  const csv =
    HEADER +
    row("2026-08-29", "A Realty", "call", "[no-answer] t=09:10 No answer · via /dial") +
    row("2026-08-29", "B Realty", "call", "[conversation] t=09:40 Spoke to owner") +
    row("2026-08-29", "C Realty", "call", "[meeting] t=10:05 Booked Tuesday") +
    row("2026-08-29", "D Realty", "call", "[voicemail] t=10:20 Left VM");

  const t = tallyCalls(csv, "2026-08-29");
  assert.equal(t.dials, 4);
  // conversation + meeting. no-answer and voicemail are not human contact.
  assert.equal(t.connects, 2);
  assert.equal(t.meetings, 1);
  assert.deepEqual(t.byDisposition, {
    "no-answer": 1,
    conversation: 1,
    meeting: 1,
    voicemail: 1,
  });
  assert.equal(t.date, "2026-08-29");
});

test("only the named day counts — this is what made the counters disagree", () => {
  const csv =
    HEADER +
    row("2026-08-28", "Yesterday Co", "call", "[meeting] t=20:59 Booked") +
    row("2026-08-29", "Today Co", "call", "[no-answer] t=08:01 No answer");

  assert.equal(tallyCalls(csv, "2026-08-29").dials, 1);
  assert.equal(tallyCalls(csv, "2026-08-29").meetings, 0);
  assert.equal(tallyCalls(csv, "2026-08-28").meetings, 1);
});

test("non-call events on the same day are not dials", () => {
  const csv =
    HEADER +
    row("2026-08-29", "A Realty", "stage", "[meeting] moved by hand") +
    row("2026-08-29", "B Realty", "note", "left a note") +
    row("2026-08-29", "C Realty", "call", "[no-answer] t=09:00 No answer");

  const t = tallyCalls(csv, "2026-08-29");
  assert.equal(t.dials, 1, "a stage move is not a dial");
  assert.equal(t.meetings, 0, "a [meeting] tag on a non-call row must not count");
});

test("a note containing commas and quotes does not shift the columns", () => {
  const csv =
    HEADER +
    '2026-08-29,"Smith, Jones & Co",call,contacted,,,src,' +
    '"[conversation] t=11:00 Said ""call me Monday"", not before"\n';

  const t = tallyCalls(csv, "2026-08-29");
  assert.equal(t.dials, 1);
  assert.equal(t.connects, 1, "the disposition must survive an embedded comma");
});

test("an untagged call still counts as a dial but never as a connect", () => {
  // Rows predating the [key] convention, or written by another tool.
  const csv = HEADER + row("2026-08-29", "Legacy Co", "call", "dialed, no tag");
  const t = tallyCalls(csv, "2026-08-29");
  assert.equal(t.dials, 1);
  assert.equal(t.connects, 0);
  assert.deepEqual(t.byDisposition, {}, "an empty key must not become a bucket");
});

test("blank lines, CRLF and a bare header are all survivable", () => {
  assert.equal(tallyCalls(HEADER, "2026-08-29").dials, 0);
  assert.equal(tallyCalls("", "2026-08-29").dials, 0);
  const crlf =
    HEADER.replace("\n", "\r\n") +
    '2026-08-29,A,call,contacted,,,src,"[meeting] t=09:00 x"\r\n\r\n';
  assert.equal(tallyCalls(crlf, "2026-08-29").meetings, 1);
});

test("dispositionOf reads the tag logCall actually writes", () => {
  assert.equal(dispositionOf("[no-answer] t=21:00 No answer · via /dial"), "no-answer");
  assert.equal(dispositionOf("[not-interested] t=09:00 Hung up"), "not-interested");
  assert.equal(dispositionOf("no tag here"), "");
  assert.equal(dispositionOf(""), "");
  assert.equal(dispositionOf("prefix [meeting] not at the start"), "");
});

test("parseCsvLine keeps empty trailing cells so column 7 stays column 7", () => {
  assert.deepEqual(parseCsvLine("a,b,,d"), ["a", "b", "", "d"]);
  assert.equal(parseCsvLine("2026-08-29,A,call,contacted,,,src,note").length, 8);
});

/**
 * The drift guard. CONNECTED_DISPOSITIONS is a hand-kept mirror of
 * `DISPOSITIONS[].connected` in lib/dialer.ts (TypeScript, so it cannot be
 * imported here). If someone adds a disposition there and not here, the connect
 * rate silently under-counts on BOTH screens — read the source and compare.
 */
test("CONNECTED_DISPOSITIONS still matches dialer.ts", async () => {
  const src = await readFile(path.join(import.meta.dirname, "dialer.ts"), "utf8");
  const fromSource = new Set();
  for (const m of src.matchAll(
    /\{\s*key:\s*"([a-z-]+)"[^}]*?connected:\s*(true|false)/g,
  )) {
    if (m[2] === "true") fromSource.add(m[1]);
  }
  assert.ok(fromSource.size > 0, "the DISPOSITIONS table should have parsed");
  assert.deepEqual(
    [...fromSource].sort(),
    [...CONNECTED_DISPOSITIONS].sort(),
    "dialer.ts and callTally.mjs disagree about which outcomes are a connect",
  );
});

/** Live guard: the real log must parse with the real reader. */
test("live: every call row in the real log carries a parseable disposition", async () => {
  let text;
  try {
    text = await readFile(LOG, "utf8");
  } catch {
    return; // no log on this box yet — not a failure
  }
  const lines = text.split(/\r?\n/).slice(1).filter((l) => l.trim());
  const calls = lines.map(parseCsvLine).filter((c) => (c[2] || "").trim() === "call");
  for (const c of calls) {
    assert.equal(c.length >= 8, true, `a call row lost columns: ${c[1]}`);
    assert.match(
      dispositionOf(c[7]),
      /^[a-z-]+$/,
      `call row for "${c[1]}" has no [disposition] tag: ${c[7]}`,
    );
  }
});
