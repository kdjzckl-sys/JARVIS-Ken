import { test } from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import {
  EMAIL_INSTR_SOURCE, instructsEmail, datedSegment, whenDay, whenTime, parseInstruction,
  planNoteActions, callbackStatus, segmentKey,
} from "./noteActions.mjs";

const HERE = path.dirname(fileURLToPath(import.meta.url));
const TODAY = "2026-11-16"; // a Monday

test("the email pattern is the SAME string as build.py's INSTR (one definition, two languages)", () => {
  const py = fs.readFileSync(path.join(HERE, "../../../../os/auctus/outbound/email-them/build.py"), "utf8");
  const m = /^INSTR = re\.compile\(r"(.+)", re\.I\)$/m.exec(py);
  assert.ok(m, "INSTR line not found in build.py");
  assert.equal(m[1], EMAIL_INSTR_SOURCE);
});

test("email: his real phrasings match, prose and negations don't", () => {
  for (const s of ["Email them", "email her ldibartolomeo@atlpartners.com", "send an email",
    "Call back tomorrow or send an email", "Send email to sean@homesteadtitleagency.com",
    "steve@librett.com email him", "Email him lastname@windrose.com"]) {
    assert.equal(instructsEmail(s), true, s);
  }
  for (const s of ["No email found. NET-NEW this run", "don't email him", "already sent him an email",
    "Dialed, left voicemail", "email: guessed"]) {
    assert.equal(instructsEmail(s), false, s);
  }
});

test("dated segments: his stamp, never bmw's ISO dates", () => {
  assert.deepEqual(datedSegment("11/12: Keeps hanging up, try tomorrow", TODAY), { date: "2026-11-12", body: "Keeps hanging up, try tomorrow" });
  assert.equal(datedSegment("9/8/2026- dialed, was busy", TODAY).date, "2026-09-08");
  assert.equal(datedSegment("Completed the sale 2026-05-28", TODAY), null);
  // a stamp later than today is last year's, a note is never from the future
  assert.equal(datedSegment("12/20: call back", TODAY).date, "2025-12-20");
});

test("days resolve against the NOTE's date", () => {
  assert.equal(whenDay("try tomorrow", "2026-11-12"), "2026-11-13");
  assert.equal(whenDay("call back Monday", "2026-11-12"), "2026-11-16");
  assert.equal(whenDay("call back next week", "2026-11-12"), "2026-11-16");
  assert.equal(whenDay("call back later today", "2026-11-12"), "2026-11-12");
  assert.equal(whenDay("11am 8/20 call", "2026-08-19"), "2026-08-20");
  assert.equal(whenDay("in 2 weeks", "2026-11-16"), "2026-11-30");
  assert.equal(whenDay("possible of something in next year or 2", "2026-11-12"), "2027-11-12");
  assert.equal(whenDay("Dialed, left voicemail", "2026-11-12"), null);
});

test("times and windows", () => {
  assert.deepEqual(whenTime("call at 4pm"), { time: "16:00", window: null });
  assert.deepEqual(whenTime("Call back at 12:15pm"), { time: "12:15", window: null });
  assert.deepEqual(whenTime("call him at 4"), { time: "16:00", window: null });
  assert.equal(whenTime("call in the afternoon").window.from, "13:00");
  assert.equal(whenTime("after 2").window.from, "14:00");
  // a phone number is not a time
  assert.deepEqual(whenTime("call the ny office, 212-967-2300"), { time: null, window: null });
});

test("callbacks: his, not theirs", () => {
  const a = parseInstruction("Keeps hanging up, try tomorrow", "2026-11-12", TODAY);
  assert.equal(a.callback.asked, "2026-11-13");
  assert.equal(a.callback.date, TODAY, "a missed callback day is due now");
  assert.equal(a.callback.overdue, true);
  // "will call back" = they call us, nothing for Kenneth to do
  assert.equal(parseInstruction("left info, will call back", TODAY, TODAY).callback, null);
  // but "he'll call back, in case call in the afternoon" still schedules HIS call
  const b = parseInstruction("gk picked up, he'll call back but incase call in the afternoon", TODAY, TODAY);
  assert.equal(b.callback.window.label, "afternoon");
  // a callback asked for on a Sunday rolls to Monday
  assert.equal(parseInstruction("call back tomorrow", "2026-11-21", "2026-11-21").callback.date, "2026-11-23");
});

test("not interested, bad numbers, numbers given", () => {
  assert.deepEqual(parseInstruction("Not interested", TODAY, TODAY).notInterested, { revisit: null });
  assert.equal(parseInstruction("Not interested, looking to retire, possible of something in next year or 2", "2026-11-12", TODAY).notInterested.revisit, "2027-11-12");
  assert.equal(parseInstruction("wrong number, disconnected", TODAY, TODAY).badNumber, true);
  assert.equal(parseInstruction("Mailbox full", TODAY, TODAY).badNumber, false);
  assert.equal(parseInstruction("call the ny office, 212-967-2300", TODAY, TODAY, "201-555-0100").phoneGiven, "212-967-2300");
  assert.equal(parseInstruction("call the ny office, 212-967-2300", TODAY, TODAY, "(212) 967-2300").phoneGiven, "");
});

const deal = (notes, extra = {}) => ({ id: "acme", stage: "contacted", next_touch: "", channels: { phone: "201-555-0100" }, notes, ...extra });

test("plan: bmw prose is never read, only his stamped or newly typed text", () => {
  const prose = "HQ 375 Park Ave. No email found. Call volume high; try the main line. Not interested in a CRM swap (2026-08-06)";
  assert.equal(planNoteActions(deal(prose), { today: TODAY }).items.length, 0);
  // the same words typed new in this save are his
  const p = planNoteActions(deal(prose + "\n\ncall back tomorrow at 4"), { today: TODAY, priorNotes: prose });
  assert.equal(p.patch.next_touch, "2026-11-17");
  assert.equal(p.callback.time, "16:00");
});

test("plan: stale stamps are history, seen keys never re-apply", () => {
  const old = deal("8/28: Call back later today");
  assert.equal(planNoteActions(old, { today: TODAY }).items.length, 0);
  const d = deal("11/16: call back Thursday");
  const first = planNoteActions(d, { today: TODAY });
  assert.equal(first.patch.next_touch, "2026-11-19");
  const seen = new Set(first.items.map((i) => i.key));
  assert.equal(planNoteActions(d, { today: TODAY, seen: (k) => seen.has(k) }).items.length, 0);
  assert.equal(first.items[0].key, segmentKey("acme", "11/16: call back Thursday"));
});

test("plan: later instruction wins; not interested -> Lost; sourced -> contacted on a call note", () => {
  const p = planNoteActions(deal("11/13: Not interested\n\n11/16: actually call him Monday"), { today: TODAY });
  assert.equal(p.patch.stage, undefined);
  assert.equal(p.patch.next_touch, "2026-11-23");
  const lost = planNoteActions(deal("11/14: Not interested"), { today: TODAY });
  assert.equal(lost.patch.stage, "lost");
  // his own "try again" in the same note outranks the no he was given (Team Francesco, 11-16)
  const again = planNoteActions(deal("11/16: Not interested, was in a conference call.  try again"), { today: TODAY });
  assert.equal(again.patch.stage, undefined);
  assert.equal(again.patch.next_touch, "2026-11-17");
  // a deal already past the open stages is never moved by a note
  assert.equal(planNoteActions(deal("11/14: Not interested", { stage: "meeting" }), { today: TODAY }).patch.stage, undefined);
  const s = planNoteActions(deal("11/16: Dialed, left voicemail", { stage: "sourced" }), { today: TODAY });
  assert.equal(s.patch.stage, "contacted");
  const e = planNoteActions(deal("11/16: Email him lastname@windrose.com"), { today: TODAY });
  assert.equal(e.email, true);
});

test("callback status against the ET clock", () => {
  const cb = { date: TODAY, time: "16:00", window: null };
  assert.equal(callbackStatus(cb, TODAY, 14 * 60), "later-today");
  assert.equal(callbackStatus(cb, TODAY, 15 * 60 + 50), "due-now");
  assert.equal(callbackStatus(cb, TODAY, 18 * 60), "passed");
  assert.equal(callbackStatus({ date: "2026-11-13", time: null, window: null }, TODAY, 600), "overdue");
  assert.equal(callbackStatus({ date: TODAY, time: null, window: { from: "13:00", to: "17:00" } }, TODAY, 14 * 60), "due-now");
});

// 2026-11-17: three of Kenneth's 11-16 notes fell through. Each test is the real note.
test("a stamp mid-line after an address still counts (TruArc)", () => {
  const deal = { id: "truarc", stage: "contacted", next_touch: "", notes: "Fund V close (2026-07-21)\n\ncontact@truarcpartners.com 11/16: email not in the office today, call Tuesday" };
  const p = planNoteActions(deal, { today: "2026-11-17" });
  assert.equal(p.callback?.date, "2026-11-17");
  assert.equal(p.patch.next_touch, "2026-11-17");
});

test("a removal request closes the lead as DO NOT CONTACT and outranks everything (CB Title)", () => {
  assert.equal(parseInstruction("he wants to be taken out of the system", TODAY, TODAY).remove, true);
  assert.equal(parseInstruction("stop calling us", TODAY, TODAY).remove, true);
  assert.equal(parseInstruction("don't call until January", TODAY, TODAY).remove, false);
  assert.equal(parseInstruction("in a meeting, call back later", TODAY, TODAY).remove, false);
  const deal = { id: "cbt", stage: "contacted", next_touch: "2026-11-20", notes: "x · 11/16: email him tomorrow\n\n11/16: he wants to be taken out of the system" };
  const p = planNoteActions(deal, { today: "2026-11-17" });
  assert.equal(p.patch.stage, "lost");
  assert.equal(p.patch.next_touch, "");
  assert.match(p.patch.appendNote, /DO NOT CONTACT/);
  assert.equal(p.email, false);
});

test("'email draft him' and 'draft an email to him' are email instructions", () => {
  assert.equal(instructsEmail("left voicemail, email draft him"), true);
  assert.equal(instructsEmail("draft an email to him, but remind me to call back tmr"), true);
  assert.equal(instructsEmail("don't draft an email"), false);
});
