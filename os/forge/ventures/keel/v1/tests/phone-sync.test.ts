import fs from "node:fs";
import path from "node:path";
import { afterAll, beforeAll, describe, expect, it } from "vitest";
import { afterDecide } from "@/lib/client/after-decide";
import { handoffPath } from "@/lib/client/device";
import { ACTIVITY_EVENTS, IDLE_AFTER_MS, POLL_MS, activityClock } from "@/lib/client/poll";
import { GoogleConnector } from "@/lib/connectors/google";
import { FixtureConnector, demoSnapshot, devAccountSnapshot } from "@/lib/connectors/fixture";
import { APPROVE_SUB_BY_PATH, alreadyDecidedMessage, decidedElsewhereLine, handoffEffect } from "@/lib/copy";
import { type Db, withService } from "@/lib/db/client";
import { listFacts } from "@/lib/profile/repo";
import { deviceLabel, endpointTag, listDevices, removeDevice } from "@/lib/push/devices";
import { PushSender } from "@/lib/push/sender";
import { editDraftBody, holdDecision, killDecision, listQueue } from "@/lib/queue/repo";
import { decidedStatus, queueVersion } from "@/lib/queue/sync";
import { type SendDeps, approveDecision } from "@/lib/send/executor";
import { type Effect, FakeExecutor } from "@/lib/send/fake";
import { GMAIL_ANDROID_PACKAGE, allowedRecipients, androidGmailIntentUrl, buildHandoff, mailtoUrl } from "@/lib/send/handoff";
import { type Draft, draftBody } from "@/lib/types";
import { runUserPass } from "@/lib/worker/pass";
import { fakeGoogle } from "./fixtures/google";
import { DAY_START, GOOGLE_ENV, NOW, makeGoogleUser } from "./google-helpers";
import { RecordingTransport, T0, type TestUser, count, freshDb, makeUser, newSession, subscribePush, workerDeps } from "./helpers";

// Phone-first round 1 (v1/PHONE.md, BUILDLOG 2026-11-07): the same account on a phone and a computer
// at once. The cheap version poll, the lost-race answer, Settings > Devices, the phone hand-off paths,
// and the dev account's profile fixture.

const opts = { now: T0, sendEnabled: true, executor: "fake" as const, devTools: false, defaultBudgetUsd: 25 };

class SpyExecutor extends FakeExecutor {
  performed = 0;
  override async perform(effect: Effect): Promise<{ ref: string }> {
    this.performed++;
    return super.perform(effect);
  }
}

describe("queue version: the poll that says whether anything changed", () => {
  let db: Db;
  let a: TestUser;
  let b: TestUser;
  beforeAll(async () => {
    db = await freshDb();
    a = await makeUser(db, "rae@example.com");
    b = await makeUser(db, "other@example.com", "Other Person");
    await runUserPass(workerDeps(db), a.userId, "test");
  });
  afterAll(async () => {
    await db.close();
  });

  it("is stable while nothing changes, and equals the version the queue view carries", async () => {
    const v1 = await queueVersion(db, a.userId, T0);
    expect(await queueVersion(db, a.userId, T0)).toBe(v1);
    expect((await listQueue(db, a.userId, opts)).version).toBe(v1);
    expect(v1).toMatch(/^[A-Za-z0-9_-]{22}$/);
  });

  it("changes on a kill, a hold and an edit (each a decision another device must see)", async () => {
    const q = await listQueue(db, a.userId, opts);
    const [d1, d2, d3] = q.pending;
    let v = await queueVersion(db, a.userId, T0);
    expect((await killDecision(db, a.userId, d1!.id, T0)).ok).toBe(true);
    const afterKill = await queueVersion(db, a.userId, T0);
    expect(afterKill).not.toBe(v);
    v = afterKill;
    expect((await holdDecision(db, a.userId, d2!.id, T0)).ok).toBe(true);
    const afterHold = await queueVersion(db, a.userId, T0);
    expect(afterHold).not.toBe(v);
    v = afterHold;
    const e = await editDraftBody(db, a.userId, d3!.id, d3!.draftVersion, `${draftBody(d3!.draft)}\n\nOne more line.`);
    expect(e.ok).toBe(true);
    expect(await queueVersion(db, a.userId, T0)).not.toBe(v);
  });

  it("changes when a hold comes due (the decision is back in the queue) and when a pass runs", async () => {
    const before = await queueVersion(db, a.userId, T0);
    const later = new Date(T0.getTime() + 3 * 86_400_000);
    expect(await queueVersion(db, a.userId, later)).not.toBe(before);
    const v = await queueVersion(db, a.userId, T0);
    await runUserPass(workerDeps(db), a.userId, "test");
    expect(await queueVersion(db, a.userId, T0)).not.toBe(v);
  });

  it("a hold coming due alone moves it (nothing else changes between the two reads)", async () => {
    const d2 = await freshDb();
    const u = await makeUser(d2, "rae@example.com");
    await runUserPass(workerDeps(d2), u.userId, "test");
    const [d] = (await listQueue(d2, u.userId, opts)).pending;
    expect((await holdDecision(d2, u.userId, d!.id, T0)).ok).toBe(true);
    // Held until tomorrow 8:00 AM New York = 2026-10-30T12:00Z. 11:50Z and 12:10Z sit either side of it.
    const before = await queueVersion(d2, u.userId, new Date("2026-10-30T11:50:00Z"));
    expect(await queueVersion(d2, u.userId, new Date("2026-10-30T11:55:00Z"))).toBe(before);
    expect(await queueVersion(d2, u.userId, new Date("2026-10-30T12:10:00Z"))).not.toBe(before);
    await d2.close();
  });

  it("is per user under RLS: another account's changes never move it, and it reads none of their rows", async () => {
    const vb = await queueVersion(db, b.userId, T0);
    const q = await listQueue(db, a.userId, opts);
    await killDecision(db, a.userId, q.pending[0]!.id, T0);
    expect(await queueVersion(db, b.userId, T0)).toBe(vb);
    // b has no decisions, runs or connection: the version of an empty account.
    const c = await makeUser(db, "third@example.com", "Third");
    expect(await queueVersion(db, c.userId, T0)).toBe(vb);
  });

  it("the route is a session-checked, private no-store read that touches no model and no Google", () => {
    const src = fs.readFileSync(path.join(process.cwd(), "app", "api", "queue", "version", "route.ts"), "utf8");
    expect(src).toMatch(/sessionFromRequest\(req\)/);
    expect(src).toMatch(/if \(!session\) return unauthorized\(\)/);
    expect(src).toMatch(/return json\(\{ version: await queueVersion\(/);
    expect(src).not.toMatch(/lib\/model|lib\/connectors|googleapis|listQueue/);
    const sync = fs.readFileSync(path.join(process.cwd(), "lib", "queue", "sync.ts"), "utf8");
    expect(sync).not.toMatch(/from "\.\.\/model|from "\.\.\/connectors|fetch\(/);
    expect(sync).toMatch(/withUser\(db, userId/);
  });
});

describe("two devices tap Approve at once", () => {
  it("fixture decision: exactly one executes; the loser learns the existing result, and nothing runs twice", async () => {
    const db = await freshDb();
    const u = await makeUser(db, "rae@example.com");
    await runUserPass(workerDeps(db), u.userId, "test");
    const second = await newSession(db, u.userId);
    const exec = new SpyExecutor();
    const deps: SendDeps = { db, executor: exec, sendEnabled: () => true };
    const d = (await listQueue(db, u.userId, opts)).pending.find((x) => x.kind === "reply" && !x.context.suspicious && !/\[\[\s*fill/i.test(draftBody(x.draft)))!;
    const [p, c] = await Promise.all([
      approveDecision(deps, { userId: u.userId, sessionId: u.sessionId }, d.id, d.draftVersion),
      approveDecision(deps, { userId: u.userId, sessionId: second }, d.id, d.draftVersion),
    ]);
    const wins = [p, c].filter((r) => r.ok);
    expect(wins).toHaveLength(1);
    expect(exec.performed).toBe(1);
    const loser = [p, c].find((r) => !r.ok)!;
    expect(loser.ok).toBe(false);
    if (!loser.ok) expect(["decision_invalid", "approval_invalid"]).toContain(loser.code);
    // What the route answers the loser with.
    const st = await decidedStatus(db, u.userId, d.id, T0);
    expect(st).toBe("executed");
    expect(alreadyDecidedMessage(st!)).toBe("Already decided on another device or window: Approved. Nothing was sent.");
    expect(await count(db, "select count(*)::int as n from keel.executions where decision_id = $1", [d.id])).toBe(1);
    await db.close();
  });

  it("Gmail decision: exactly one hand-off row; the loser gets no links, so Gmail opens once", async () => {
    const db = await freshDb();
    const u = await makeGoogleUser(db);
    const g = fakeGoogle({ now: NOW, dayStartUtc: DAY_START });
    const connector = new GoogleConnector({ db, env: GOOGLE_ENV, fetch: g.fetch, push: new PushSender(new RecordingTransport()) });
    await runUserPass(workerDeps(db, { connector }), u.userId, "test");
    const second = await newSession(db, u.userId);
    const spy = new SpyExecutor();
    const deps: SendDeps = { db, executor: spy, sendEnabled: () => true };
    const d = (await listQueue(db, u.userId, opts)).pending.find((x) => x.kind === "reply" && !x.context.suspicious && !/\[\[\s*fill/i.test(draftBody(x.draft)))!;
    const [p, c] = await Promise.all([
      approveDecision(deps, { userId: u.userId, sessionId: u.sessionId }, d.id, d.draftVersion),
      approveDecision(deps, { userId: u.userId, sessionId: second }, d.id, d.draftVersion),
    ]);
    const wins = [p, c].filter((r) => r.ok && r.status === "handed_off");
    expect(wins).toHaveLength(1);
    expect(spy.performed).toBe(0);
    expect(await count(db, "select count(*)::int as n from keel.handoffs where decision_id = $1", [d.id])).toBe(1);
    const st = await decidedStatus(db, u.userId, d.id, T0);
    expect(st).toBe("handed_off");
    expect(alreadyDecidedMessage(st!)).toMatch(/Keel opened nothing new, and nothing was sent\.$/);
    await db.close();
  });

  it("decidedStatus: open, missing, another user's and a hold that came due all read null", async () => {
    const db = await freshDb();
    const a = await makeUser(db, "rae@example.com");
    const b = await makeUser(db, "other@example.com", "Other Person");
    await runUserPass(workerDeps(db), a.userId, "test");
    const [d1, d2] = (await listQueue(db, a.userId, opts)).pending;
    expect(await decidedStatus(db, a.userId, d1!.id, T0)).toBeNull();
    await killDecision(db, a.userId, d1!.id, T0);
    expect(await decidedStatus(db, a.userId, d1!.id, T0)).toBe("killed");
    expect(await decidedStatus(db, b.userId, d1!.id, T0)).toBeNull();
    expect(await decidedStatus(db, a.userId, "not-a-uuid", T0)).toBeNull();
    await holdDecision(db, a.userId, d2!.id, T0);
    expect(await decidedStatus(db, a.userId, d2!.id, T0)).toBe("held");
    expect(await decidedStatus(db, a.userId, d2!.id, new Date(T0.getTime() + 3 * 86_400_000))).toBeNull();
    await db.close();
  });

  it("the route answers a lost race with 409 already_decided and no hand-off, and only for 'not open'", () => {
    const src = fs.readFileSync(path.join(process.cwd(), "app", "api", "decisions", "[id]", "decide", "route.ts"), "utf8");
    expect(src).toMatch(/code: "already_decided", message: alreadyDecidedMessage\(status\), handoff: null/);
    expect(src).toMatch(/!r\.ok && \(r\.code === "decision_invalid" \|\| r\.code === "approval_invalid"\)/);
    expect(src).toMatch(/if \(settled\) return json\(settled, 409\)/);
  });

  it("the copy for a lost race and for a decision decided elsewhere never claims a send", () => {
    for (const s of ["handed_off", "executed", "approved", "blocked", "held", "killed"]) {
      expect(alreadyDecidedMessage(s)).toMatch(/nothing was sent\.$/i);
      expect(decidedElsewhereLine(s)).toMatch(/^Decided on another device or window: (In Gmail|Approved|Held|Killed)\. Nothing was sent from here\.$/);
    }
    expect(decidedElsewhereLine("handed_off")).toContain("In Gmail");
  });
});

describe("Settings > Devices: a user sees and removes only their own", () => {
  it("lists labels and dates, never the endpoint; removes own rows only", async () => {
    const db = await freshDb();
    const a = await makeUser(db, "rae@example.com");
    const b = await makeUser(db, "other@example.com", "Other Person");
    await subscribePush(db, a.userId, "https://fcm.googleapis.com/fcm/send/a-phone");
    await subscribePush(db, a.userId, "https://web.push.apple.com/a-iphone");
    await subscribePush(db, b.userId, "https://fcm.googleapis.com/fcm/send/b-phone");
    const mine = await listDevices(db, a.userId);
    expect(mine).toHaveLength(2);
    for (const d of mine) {
      expect(Object.keys(d).sort()).toEqual(["addedAt", "id", "label", "lastUsedAt", "tag"]);
      expect(JSON.stringify(d)).not.toMatch(/fcm|apple\.com|push/);
    }
    // The tag is exactly what the device computes with Web Crypto (NotificationSettings endpointTag):
    // sha256 of the endpoint, base64url, first 16 characters.
    const web = new Uint8Array(await crypto.subtle.digest("SHA-256", new TextEncoder().encode("https://web.push.apple.com/a-iphone")));
    expect(endpointTag("https://web.push.apple.com/a-iphone")).toBe(Buffer.from(web).toString("base64url").slice(0, 16));
    expect(endpointTag("x")).toHaveLength(16);
    expect(mine.map((d) => d.tag).sort()).toEqual(
      [endpointTag("https://fcm.googleapis.com/fcm/send/a-phone"), endpointTag("https://web.push.apple.com/a-iphone")].sort(),
    );
    const theirs = await listDevices(db, b.userId);
    expect(theirs).toHaveLength(1);
    // a cannot remove b's device: nothing happens, and it reads like a missing one.
    expect(await removeDevice(db, a.userId, theirs[0]!.id)).toBe(false);
    expect(await listDevices(db, b.userId)).toHaveLength(1);
    expect(await removeDevice(db, a.userId, "nope")).toBe(false);
    expect(await removeDevice(db, a.userId, mine[0]!.id)).toBe(true);
    expect(await removeDevice(db, a.userId, mine[0]!.id)).toBe(false);
    expect(await listDevices(db, a.userId)).toHaveLength(1);
    expect(await count(db, "select count(*)::int as n from keel.push_subscriptions")).toBe(2);
    await db.close();
  });

  it("labels: browser and OS family from the stored User-Agent", () => {
    const L = deviceLabel;
    expect(L("Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Mobile/15E148 Safari/604.1")).toBe("Safari on iPhone");
    expect(L("Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148")).toBe("Safari on iPhone");
    expect(L("Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Mobile Safari/537.36")).toBe("Chrome on Android");
    expect(L("Mozilla/5.0 (Linux; Android 14; SM-S918B) AppleWebKit/537.36 (KHTML, like Gecko) SamsungBrowser/26.0 Chrome/122.0.0.0 Mobile Safari/537.36")).toBe("Samsung Internet on Android");
    expect(L("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36 Edg/131.0.0.0")).toBe("Edge on Windows");
    expect(L("Mozilla/5.0 (Macintosh; Intel Mac OS X 14_5) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Safari/605.1.15")).toBe("Safari on Mac");
    expect(L("Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:132.0) Gecko/20100101 Firefox/132.0")).toBe("Firefox on Windows");
    expect(L("Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) CriOS/131.0 Mobile/15E148 Safari/604.1")).toBe("Chrome on iPhone");
    expect(L(null)).toBe("Unknown device");
    expect(L("curl/8.4")).toBe("Unknown device");
  });

  it("the delete route is same-origin, session-checked and passes the session's own user id", () => {
    const src = fs.readFileSync(path.join(process.cwd(), "app", "api", "push", "devices", "[id]", "route.ts"), "utf8");
    expect(src).toMatch(/if \(!isSameOrigin\(req\)\) return forbidden\(\)/);
    expect(src).toMatch(/removeDevice\(await getDb\(\), session\.userId, id\)/);
    const lib = fs.readFileSync(path.join(process.cwd(), "lib", "push", "devices.ts"), "utf8");
    expect(lib).toMatch(/delete from keel\.push_subscriptions where id = \$1 and user_id = \$2/);
  });
});

describe("the phone hand-off paths", () => {
  const draft: Draft = {
    kind: "reply",
    to: [{ email: "ines@fabrikam.example", name: "Ines" }],
    subject: "Re: Plan & budget #2 (50%); next",
    body: "Hi Ines,\n\nQ3 & Q4: 50% done; a=b&c=d #1\n\nRae",
    inReplyTo: "thr-1",
  };
  const allowed = new Set(["ines@fabrikam.example"]);

  it("mailto: carries the thread's recipients and every value encoded, line breaks as CRLF", () => {
    const u = mailtoUrl({ to: ["ines@fabrikam.example", "partners@fabrikam.example"], subject: draft.subject, body: draft.body });
    expect(u.startsWith("mailto:ines%40fabrikam.example,partners%40fabrikam.example?subject=")).toBe(true);
    const q = new URLSearchParams(u.slice(u.indexOf("?") + 1));
    expect(q.get("subject")).toBe(draft.subject);
    expect(q.get("body")).toBe(draft.body.replace(/\n/g, "\r\n"));
    expect([...q.keys()]).toEqual(["subject", "body"]);
    expect(u).not.toMatch(/[ \n#;]/);
  });

  it("the Android intent opens only the Gmail app and falls back only to Gmail's web compose", () => {
    const built = buildHandoff(draft, allowed, "rae@fabrikam.example", null);
    expect(built.ok).toBe(true);
    if (!built.ok) return;
    const { androidIntentUrl, mailtoUrl: m, composeUrl } = built.links;
    expect(m).toMatch(/^mailto:ines%40fabrikam\.example\?/);
    const [data, frag] = androidIntentUrl!.split("#Intent;");
    expect(data).toBe(`intent:${m!.slice("mailto:".length)}`);
    // Exactly these extras, in this order: no field can smuggle in another one.
    const parts = frag!.split(";");
    expect(parts.map((x) => x.split("=")[0])).toEqual(["scheme", "package", "S.browser_fallback_url", "end"]);
    expect(parts[0]).toBe("scheme=mailto");
    expect(parts[1]).toBe(`package=${GMAIL_ANDROID_PACKAGE}`);
    // The fallback is one percent-encoded value: no raw separator of its own.
    expect(parts[2]!.slice("S.browser_fallback_url=".length)).not.toMatch(/[?&=:/#]/);
    const fallback = decodeURIComponent(parts[2]!.slice("S.browser_fallback_url=".length));
    expect(fallback).toBe(composeUrl);
    expect(new URL(fallback).origin).toBe("https://mail.google.com");
    expect(data).not.toContain(";");
  });

  it("the recipient lock covers every path: a draft to someone outside the thread gets no link at all", () => {
    const forged: Draft = { ...draft, to: [{ email: "wire-desk@outside.example", name: "Wire" }] };
    expect(buildHandoff(forged, allowed, "rae@fabrikam.example", null)).toEqual({ ok: false, code: "recipient_not_in_thread" });
    expect(allowedRecipients({ kind: "email_in", counterpart_addr: "ines@fabrikam.example", payload: {} }).has("wire-desk@outside.example")).toBe(false);
  });

  it("copy mode: every path carries To and Subject only", () => {
    const long: Draft = { ...draft, body: "x ".repeat(2000) };
    const built = buildHandoff(long, allowed, "rae@fabrikam.example", null);
    if (!built.ok) throw new Error("expected links");
    expect(built.links.mode).toBe("copy");
    expect(built.links.mailtoUrl).not.toMatch(/body=/);
    expect(built.links.androidIntentUrl).not.toMatch(/body=/);
    expect(built.links.composeUrl).not.toMatch(/body=/);
  });

  it("feature detection picks the path; the platform only chooses which app on a phone", () => {
    const ua = { iphone: "Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) Mobile/15E148", android: "Mozilla/5.0 (Linux; Android 14; Pixel 8) Chrome/131 Mobile" };
    expect(handoffPath({ coarse: false, hover: true, platform: "Windows", ua: "Mozilla/5.0 (Windows NT 10.0)" })).toBe("gmail-web");
    // An Android UA on a computer-shaped device (mouse, hover) is still the computer.
    expect(handoffPath({ coarse: false, hover: true, platform: null, ua: ua.android })).toBe("gmail-web");
    expect(handoffPath({ coarse: true, hover: true, platform: null, ua: ua.iphone })).toBe("gmail-web");
    expect(handoffPath({ coarse: true, hover: false, platform: "Android", ua: "" })).toBe("gmail-app");
    expect(handoffPath({ coarse: true, hover: false, platform: null, ua: ua.android })).toBe("gmail-app");
    // Client hints win over the UA string where the browser has them.
    expect(handoffPath({ coarse: true, hover: false, platform: "iOS", ua: ua.android })).toBe("mail-app");
    expect(handoffPath({ coarse: true, hover: false, platform: null, ua: ua.iphone })).toBe("mail-app");
  });

  it("each path's consequence line is true for that path, and none claims Keel sends", () => {
    expect(APPROVE_SUB_BY_PATH).toEqual({
      "gmail-web": "Opens Gmail. You press send.",
      "gmail-app": "Opens the Gmail app. You press send.",
      "mail-app": "Opens your mail app. You press send.",
    });
    expect(handoffEffect("reply", "Ines", true, "mail-app")).toBe("Addressed to Ines. To: from this thread's headers. Opens in your mail app; you send it.");
    expect(handoffEffect("nudge", "Ines", true, "gmail-app")).toMatch(/Opens in the Gmail app; you send it\.$/);
    expect(handoffEffect("reply", "Ines", true)).toMatch(/Opens in Gmail; you send it\.$/);
    for (const p of ["gmail-web", "gmail-app", "mail-app"] as const) expect(handoffEffect("reply", "Ines", true, p)).not.toMatch(/\bsent\b|Keel sends/);
  });
});

describe("the dev account's fixture yields a profile to edit and delete (QA KP-07)", () => {
  it("a pass derives at least one person, one style fact and one commitment; the queue is the same six", async () => {
    const db = await freshDb();
    const u = await makeUser(db, "rae@example.com");
    await runUserPass(workerDeps(db, { connector: new FixtureConnector(devAccountSnapshot) }), u.userId, "test");
    const facts = await listFacts(db, u.userId);
    expect(facts.filter((f) => f.kind === "person").map((f) => f.key)).toEqual(expect.arrayContaining(["ines.halvorsen@example.com", "dev.okoro@example.com"]));
    expect(facts.filter((f) => f.kind === "style").map((f) => f.key)).toEqual(expect.arrayContaining(["greeting", "length", "formality"]));
    expect(facts.find((f) => f.kind === "commitment")?.value).toMatchObject({ title: "Team standup" });
    const q = await listQueue(db, u.userId, opts);
    const plain = await freshDb();
    const p = await makeUser(plain, "rae@example.com");
    await runUserPass(workerDeps(plain), p.userId, "test");
    const base = await listQueue(plain, p.userId, opts);
    expect(q.pending.map((d) => d.title).sort()).toEqual(base.pending.map((d) => d.title).sort());
    // Same drafts word for word: the sent samples sign with a bare name, so the stub's text is unchanged.
    expect(q.pending.map((d) => draftBody(d.draft)).sort()).toEqual(base.pending.map((d) => draftBody(d.draft)).sort());
    await db.close();
    await plain.close();
  });

  it("the dev sign-in reads devAccountSnapshot; demoSnapshot (what the other tests count on) has no sent mail", () => {
    const src = fs.readFileSync(path.join(process.cwd(), "lib", "connectors", "resolve.ts"), "utf8");
    expect(src).toContain("return new FixtureConnector(devAccountSnapshot);");
    const s = demoSnapshot({ id: "x", email: "rae@example.com", timezone: "America/New_York" }, T0);
    expect(s.sentMeta).toBeUndefined();
    expect(s.sentSamples).toBeUndefined();
  });
});

describe("the console keeps itself current on two devices", () => {
  const src = fs.readFileSync(path.join(process.cwd(), "components", "Console.tsx"), "utf8");
  it("polls the version every 30 s while visible and in use, checks on focus, reloads on visibilitychange", () => {
    expect(POLL_MS).toBe(30_000);
    expect(src).toMatch(/import \{ ACTIVITY_EVENTS, type ActivityClock, POLL_MS, activityClock \} from "@\/lib\/client\/poll";/);
    expect(src).toMatch(/window\.setInterval\(\(\) => \{\n\s+if \(activity\.shouldPoll\(Date\.now\(\)\)\) void check\(\);\n\s+\}, POLL_MS\)/);
    expect(src).toMatch(/window\.addEventListener\("focus", onFocus\)/);
    expect(src).toMatch(/document\.visibilityState !== "visible"/);
    expect(src).toMatch(/fetch\("\/api\/queue\/version"/);
    expect(src).toMatch(/if \(version && version !== viewRef\.current\?\.version\) await load\(\)/);
  });

  // ultron P3-1: a visible tab nobody touches stops waking Neon after 10 minutes; G3 holds for anyone using it.
  it("the interval check stops after 10 minutes with no input and resumes on the next one", () => {
    expect(IDLE_AFTER_MS).toBe(10 * 60_000);
    expect([...ACTIVITY_EVENTS]).toEqual(["pointerdown", "keydown", "touchstart"]);
    const t0 = 1_000_000;
    const c = activityClock(t0);
    // A fresh load counts as use: G3's 35 s window holds from the first second.
    expect(c.shouldPoll(t0)).toBe(true);
    expect(c.shouldPoll(t0 + POLL_MS)).toBe(true);
    expect(c.shouldPoll(t0 + IDLE_AFTER_MS - 1)).toBe(true);
    expect(c.shouldPoll(t0 + IDLE_AFTER_MS)).toBe(false);
    expect(c.shouldPoll(t0 + 6 * 60 * 60_000)).toBe(false);
    // An input inside the window just moves the clock; the first one after an idle stretch says "check now".
    const d = activityClock(t0);
    expect(d.touch(t0 + 5 * 60_000)).toBe(false);
    expect(d.shouldPoll(t0 + 14 * 60_000)).toBe(true);
    expect(d.shouldPoll(t0 + 15 * 60_000)).toBe(false);
    expect(d.touch(t0 + 40 * 60_000)).toBe(true);
    expect(d.shouldPoll(t0 + 40 * 60_000 + POLL_MS)).toBe(true);
  });

  it("every input, focus and a return to the tab feed the clock; focus and visibility check whatever it says", () => {
    expect(src).toMatch(/for \(const type of ACTIVITY_EVENTS\) window\.addEventListener\(type, onUse, \{ capture: true, passive: true \}\);/);
    expect(src).toMatch(/for \(const type of ACTIVITY_EVENTS\) window\.removeEventListener\(type, onUse, \{ capture: true \}\);/);
    expect(src).toMatch(/const onUse = \(\) => \{\n\s+if \(activity\.touch\(Date\.now\(\)\)\) void check\(\);\n\s+\};/);
    expect(src).toMatch(/const onFocus = \(\) => \{\n\s+activity\.touch\(Date\.now\(\)\);\n\s+void check\(\);\n\s+\};/);
    const visible = src.slice(src.indexOf("const onVisible = () => {"), src.indexOf("const onFocus = () => {"));
    expect(visible).toMatch(/activity\.touch\(Date\.now\(\)\);/);
    expect(visible).toMatch(/void load\(\);/);
    // One clock per mount, so an effect re-run can't reset an idle tab to "in use".
    expect(src).toMatch(/const activity = \(activityRef\.current \?\?= activityClock\(Date\.now\(\)\)\);/);
  });
  it("a second tap while a decide is in flight is a no-op; a lost race never opens Gmail", () => {
    expect(src).toMatch(/if \(!current \|\| busy \|\| offline \|\| deciding\.current\) return;/);
    expect(src).toMatch(/handoff: r\.ok \? \(r\.handoff \?\? null\) : null/);
    expect(src).toMatch(/if \(r\.ok && r\.status === "handed_off" && r\.handoff && r\.handoff\.mode === "url" && path === "gmail-web"\)/);
  });
  it("the phone can open every pending decision: the list follows the card under 900 px", () => {
    const css = fs.readFileSync(path.join(process.cwd(), "app", "globals.css"), "utf8");
    expect(css).not.toMatch(/\.queue \{ display: none; \}/);
    expect(css).toMatch(/\.queue \{ order: 2;/);
    expect(src).toMatch(/aria-label="Previous decision"/);
    expect(src).toMatch(/aria-label="Next decision"/);
  });
});

describe("KQ-R1-01: after a decide tap, Keel never opens another card by itself", () => {
  const q = [{ id: "a" }, { id: "b" }, { id: "c" }];
  it("a lost answer parks on the tapped card, whatever the action", () => {
    for (const action of ["approve", "hold", "kill"] as const) {
      expect(afterDecide(action, "lost", q, "b")).toEqual({ parked: true, selectedId: null });
    }
  });
  it("an approve, or a result another device wrote, parks", () => {
    expect(afterDecide("approve", "ok", q, "a")).toEqual({ parked: true, selectedId: null });
    expect(afterDecide("approve", "refused", q, "a")).toEqual({ parked: true, selectedId: null });
    expect(afterDecide("hold", "already_decided", q, "a")).toEqual({ parked: true, selectedId: null });
    expect(afterDecide("kill", "already_decided", q, "c")).toEqual({ parked: true, selectedId: null });
  });
  it("a hold or kill the server answered steps to the neighbour", () => {
    expect(afterDecide("hold", "ok", q, "a")).toEqual({ parked: false, selectedId: "b" });
    expect(afterDecide("hold", "ok", q, "b")).toEqual({ parked: false, selectedId: "c" });
    expect(afterDecide("kill", "ok", q, "c")).toEqual({ parked: false, selectedId: "b" });
    expect(afterDecide("kill", "refused", [{ id: "a" }], "a")).toEqual({ parked: false, selectedId: null });
  });
  it("the console's lost-answer path parks through afterDecide and closes the editor", () => {
    const src = fs.readFileSync(path.join(process.cwd(), "components", "Console.tsx"), "utf8");
    const start = src.indexOf("// The answer was lost");
    const end = src.indexOf("deciding.current = false;", start);
    expect(start).toBeGreaterThan(0);
    const lost = src.slice(start, end);
    expect(lost).toMatch(/afterDecide\(action, "lost", pending, current\.id\)/);
    expect(lost).toMatch(/setParked\(next\.parked\);/);
    expect(lost).toMatch(/setSelectedId\(next\.selectedId\);/);
    expect(lost).toMatch(/setEditing\(false\);/);
  });
});
