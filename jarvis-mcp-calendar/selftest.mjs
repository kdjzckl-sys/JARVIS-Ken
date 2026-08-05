/**
 * selftest.mjs — credential-free verification of the parts that can be wrong
 * silently: ICS parsing, recurrence expansion, timezone/DST math, busy merging,
 * working-hour windows, slot finding, the write gate, and meeting awareness
 * (join-link extraction, event classification, the current-vs-next boundary).
 *
 * The network adapters (Google/Microsoft) are NOT covered here — they need real
 * tokens, and their check is `calendar_accounts` after get-token.mjs. This file
 * covers everything that does not.
 *
 *   node selftest.mjs
 */

import assert from "node:assert/strict";
import { parseIcs } from "./lib/ics.mjs";
import { busyIntervals, workingWindows } from "./lib/slots.mjs";
import { invertIntervals, wallClockToUTC, mergeIntervals } from "./lib/time.mjs";
import { writeGate } from "./lib/accounts.mjs";
import { extractJoin, classify, isCurrent, splitCurrentNext } from "./lib/meeting.mjs";

let pass = 0;
const fails = [];
function t(name, fn) {
  try { fn(); pass++; console.log(`  ok  ${name}`); }
  catch (e) { fails.push(name); console.log(`  FAIL ${name}\n       ${e.message}`); }
}

const ICS = `BEGIN:VCALENDAR
VERSION:2.0
X-WR-CALNAME:Test Feed
X-WR-TIMEZONE:America/New_York
BEGIN:VEVENT
UID:class-1
SUMMARY:MATH 2011 Lecture
DTSTART;TZID=America/New_York:20260902T090000
DTEND;TZID=America/New_York:20260902T101500
RRULE:FREQ=WEEKLY;BYDAY=WE,FR;COUNT=6
EXDATE;TZID=America/New_York:20260904T090000
LOCATION:Jubilee Hall 201
END:VEVENT
BEGIN:VEVENT
UID:oneoff-1
SUMMARY:Client call\\, Auctus
DTSTART:20260903T190000Z
DTEND:20260903T193000Z
END:VEVENT
BEGIN:VEVENT
UID:allday-1
SUMMARY:Labor Day
DTSTART;VALUE=DATE:20260907
DTEND;VALUE=DATE:20260908
END:VEVENT
BEGIN:VEVENT
UID:winter-1
SUMMARY:Winter 9am
DTSTART;TZID=America/New_York:20270115T090000
DTEND;TZID=America/New_York:20270115T100000
END:VEVENT
END:VCALENDAR`;

const win = { timeMin: new Date("2026-09-01T00:00:00Z"), timeMax: new Date("2027-02-01T00:00:00Z") };
const events = parseIcs(ICS, win);

console.log("ICS parser");
t("parses all event kinds", () => assert.ok(events.length >= 8, `got ${events.length}`));
t("calendar name from X-WR-CALNAME", () => assert.equal(events[0].calendar, "Test Feed"));
t("unescapes commas in SUMMARY", () =>
  assert.ok(events.some((e) => e.title === "Client call, Auctus")));
t("expands RRULE to COUNT occurrences minus EXDATE", () => {
  const cls = events.filter((e) => e.id.startsWith("class-1"));
  // COUNT=6 occurrences, one removed by EXDATE → 5 emitted.
  assert.equal(cls.length, 5, `got ${cls.length}: ${cls.map((c) => c.start).join(", ")}`);
});
t("BYDAY=WE,FR lands on Wednesdays and Fridays", () => {
  const days = new Set(
    events.filter((e) => e.id.startsWith("class-1")).map((e) => new Date(e.start).getUTCDay()),
  );
  assert.deepEqual([...days].sort(), [3, 5]); // Wed=3, Fri=5
});
t("EXDATE occurrence is actually gone", () =>
  assert.ok(!events.some((e) => e.id.startsWith("class-1") && e.start.startsWith("2026-09-04"))));
t("all-day flagged", () => {
  const ad = events.find((e) => e.title === "Labor Day");
  assert.ok(ad?.all_day === true);
});
t("DST handled — 09:00 EDT is 13:00Z, 09:00 EST is 14:00Z", () => {
  const fall = events.find((e) => e.id.startsWith("class-1"));
  const winter = events.find((e) => e.title === "Winter 9am");
  assert.equal(new Date(fall.start).getUTCHours(), 13, "September 9am ET should be 13:00Z");
  assert.equal(new Date(winter.start).getUTCHours(), 14, "January 9am ET should be 14:00Z");
});
t("events come back sorted", () => {
  const s = events.map((e) => e.start);
  assert.deepEqual(s, [...s].sort());
});

console.log("\nInterval math");
t("merges overlapping busy blocks", () => {
  const merged = mergeIntervals([
    { start: 100, end: 200 },
    { start: 150, end: 250 },
    { start: 400, end: 500 },
  ]);
  assert.deepEqual(merged, [{ start: 100, end: 250 }, { start: 400, end: 500 }]);
});
t("all-day events do not block by default", () => {
  const b = busyIntervals(events.filter((e) => e.all_day));
  assert.equal(b.length, 0);
});
t("all-day events block when asked", () => {
  const b = busyIntervals(events.filter((e) => e.all_day), { all_day_blocks: true });
  assert.equal(b.length, 1);
});
t("transparent events never block", () => {
  const b = busyIntervals([
    { start: "2026-09-02T13:00:00Z", end: "2026-09-02T14:00:00Z", transparent: true },
  ]);
  assert.equal(b.length, 0);
});
t("buffer pads both sides", () => {
  const b = busyIntervals(
    [{ start: "2026-09-02T13:00:00Z", end: "2026-09-02T14:00:00Z" }],
    { buffer_minutes: 15 },
  );
  assert.equal(new Date(b[0].start).toISOString(), "2026-09-02T12:45:00.000Z");
  assert.equal(new Date(b[0].end).toISOString(), "2026-09-02T14:15:00.000Z");
});
t("invert produces the gaps", () => {
  const free = invertIntervals([{ start: 200, end: 300 }], 100, 400);
  assert.deepEqual(free, [{ start: 100, end: 200 }, { start: 300, end: 400 }]);
});

console.log("\nWorking windows + slot finding");
const from = new Date("2026-09-02T00:00:00Z"); // Wednesday
const to = new Date("2026-09-08T00:00:00Z");
const wins = workingWindows(from, to, {
  tz: "America/New_York",
  start: "09:00",
  end: "17:00",
  days: ["Mon", "Tue", "Wed", "Thu", "Fri"],
});
t("one window per weekday in range", () => assert.equal(wins.length, 4)); // Wed Thu Fri Mon
t("windows respect the zone (09:00 ET = 13:00Z in September)", () =>
  assert.equal(new Date(wins[0].start).getUTCHours(), 13));
t("weekend excluded", () => {
  for (const w of wins) {
    const dow = new Date(w.start).getUTCDay();
    assert.ok(dow !== 0 && dow !== 6, `weekend window at ${new Date(w.start).toISOString()}`);
  }
});

t("find_slot avoids a busy block on any account", () => {
  const busy = busyIntervals([
    { account: "a", start: "2026-09-02T13:00:00Z", end: "2026-09-02T15:00:00Z" },
    { account: "b", start: "2026-09-02T14:30:00Z", end: "2026-09-02T16:00:00Z" },
  ]);
  const durMs = 30 * 60000;
  const slots = [];
  for (const w of wins) {
    for (const free of invertIntervals(busy, w.start, w.end)) {
      let c = free.start;
      while (free.end - c >= durMs && slots.length < 3) {
        slots.push(new Date(c).toISOString());
        c += durMs;
      }
    }
    if (slots.length >= 3) break;
  }
  // 13:00–16:00Z is busy across the two accounts → first free slot is 16:00Z.
  assert.equal(slots[0], "2026-09-02T16:00:00.000Z", `got ${slots[0]}`);
});

console.log("\nWrite gate (fail-closed)");
const acct = { id: "test", provider: "google", writable: true, calendars: ["primary"] };
t("blocked when CALENDAR_ALLOW_WRITE is unset", () => {
  delete process.env.CALENDAR_ALLOW_WRITE;
  assert.equal(writeGate(acct).allowed, false);
});
t("blocked when the account is not writable", () => {
  process.env.CALENDAR_ALLOW_WRITE = "1";
  assert.equal(writeGate({ ...acct, writable: false }).allowed, false);
});
t("ICS accounts can never be written", () => {
  process.env.CALENDAR_ALLOW_WRITE = "1";
  assert.equal(writeGate({ ...acct, provider: "ics" }).allowed, false);
});
t("allowed only with both the flag and writable:true", () => {
  process.env.CALENDAR_ALLOW_WRITE = "1";
  assert.equal(writeGate(acct).allowed, true);
});
delete process.env.CALENDAR_ALLOW_WRITE;

t("wallClockToUTC round-trips across a DST boundary", () => {
  assert.equal(wallClockToUTC(2026, 7, 1, 9, 0, 0, "America/New_York").toISOString(), "2026-07-01T13:00:00.000Z");
  assert.equal(wallClockToUTC(2026, 1, 1, 9, 0, 0, "America/New_York").toISOString(), "2026-01-01T14:00:00.000Z");
});

console.log("\nJoin-link extraction");

/** Minimal normalized-event factory — same field names the adapters emit. */
const ev = (o = {}) => ({
  account: "google-personal",
  provider: "google",
  id: "e1",
  title: "Test",
  start: "2026-08-04T15:00:00Z",
  end: "2026-08-04T16:00:00Z",
  all_day: false,
  location: null,
  description: null,
  organizer: "kenneth@auctus.dev",
  ...o,
});

t("Google Meet from hangoutLink (provider field wins)", () => {
  const j = extractJoin(ev({
    hangout_link: "https://meet.google.com/abc-defg-hij",
    description: "Backup line: https://zoom.us/j/999",
  }));
  assert.equal(j.platform, "google_meet");
  assert.equal(j.url, "https://meet.google.com/abc-defg-hij");
});
t("Google Meet from a bare location", () =>
  assert.equal(extractJoin(ev({ location: "https://meet.google.com/xyz-abcd-efg" })).platform, "google_meet"));
t("Zoom /j/ link with pwd= becomes the passcode", () => {
  const j = extractJoin(ev({ location: "https://us02web.zoom.us/j/84512345678?pwd=Zm9vYmFy" }));
  assert.equal(j.platform, "zoom");
  assert.equal(j.passcode, "Zm9vYmFy");
});
t("Zoom /my/ personal room + written passcode", () => {
  const j = extractJoin(ev({ description: "Join: https://zoom.us/my/kenneth\nPasscode: 4820" }));
  assert.equal(j.platform, "zoom");
  assert.equal(j.passcode, "4820");
});
t("Teams deep link survives its encoded context blob", () => {
  const url =
    "https://teams.microsoft.com/l/meetup-join/19%3ameeting_YzQ4%40thread.v2/0?context=%7b%22Tid%22%3a%22aaa%22%7d";
  const j = extractJoin(ev({ description: `Click here to join the meeting\n${url}\n` }));
  assert.equal(j.platform, "teams");
  assert.equal(j.url, url);
});
t("Graph onlineMeeting joinUrl + toll number + conferenceId", () => {
  const j = extractJoin(ev({
    provider: "microsoft",
    online_meeting: {
      join_url: "https://teams.microsoft.com/l/meetup-join/19%3ameeting_ZZZ%40thread.v2/0",
      conference_id: "551234567",
      toll_number: "+1 212-555-0100",
      toll_free_numbers: [],
    },
  }));
  assert.equal(j.platform, "teams");
  assert.equal(j.dial_in, "+1 212-555-0100");
  assert.equal(j.passcode, "551234567");
});
t("Google conferenceData phone entry point → dial_in + pin", () => {
  const j = extractJoin(ev({
    conference: {
      solution: "Google Meet",
      entry_points: [
        { type: "video", uri: "https://meet.google.com/pqr-stuv-wxy", label: null, pin: null, passcode: null },
        { type: "phone", uri: "tel:+1-650-555-0111", label: "+1 650-555-0111", pin: "123456789", passcode: null },
      ],
    },
  }));
  assert.equal(j.platform, "google_meet");
  assert.equal(j.dial_in, "+1 650-555-0111");
  assert.equal(j.passcode, "123456789");
});
t("Webex", () =>
  assert.equal(extractJoin(ev({ location: "https://acme.webex.com/meet/kenneth" })).platform, "webex"));
t("Whereby", () =>
  assert.equal(extractJoin(ev({ location: "https://whereby.com/auctus-standup" })).platform, "whereby"));
t("Around", () =>
  assert.equal(extractJoin(ev({ description: "join https://around.co/r/kenneth" })).platform, "around"));
t("Discord", () =>
  assert.equal(extractJoin(ev({ location: "https://discord.gg/aBcD1234" })).platform, "discord"));
t("generic https fallback from location", () => {
  const j = extractJoin(ev({ location: "https://meet.jit.si/auctus-weekly" }));
  assert.equal(j.platform, "other");
  assert.equal(j.url, "https://meet.jit.si/auctus-weekly");
});
t("generic fallback needs a join-ish line in a description", () => {
  const j = extractJoin(ev({ description: "Join the call: https://gotomeet.me/kenneth" }));
  assert.equal(j.platform, "other");
  assert.equal(j.url, "https://gotomeet.me/kenneth");
});
t("a doc link in an agenda is NOT treated as a join link", () =>
  assert.equal(extractJoin(ev({ description: "Agenda doc: https://docs.google.com/document/d/xyz" })), null));
t("no link anywhere → null, never a guess", () =>
  assert.equal(extractJoin(ev({ location: "Jubilee Hall 201", description: "Bring the deck." })), null));
t("trailing sentence punctuation is stripped off the URL", () =>
  assert.equal(
    extractJoin(ev({ description: "Join (https://meet.google.com/aaa-bbbb-ccc)." })).url,
    "https://meet.google.com/aaa-bbbb-ccc",
  ));

console.log("\nEvent classification");
t("external — attendee outside the organizer's domain", () => {
  const c = classify(ev({
    organizer: "kenneth@auctus.dev",
    attendee_list: ["kenneth@auctus.dev", "cfo@clientco.com"],
  }));
  assert.deepEqual(
    [c.kind, c.is_meeting, c.attendee_count, c.attendee_domains_known],
    ["external", true, 2, true],
  );
});
t("internal — every attendee shares the organizer's domain", () => {
  const c = classify(ev({
    organizer: "kenneth@auctus.dev",
    attendee_list: ["kenneth@auctus.dev", "ops@auctus.dev"],
  }));
  assert.equal(c.kind, "internal");
  assert.equal(c.attendee_count, 2);
});
t("solo — organizer is the only attendee", () => {
  const c = classify(ev({ organizer: "kenneth@auctus.dev", attendee_list: ["kenneth@auctus.dev"] }));
  assert.equal(c.kind, "solo");
  assert.equal(c.is_meeting, false);
});
t("solo block with a join link still reads as a meeting", () => {
  const c = classify(ev({ attendee_list: [], location: "https://meet.google.com/abc-defg-hij" }));
  assert.equal(c.kind, "solo");
  assert.equal(c.is_meeting, true);
});
t("all_day wins over everything", () => {
  const c = classify(ev({ all_day: true, attendee_list: ["a@x.com", "b@y.com"] }));
  assert.equal(c.kind, "all_day");
  assert.equal(c.is_meeting, false);
});
t("no attendee data invents none (an .ics event reads solo, count 0)", () => {
  const c = classify(ev({ provider: "ics", organizer: null, attendees: 0 }));
  assert.equal(c.attendee_count, 0);
  assert.equal(c.attendee_domains_known, false);
  assert.equal(c.kind, "solo");
});
t("count-only multi-person event is called external, flagged domains-unknown", () => {
  const c = classify(ev({ attendees: 4 }));
  assert.deepEqual([c.kind, c.attendee_count, c.attendee_domains_known], ["external", 4, false]);
});

console.log("\nCurrent-vs-next boundary");
const AT = Date.parse("2026-08-04T15:00:00Z");
const GRACE = 5 * 60000;
const mk = (id, start, end) => ({ id, title: id, start, end });

t("in-progress event is current even 40 minutes in", () =>
  assert.equal(isCurrent(mk("long", "2026-08-04T14:20:00Z", "2026-08-04T16:00:00Z"), AT, GRACE), true));
t("starts exactly at the grace edge (+5m) → current", () =>
  assert.equal(isCurrent(mk("edge", "2026-08-04T15:05:00Z", "2026-08-04T15:30:00Z"), AT, GRACE), true));
t("starts one minute past the grace edge (+6m) → not current", () =>
  assert.equal(isCurrent(mk("past", "2026-08-04T15:06:00Z", "2026-08-04T15:30:00Z"), AT, GRACE), false));
t("started exactly 5m ago and already ended → still current", () =>
  assert.equal(isCurrent(mk("short", "2026-08-04T14:55:00Z", "2026-08-04T14:58:00Z"), AT, GRACE), true));
t("started 6m ago and ended → not current", () =>
  assert.equal(isCurrent(mk("gone", "2026-08-04T14:54:00Z", "2026-08-04T14:58:00Z"), AT, GRACE), false));
t("grace_minutes 0 → only genuinely in-progress events count", () => {
  assert.equal(isCurrent(mk("soon", "2026-08-04T15:03:00Z", "2026-08-04T15:30:00Z"), AT, 0), false);
  assert.equal(isCurrent(mk("now", "2026-08-04T15:00:00Z", "2026-08-04T15:30:00Z"), AT, 0), true);
});
t("split puts each event in exactly one bucket, sorted", () => {
  const list = [
    mk("later", "2026-08-04T17:00:00Z", "2026-08-04T17:30:00Z"),
    mk("running", "2026-08-04T14:30:00Z", "2026-08-04T15:30:00Z"),
    mk("starting", "2026-08-04T15:04:00Z", "2026-08-04T15:34:00Z"),
    mk("soon", "2026-08-04T16:00:00Z", "2026-08-04T16:30:00Z"),
    mk("done", "2026-08-04T13:00:00Z", "2026-08-04T13:30:00Z"),
  ];
  const { current, upcoming } = splitCurrentNext(list, AT, GRACE);
  assert.deepEqual(current.map((e) => e.id), ["running", "starting"]);
  assert.deepEqual(upcoming.map((e) => e.id), ["soon", "later"]);
});
t("empty calendar is a valid answer, not an error", () => {
  const { current, upcoming } = splitCurrentNext([], AT, GRACE);
  assert.deepEqual([current, upcoming], [[], []]);
});

console.log(`\n${pass} passed, ${fails.length} failed`);
if (fails.length) {
  console.error("Failed: " + fails.join(", "));
  process.exit(1);
}
