import { readFileSync } from "node:fs";
import { join } from "node:path";
import { NextRequest } from "next/server";
import { afterAll, afterEach, describe, expect, it } from "vitest";
import { sessionCookieName } from "@/lib/auth/session";
import { getDb, resetDbForTests } from "@/lib/db";
import { type Db, withService, withUser } from "@/lib/db/client";
import {
  DEFAULT_PREFS,
  type NotificationPrefs,
  TEST_PAYLOAD,
  awaitingPayload,
  decisionsPayload,
  inQuietHours,
  localClock,
  mayNotify,
  morningBriefPayload,
  readPrefs,
  reconsentPayload,
  weeklyReceiptPayload,
  writePrefs,
} from "@/lib/push/notify";
import { type ScheduleInput, planScheduled, runScheduledNotifications } from "@/lib/push/schedule";
import {
  MAX_CONSECUTIVE_FAILURES,
  MAX_SUBSCRIPTIONS_PER_USER,
  type PushTransport,
  PushSender,
  SEND_TIMEOUT_MS,
  type StoredSubscription,
} from "@/lib/push/sender";
import { subscriptionKeyMatches } from "@/lib/client/device";
import { RECONNECT_PUSH } from "@/lib/connectors/google";
import { weeklyReceiptTx } from "@/lib/receipt";
import { runUserPass } from "@/lib/worker/pass";
import { RecordingTransport, T0, TEST_PUSH_ENDPOINT, count, freshDb, makeUser, seedDecision, subscribePush, workerDeps } from "./helpers";

// Web push end to end: the switches and quiet hours, the scheduled kinds, the copy (counts only),
// subscription cleanup, and the settings routes.

const dbs: Db[] = [];
async function db0(): Promise<Db> {
  const d = await freshDb();
  dbs.push(d);
  return d;
}
afterEach(async () => {
  for (const d of dbs.splice(0)) await d.close();
});
afterAll(async () => {
  for (const d of dbs.splice(0)) await d.close();
});

const NY = "America/New_York";
/** Local New York wall time on T0's date (EDT, UTC-4). */
const nyAt = (hhmm: string, date = "2026-10-29") => new Date(`${date}T${hhmm}:00-04:00`);
/** Sunday 2026-11-01 is still EDT until 06:00 UTC; Sunday 2026-11-08 is EST (UTC-5). */
const SUNDAY_EVENING = new Date("2026-11-08T18:30:00-05:00");

describe("the local clock and quiet hours", () => {
  it("reads the wall clock in the user's zone, across the DST change", () => {
    expect(localClock(T0, NY)).toEqual({ date: "2026-10-29", minutes: 7 * 60 + 40, weekday: 4 });
    expect(localClock(SUNDAY_EVENING, NY)).toEqual({ date: "2026-11-08", minutes: 18 * 60 + 30, weekday: 0 });
    // 03:30 UTC on the 30th is still the 29th in New York.
    expect(localClock(new Date("2026-10-30T03:30:00Z"), NY).date).toBe("2026-10-29");
    // An unknown zone falls back to New York instead of throwing.
    expect(localClock(T0, "Not/A_Zone")).toEqual(localClock(T0, NY));
  });

  it("quiet hours: a same-day window and one that wraps past midnight", () => {
    const wrap = { quiet_start_min: 22 * 60, quiet_end_min: 7 * 60 };
    expect(inQuietHours(wrap, 23 * 60)).toBe(true);
    expect(inQuietHours(wrap, 0)).toBe(true);
    expect(inQuietHours(wrap, 6 * 60 + 59)).toBe(true);
    expect(inQuietHours(wrap, 7 * 60)).toBe(false);
    expect(inQuietHours(wrap, 12 * 60)).toBe(false);
    const lunch = { quiet_start_min: 12 * 60, quiet_end_min: 13 * 60 };
    expect(inQuietHours(lunch, 12 * 60 + 30)).toBe(true);
    expect(inQuietHours(lunch, 13 * 60)).toBe(false);
    expect(inQuietHours(lunch, 11 * 60 + 59)).toBe(false);
    expect(inQuietHours({ quiet_start_min: null, quiet_end_min: null }, 0)).toBe(false);
  });

  it("switches and quiet hours gate every kind except the test push; reconsent has no switch", () => {
    const clock = localClock(nyAt("23:00"), NY);
    const quiet: NotificationPrefs = { ...DEFAULT_PREFS, quiet_start_min: 22 * 60, quiet_end_min: 7 * 60 };
    for (const k of ["decisions", "morning_brief", "awaiting_reply", "weekly_receipt", "reconsent"] as const) {
      expect(mayNotify(k, DEFAULT_PREFS, clock), k).toBe(true);
      expect(mayNotify(k, quiet, clock), k).toBe(false);
    }
    expect(mayNotify("test", quiet, clock)).toBe(true);
    expect(mayNotify("decisions", { ...DEFAULT_PREFS, decisions: false }, clock)).toBe(false);
    expect(mayNotify("morning_brief", { ...DEFAULT_PREFS, decisions: false }, clock)).toBe(true);
  });
});

describe("push copy: counts only, lock-screen length, says nothing was sent", () => {
  const all = [
    decisionsPayload(1),
    decisionsPayload(12),
    morningBriefPayload(12, 3),
    morningBriefPayload(1, 0),
    awaitingPayload(1),
    awaitingPayload(14),
    weeklyReceiptPayload({ drafted: 188, handedOff: 111, held: 40, killed: 37, sentByKeel: 0, loopsClosed: 99, quietLoops: 99 }),
    reconsentPayload(new Date("2026-11-12T14:12:00Z"), NY),
    TEST_PAYLOAD,
    RECONNECT_PUSH,
  ];

  it("titles <= 32 chars, bodies <= 90 (brand/BRAND.md), no address or quote marks", () => {
    for (const p of all) {
      expect(p.title.length, p.title).toBeLessThanOrEqual(32);
      expect(p.body.length, p.body).toBeLessThanOrEqual(90);
      expect(p.body).not.toMatch(/@|"/);
    }
  });

  it("every push about drafts says nothing was sent; the receipt says sent by Keel: 0", () => {
    for (const p of [decisionsPayload(3), morningBriefPayload(3, 1), awaitingPayload(2)]) expect(p.body.toLowerCase()).toContain("nothing sent");
    expect(weeklyReceiptPayload({ drafted: 18, handedOff: 11, held: 4, killed: 3, sentByKeel: 0, loopsClosed: 9, quietLoops: 2 }).body).toBe(
      "18 drafts: 11 to Gmail, 4 held, 3 killed. 9 loops closed, 2 quiet. Sent by Keel: 0.",
    );
    expect(decisionsPayload(3).body).toBe("3 decisions drafted, nothing sent.");
  });

  it("each kind deep-links to its screen, and only to a same-origin path", () => {
    expect(decisionsPayload(1).url).toBe("/");
    expect(morningBriefPayload(1, 0).url).toBe("/");
    expect(awaitingPayload(1).url).toBe("/?focus=nudge");
    expect(weeklyReceiptPayload({ drafted: 1, handedOff: 0, held: 0, killed: 0, sentByKeel: 0, loopsClosed: 0, quietLoops: 0 }).url).toBe("/receipt");
    expect(reconsentPayload(T0, NY).url).toBe("/connections");
    expect(RECONNECT_PUSH.url).toBe("/connections");
    expect(TEST_PAYLOAD.url).toBe("/settings");
  });
});

function input(over: Partial<ScheduleInput> = {}): ScheduleInput {
  const now = over.now ?? nyAt("07:40");
  return {
    clock: localClock(now, NY),
    now,
    timeZone: NY,
    prefs: { ...DEFAULT_PREFS },
    waiting: 3,
    followUps: 1,
    week: null,
    connection: null,
    testingMode: true,
    alreadySent: new Set(),
    ...over,
  };
}

const kinds = (i: ScheduleInput) => planScheduled(i).map((p) => p.kind);

describe("the schedule (pure)", () => {
  it("morning brief: 07:00-11:59 local, only with something waiting, once a day", () => {
    expect(kinds(input())).toEqual(["morning_brief"]);
    expect(kinds(input({ now: nyAt("06:59"), clock: localClock(nyAt("06:59"), NY) }))).toEqual([]);
    expect(kinds(input({ now: nyAt("12:00"), clock: localClock(nyAt("12:00"), NY) }))).toEqual([]);
    expect(kinds(input({ waiting: 0, followUps: 0 }))).toEqual([]);
    expect(kinds(input({ alreadySent: new Set(["morning_brief"]) }))).toEqual([]);
    expect(kinds(input({ prefs: { ...DEFAULT_PREFS, morning_brief: false } }))).toEqual([]);
    expect(planScheduled(input())[0]).toMatchObject({ periodKey: "2026-10-29", payload: { body: "3 decisions waiting, 1 follow-up among them. Nothing sent." } });
  });

  it("follow-ups: 16:00-19:59 local, only with a follow-up waiting", () => {
    const at = (t: string) => input({ now: nyAt(t), clock: localClock(nyAt(t), NY) });
    expect(kinds(at("16:00"))).toEqual(["awaiting_reply"]);
    expect(kinds(at("15:59"))).toEqual([]);
    expect(kinds(at("20:00"))).toEqual([]);
    expect(kinds({ ...at("17:00"), followUps: 0 })).toEqual([]);
  });

  it("quiet hours hold a push back without queuing it", () => {
    const quiet = { ...DEFAULT_PREFS, quiet_start_min: 6 * 60, quiet_end_min: 8 * 60 };
    expect(kinds(input({ prefs: quiet }))).toEqual([]);
    // 08:15, after quiet hours and still inside the brief window: it goes out then.
    const later = nyAt("08:15");
    expect(kinds(input({ prefs: quiet, now: later, clock: localClock(later, NY) }))).toEqual(["morning_brief"]);
  });

  it("weekly receipt: Sunday from 18:00 local, only after a week with drafts", () => {
    const week = { drafted: 5, handedOff: 2, held: 1, killed: 1, sentByKeel: 0, loopsClosed: 2, quietLoops: 1 };
    const sun = input({ now: SUNDAY_EVENING, clock: localClock(SUNDAY_EVENING, NY), waiting: 0, followUps: 0, week });
    expect(kinds(sun)).toEqual(["weekly_receipt"]);
    expect(kinds({ ...sun, week: { ...week, drafted: 0 } })).toEqual([]);
    const sat = new Date("2026-11-07T18:30:00-05:00");
    expect(kinds({ ...sun, now: sat, clock: localClock(sat, NY) })).toEqual([]);
    const sunMorning = new Date("2026-11-08T17:59:00-05:00");
    expect(kinds({ ...sun, now: sunMorning, clock: localClock(sunMorning, NY) })).toEqual([]);
  });

  it("re-consent: days 5 and 6 of the 7-day Testing token, active connections only, Testing mode only", () => {
    const at = (daysSinceConsent: number, status = "active", testingMode = true) => {
      const now = nyAt("13:00");
      return kinds(
        input({
          now,
          clock: localClock(now, NY),
          waiting: 0,
          followUps: 0,
          testingMode,
          connection: { status, consentedAt: new Date(now.getTime() - daysSinceConsent * 86_400_000) },
        }),
      );
    };
    expect(at(3.9)).toEqual([]);
    expect(at(4)).toEqual(["reconsent"]);
    expect(at(5.5)).toEqual(["reconsent"]);
    expect(at(6)).toEqual([]);
    expect(at(4.5, "needs_reconsent")).toEqual([]);
    expect(at(4.5, "active", false)).toEqual([]);
  });
});

describe("scheduled pushes against the database", () => {
  it("sends the brief once per day to users with a device, claims before it sends, and logs the delivery", async () => {
    const db = await db0();
    const a = await makeUser(db, "a@example.com");
    const b = await makeUser(db, "b@example.com"); // no device: never considered
    await subscribePush(db, a.userId);
    await seedDecision(db, a.userId);
    await seedDecision(db, b.userId);
    const t = new RecordingTransport();
    const sender = new PushSender(t);

    const r1 = await runScheduledNotifications(db, sender, T0, { env: {} as NodeJS.ProcessEnv });
    expect(r1.users).toBe(1);
    expect(r1.sent).toEqual([{ userId: a.userId, kind: "morning_brief", delivered: 1 }]);
    expect(JSON.parse(t.sent[0]!.payload)).toMatchObject({ title: "Your morning with Keel", url: "/" });

    // The next cron, 15 minutes later: nothing new.
    const r2 = await runScheduledNotifications(db, sender, new Date(T0.getTime() + 15 * 60_000), { env: {} as NodeJS.ProcessEnv });
    expect(r2.sent).toEqual([]);
    expect(t.sent).toHaveLength(1);
    expect(await count(db, "select delivered as n from keel.notification_log where user_id = $1 and kind = 'morning_brief'", [a.userId])).toBe(1);
  });

  it("two overlapping crons send the brief once: the claim, not the earlier read, decides", async () => {
    const db = await db0();
    const a = await makeUser(db, "a@example.com");
    await subscribePush(db, a.userId);
    await seedDecision(db, a.userId);
    const t = new RecordingTransport();
    const sender = new PushSender(t);
    const env = {} as NodeJS.ProcessEnv;
    const [r1, r2, r3] = await Promise.all([
      runScheduledNotifications(db, sender, T0, { env }),
      runScheduledNotifications(db, sender, T0, { env }),
      runScheduledNotifications(db, sender, T0, { env }),
    ]);
    expect(r1.sent.length + r2.sent.length + r3.sent.length).toBe(1);
    expect(t.sent).toHaveLength(1);
  });

  it("respects the switch and quiet hours read from the user's own row", async () => {
    const db = await db0();
    const a = await makeUser(db, "a@example.com");
    await subscribePush(db, a.userId);
    await seedDecision(db, a.userId);
    const t = new RecordingTransport();
    await writePrefs(db, a.userId, { ...DEFAULT_PREFS, quiet_start_min: 7 * 60, quiet_end_min: 9 * 60 });
    expect((await runScheduledNotifications(db, new PushSender(t), T0, { env: {} as NodeJS.ProcessEnv })).sent).toEqual([]);
    await writePrefs(db, a.userId, { ...DEFAULT_PREFS, morning_brief: false });
    expect((await runScheduledNotifications(db, new PushSender(t), T0, { env: {} as NodeJS.ProcessEnv })).sent).toEqual([]);
    expect(t.sent).toHaveLength(0);
    // Nothing was claimed while it was held back, so turning it back on sends it the same morning.
    await writePrefs(db, a.userId, DEFAULT_PREFS);
    expect((await runScheduledNotifications(db, new PushSender(t), T0, { env: {} as NodeJS.ProcessEnv })).sent).toHaveLength(1);
  });

  it("stops before the deadline instead of starting a push it can't finish", async () => {
    const db = await db0();
    const a = await makeUser(db, "a@example.com");
    await subscribePush(db, a.userId);
    await seedDecision(db, a.userId);
    const r = await runScheduledNotifications(db, new PushSender(new RecordingTransport()), T0, {
      env: {} as NodeJS.ProcessEnv,
      deadlineAt: 5_000,
      clock: () => 0,
    });
    expect(r).toMatchObject({ stoppedAtDeadline: true, sent: [] });
  });

  it("push off on the server (no VAPID keys) sends and claims nothing", async () => {
    const db = await db0();
    const a = await makeUser(db, "a@example.com");
    await subscribePush(db, a.userId);
    await seedDecision(db, a.userId);
    expect(await runScheduledNotifications(db, new PushSender(null), T0)).toEqual({ users: 0, sent: [], stoppedAtDeadline: false });
    expect(await count(db, "select count(*)::int as n from keel.notification_log")).toBe(0);
  });

  it("the weekly receipt reconciles with the decisions table", async () => {
    const db = await db0();
    const a = await makeUser(db, "a@example.com");
    // seedDecision stamps created_at with the database clock, so this test runs on the wall clock.
    const ids = [await seedDecision(db, a.userId), await seedDecision(db, a.userId), await seedDecision(db, a.userId)];
    const decided = new Date().toISOString();
    await withUser(db, a.userId, async (tx) => {
      await tx.query("update keel.decisions set status = 'killed', decided_at = $2::timestamptz where id = $1", [ids[0], decided]);
      await tx.query("update keel.decisions set status = 'held', decided_at = $2::timestamptz, held_until = $3::timestamptz where id = $1", [
        ids[1],
        decided,
        new Date(Date.now() + 86_400_000).toISOString(),
      ]);
    });
    const now = new Date(Date.now() + 60_000);
    const r = await withUser(db, a.userId, (tx) => weeklyReceiptTx(tx, a.userId, now));
    expect(r).toMatchObject({ drafted: 3, killed: 1, held: 1, handedOff: 0, sentByKeel: 0, stillWaiting: 1 });
  });
});

describe("the worker's 'decisions drafted' push obeys the switch and quiet hours", () => {
  it("default on; switch off = no push; inside quiet hours = no push", async () => {
    for (const [prefs, expected] of [
      [DEFAULT_PREFS, true],
      [{ ...DEFAULT_PREFS, decisions: false }, false],
      [{ ...DEFAULT_PREFS, quiet_start_min: 7 * 60, quiet_end_min: 8 * 60 }, false],
    ] as const) {
      const db = await db0();
      const u = await makeUser(db, "rae@example.com");
      await subscribePush(db, u.userId);
      await writePrefs(db, u.userId, prefs);
      const deps = workerDeps(db);
      const r = await runUserPass(deps, u.userId, "test");
      expect(r.decisionsDrafted).toBeGreaterThan(0);
      expect(r.pushSent, JSON.stringify(prefs)).toBe(expected);
      expect((deps.transport as RecordingTransport).sent.length > 0).toBe(expected);
    }
  });
});

class ScriptedTransport implements PushTransport {
  readonly sent: string[] = [];
  constructor(private readonly status: (endpoint: string) => number) {}
  async send(sub: StoredSubscription): Promise<number> {
    this.sent.push(sub.endpoint);
    return this.status(sub.endpoint);
  }
}

describe("expired and dead subscriptions are cleaned up", () => {
  const E = (n: number) => `https://fcm.googleapis.com/fcm/send/device-${n}`;

  it("404/410 delete at once; a passed expirationTime deletes without sending; a non-allowlisted endpoint is never POSTed", async () => {
    const db = await db0();
    const u = await makeUser(db, "a@example.com");
    for (const n of [1, 2, 3, 4]) await subscribePush(db, u.userId, E(n));
    await withService(db, (tx) =>
      tx.query("update keel.push_subscriptions set expires_at = $2::timestamptz where endpoint = $1", [E(3), new Date(T0.getTime() - 1).toISOString()]),
    );
    // Stored before a rule tightened: the DB check only asks for https.
    await withUser(db, u.userId, (tx) =>
      tx.query("insert into keel.push_subscriptions (user_id, endpoint, p256dh, auth) values ($1, 'https://evil.example/push', $2, $3)", [
        u.userId,
        "B".repeat(87),
        "A".repeat(22),
      ]),
    );
    const t = new ScriptedTransport((e) => (e === E(1) ? 410 : e === E(2) ? 404 : 201));
    const delivered = await new PushSender(t).notifyUser(db, u.userId, TEST_PAYLOAD, T0);
    expect(delivered).toBe(1);
    expect(t.sent.sort()).toEqual([E(1), E(2), E(4)].sort());
    const left = await withService(db, (tx) => tx.query<{ endpoint: string }>("select endpoint from keel.push_subscriptions"));
    expect(left.rows.map((r) => r.endpoint)).toEqual([E(4)]);
  });

  it(`${MAX_CONSECUTIVE_FAILURES} refusals in a row delete; a success resets the count; 429 counts for nothing`, async () => {
    const db = await db0();
    const u = await makeUser(db, "a@example.com");
    await subscribePush(db, u.userId, TEST_PUSH_ENDPOINT);
    let status = 403;
    const sender = new PushSender(new ScriptedTransport(() => status));
    const failures = () => count(db, "select coalesce(max(failure_count), -1)::int as n from keel.push_subscriptions");
    for (let i = 0; i < MAX_CONSECUTIVE_FAILURES - 1; i++) await sender.notifyUser(db, u.userId, TEST_PAYLOAD, T0);
    expect(await failures()).toBe(MAX_CONSECUTIVE_FAILURES - 1);
    status = 429;
    await sender.notifyUser(db, u.userId, TEST_PAYLOAD, T0);
    expect(await failures()).toBe(MAX_CONSECUTIVE_FAILURES - 1);
    status = 201;
    await sender.notifyUser(db, u.userId, TEST_PAYLOAD, T0);
    expect(await failures()).toBe(0);
    status = 403;
    for (let i = 0; i < MAX_CONSECUTIVE_FAILURES; i++) await sender.notifyUser(db, u.userId, TEST_PAYLOAD, T0);
    expect(await count(db, "select count(*)::int as n from keel.push_subscriptions")).toBe(0);
  });
});

// ultron D-3: a subscription made under an older VAPID key is refused forever by the push service.
// The settings screen compares the key the browser used with the server's and drops a stale one.
describe("stale VAPID key (D-3)", () => {
  const KEY = "BEl62iUYgUivxIkv69yViEuiBIa-Ib9-SkvMeAtA3LFgDzkrxZJjSgSnfckjBJuBkr3qBUYIHBQFLXYp5Nksh8U";
  const bytes = (b64url: string) => {
    const raw = Buffer.from(b64url.replace(/-/g, "+").replace(/_/g, "/"), "base64");
    return raw.buffer.slice(raw.byteOffset, raw.byteOffset + raw.byteLength) as ArrayBuffer;
  };
  it("same key = match; any other key (or one byte off) = mismatch; no key exposed = unknown", () => {
    expect(subscriptionKeyMatches(bytes(KEY), KEY)).toBe("match");
    const off = new Uint8Array(bytes(KEY));
    off[64] = (off[64]! + 1) % 256;
    expect(subscriptionKeyMatches(off.buffer, KEY)).toBe("mismatch");
    expect(subscriptionKeyMatches(new Uint8Array(65).buffer, KEY)).toBe("mismatch");
    expect(subscriptionKeyMatches(bytes(KEY).slice(0, 64), KEY)).toBe("mismatch");
    expect(subscriptionKeyMatches(null, KEY)).toBe("unknown");
    expect(subscriptionKeyMatches(undefined, KEY)).toBe("unknown");
  });
  it("the settings screen unsubscribes a mismatched subscription instead of re-posting it", () => {
    const src = readFileSync(join(process.cwd(), "components", "NotificationSettings.tsx"), "utf8");
    const refresh = src.slice(src.indexOf("const refresh = useCallback"), src.indexOf("useEffect(() => {"));
    const check = refresh.indexOf('subscriptionKeyMatches(sub.options.applicationServerKey, vapidPublicKey) === "mismatch"');
    const repost = refresh.indexOf('send("/api/push/subscribe", "POST", sub.toJSON())');
    expect(check).toBeGreaterThan(-1);
    expect(check).toBeLessThan(repost);
    const branch = refresh.slice(check, repost);
    expect(branch).toContain('send("/api/push/subscribe", "DELETE", { endpoint: sub.endpoint })');
    expect(branch).toContain("sub.unsubscribe()");
    expect(branch).toContain('setDevice("off")');
  });
});

// ultron D-2: a user's devices are walked in turn inside the cron, 10 s each at worst. No send starts
// that could not finish before the deadline, on every path that pushes.
describe("pushes stop at the deadline (D-2)", () => {
  const E = (n: number) => `https://fcm.googleapis.com/fcm/send/device-${n}`;
  /** Each send takes 8 s of fake wall time. */
  class SlowTransport implements PushTransport {
    readonly sent: string[] = [];
    constructor(private readonly clock: { t: number }) {}
    async send(sub: StoredSubscription): Promise<number> {
      this.sent.push(sub.endpoint);
      this.clock.t += 8_000;
      return 201;
    }
  }

  it("notifyUser: sends while one more fits (10 s each), then stops; no deadline = every device", async () => {
    expect(SEND_TIMEOUT_MS).toBe(10_000);
    const db = await db0();
    const u = await makeUser(db, "a@example.com");
    for (const n of [1, 2, 3, 4, 5]) await subscribePush(db, u.userId, E(n));
    const clock = { t: 0 };
    const t = new SlowTransport(clock);
    // Starts at 0, 8 000, 16 000 (26 000 <= 30 000); the 4th would start at 24 000 and could end at 34 000.
    expect(await new PushSender(t).notifyUser(db, u.userId, TEST_PAYLOAD, T0, { deadlineAt: 30_000, clock: () => clock.t })).toBe(3);
    expect(t.sent).toHaveLength(3);
    const all = new SlowTransport({ t: 0 });
    expect(await new PushSender(all).notifyUser(db, u.userId, TEST_PAYLOAD, T0)).toBe(5);
  });

  it("the scheduled brief carries the cron's deadline into the per-device loop", async () => {
    const db = await db0();
    const a = await makeUser(db, "a@example.com");
    for (const n of [1, 2, 3]) await subscribePush(db, a.userId, E(n));
    await seedDecision(db, a.userId);
    const clock = { t: 0 };
    const t = new SlowTransport(clock);
    const r = await runScheduledNotifications(db, new PushSender(t), T0, {
      env: {} as NodeJS.ProcessEnv,
      deadlineAt: 15_000,
      clock: () => clock.t,
    });
    // The brief starts (0 + 10 000 <= 15 000) and reaches one device; the second could not finish.
    expect(r.sent).toEqual([{ userId: a.userId, kind: "morning_brief", delivered: 1 }]);
    expect(t.sent).toHaveLength(1);
  });

  it("the worker's drafted push carries the pass deadline", async () => {
    const db = await db0();
    const u = await makeUser(db, "rae@example.com");
    await subscribePush(db, u.userId);
    const deps = workerDeps(db);
    // Room for the pass (the stub model's worst case is 0 ms), never for a 10 s push.
    const r = await runUserPass({ ...deps, deadlineAt: Date.now() + 9_000 }, u.userId, "test");
    expect(r.decisionsDrafted).toBeGreaterThan(0);
    expect(r.pushSent).toBe(false);
    expect((deps.transport as RecordingTransport).sent).toHaveLength(0);
  });
});

describe("RLS on the new tables", () => {
  it("a user never sees or writes another user's preferences or log", async () => {
    const db = await db0();
    const a = await makeUser(db, "a@example.com");
    const b = await makeUser(db, "b@example.com");
    await writePrefs(db, a.userId, { ...DEFAULT_PREFS, weekly_receipt: false });
    await withUser(db, a.userId, (tx) => tx.query("insert into keel.notification_log (user_id, kind, period_key) values ($1, 'morning_brief', '2026-10-29')", [a.userId]));
    const seen = await withUser(db, b.userId, async (tx) => ({
      prefs: (await tx.query("select * from keel.notification_prefs")).rows.length,
      log: (await tx.query("select * from keel.notification_log")).rows.length,
    }));
    expect(seen).toEqual({ prefs: 0, log: 0 });
    await expect(
      withUser(db, b.userId, (tx) => tx.query("insert into keel.notification_prefs (user_id) values ($1)", [a.userId])),
    ).rejects.toThrow();
    expect((await readPrefs(db, b.userId)).weekly_receipt).toBe(true);
    expect((await readPrefs(db, a.userId)).weekly_receipt).toBe(false);
  });
});

describe("routes: preferences, subscribe, test push", () => {
  const saved = { ...process.env };
  afterEach(async () => {
    process.env = { ...saved };
    await resetDbForTests();
  });

  async function signedIn() {
    process.env.KEEL_PGLITE_DIR = "memory://";
    delete process.env.KEEL_APP_URL;
    const db = await getDb();
    return { db, user: await makeUser(db, "rae@example.com") };
  }

  const req = (url: string, method: string, token: string | null, body?: unknown, origin = "http://localhost") =>
    new NextRequest(`http://localhost${url}`, {
      method,
      headers: {
        "content-type": "application/json",
        origin,
        ...(token ? { cookie: `${sessionCookieName()}=${token}` } : {}),
      },
      ...(body === undefined ? {} : { body: JSON.stringify(body) }),
    });

  it("prefs: 401 without a session, 403 cross-site, 400 on half a quiet window, saved and read back otherwise", async () => {
    const { user } = await signedIn();
    const { GET, PUT } = await import("@/app/api/notifications/prefs/route");
    const good: NotificationPrefs = { ...DEFAULT_PREFS, awaiting_reply: false, quiet_start_min: 22 * 60, quiet_end_min: 7 * 60 };
    expect((await PUT(req("/api/notifications/prefs", "PUT", null, good))).status).toBe(401);
    expect((await PUT(req("/api/notifications/prefs", "PUT", user.token, good, "https://evil.example"))).status).toBe(403);
    expect((await PUT(req("/api/notifications/prefs", "PUT", user.token, { ...good, quiet_end_min: null }))).status).toBe(400);
    expect((await PUT(req("/api/notifications/prefs", "PUT", user.token, { ...good, quiet_end_min: 22 * 60 }))).status).toBe(400);
    expect((await PUT(req("/api/notifications/prefs", "PUT", user.token, { ...good, extra: true }))).status).toBe(400);
    expect((await PUT(req("/api/notifications/prefs", "PUT", user.token, good))).status).toBe(200);
    const read = (await (await GET(req("/api/notifications/prefs", "GET", user.token))).json()) as { prefs: NotificationPrefs };
    expect(read.prefs).toEqual(good);
  });

  it("subscribe stores the browser's expirationTime and refuses one already past", async () => {
    const { db, user } = await signedIn();
    const { POST } = await import("@/app/api/push/subscribe/route");
    const sub = (expirationTime: number | null) => ({
      endpoint: TEST_PUSH_ENDPOINT,
      expirationTime,
      keys: { p256dh: "B".repeat(87), auth: "A".repeat(22) },
    });
    expect((await POST(req("/api/push/subscribe", "POST", user.token, sub(Date.now() - 1000)))).status).toBe(400);
    const exp = Date.now() + 86_400_000;
    expect((await POST(req("/api/push/subscribe", "POST", user.token, sub(exp)))).status).toBe(200);
    const row = await withService(db, (tx) => tx.query<{ expires_at: Date }>("select expires_at from keel.push_subscriptions"));
    expect(new Date(row.rows[0]!.expires_at).getTime()).toBe(exp);
    // Re-registering (the settings screen does on every open) refreshes it, idempotently.
    expect((await POST(req("/api/push/subscribe", "POST", user.token, sub(null)))).status).toBe(200);
    expect(await count(db, "select count(*)::int as n from keel.push_subscriptions where expires_at is null")).toBe(1);
  });

  it(`subscribe caps an account at ${MAX_SUBSCRIPTIONS_PER_USER} devices (D-2); a known device re-registers past the cap`, async () => {
    const { db, user } = await signedIn();
    const { POST } = await import("@/app/api/push/subscribe/route");
    const sub = (n: number) => ({
      endpoint: `https://fcm.googleapis.com/fcm/send/cap-${n}`,
      expirationTime: null,
      keys: { p256dh: "B".repeat(87), auth: "A".repeat(22) },
    });
    for (let n = 1; n <= MAX_SUBSCRIPTIONS_PER_USER; n++) {
      expect((await POST(req("/api/push/subscribe", "POST", user.token, sub(n)))).status, `device ${n}`).toBe(200);
    }
    const over = await POST(req("/api/push/subscribe", "POST", user.token, sub(MAX_SUBSCRIPTIONS_PER_USER + 1)));
    expect(over.status).toBe(409);
    expect(((await over.json()) as { code: string }).code).toBe("too_many_devices");
    expect(await count(db, "select count(*)::int as n from keel.push_subscriptions")).toBe(MAX_SUBSCRIPTIONS_PER_USER);
    // The settings screen re-posts its own subscription on every open: never refused.
    expect((await POST(req("/api/push/subscribe", "POST", user.token, sub(3)))).status).toBe(200);
    // Another account's devices don't count against this one.
    const other = await makeUser(db, "other@example.com");
    expect((await POST(req("/api/push/subscribe", "POST", other.token, sub(99)))).status).toBe(200);
    // A refused device took nothing from anyone: the other account's row for its endpoint stays.
    expect((await POST(req("/api/push/subscribe", "POST", user.token, sub(99)))).status).toBe(409);
    expect(await count(db, "select count(*)::int as n from keel.push_subscriptions where endpoint = $1", [sub(99).endpoint])).toBe(1);
  });

  it("the test push says plainly when push isn't configured", async () => {
    const { user } = await signedIn();
    delete process.env.VAPID_PUBLIC_KEY;
    delete process.env.VAPID_PRIVATE_KEY;
    delete process.env.VAPID_SUBJECT;
    const { POST } = await import("@/app/api/push/test/route");
    const res = await POST(req("/api/push/test", "POST", user.token, {}));
    expect(res.status).toBe(503);
    expect(((await res.json()) as { code: string }).code).toBe("push_not_configured");
  });
});
