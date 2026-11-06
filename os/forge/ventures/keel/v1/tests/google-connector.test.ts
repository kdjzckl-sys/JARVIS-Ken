import { afterEach, beforeEach, describe, expect, it } from "vitest";
import { connectorForUser } from "@/lib/connectors/resolve";
import { FIRST_PASS_LOOKBACK_MS, GOOGLE_CALL_TIMEOUT_MS, GoogleConnector, INBOX_PAGE, LIST_PAGE, MAX_LIST_PAGES, RECONNECT_PUSH } from "@/lib/connectors/google";
import { accountView } from "@/lib/queue/repo";
import { decryptToken, parseKeyRing, tokenAad } from "@/lib/crypto/tokens";
import { type Db, withService } from "@/lib/db/client";
import { PushSender } from "@/lib/push/sender";
import type { Draft } from "@/lib/types";
import { runUserPass } from "@/lib/worker/pass";
import { FORGED_TO, SELF, fakeGoogle, inboxMessages } from "./fixtures/google";
import { DAY_START, GOOGLE_ENV, NOW, makeGoogleUser } from "./google-helpers";
import { RecordingTransport, T0, count, freshDb, subscribePush, workerDeps } from "./helpers";

// GoogleConnector against recorded-shape Gmail and Calendar JSON (tests/fixtures/google.ts). No
// network, no real keys: fetch is a fake that records every request.

const dbs: Db[] = [];
async function db0(): Promise<Db> {
  const d = await freshDb();
  dbs.push(d);
  return d;
}
// One embedded Postgres per test, closed as soon as the test ends (the box has little RAM).
afterEach(async () => {
  for (const d of dbs.splice(0)) await d.close();
});

function connector(db: Db, f: typeof fetch, transport = new RecordingTransport()) {
  return new GoogleConnector({ db, env: GOOGLE_ENV, fetch: f, push: new PushSender(transport) });
}

const user = (id: string) => ({ id, email: SELF, timezone: "America/New_York" });
const isMeta = (url: string) => url.includes("format=metadata") && url.includes("/messages/");
const isFull = (url: string) => url.includes("format=full");

describe("Gmail, delete-first", () => {
  let db: Db;
  beforeEach(async () => {
    db = await db0();
  });

  it("reads headers for every listed message and bodies only for the ones a person may be waiting on; never an attachment", async () => {
    const { userId } = await makeGoogleUser(db);
    const g = fakeGoogle({ now: NOW, dayStartUtc: DAY_START });
    const snap = await connector(db, g.fetch).fetch(user(userId), T0);

    const meta = g.log.filter((r) => isMeta(r.url)).map((r) => /messages\/([^?]+)/.exec(r.url)![1]);
    const full = g.log.filter((r) => isFull(r.url) && r.url.includes("/messages/m-")).map((r) => /messages\/([^?]+)/.exec(r.url)![1]);
    expect(meta.sort()).toEqual(["m-cafe", "m-dev", "m-ines", "m-inject", "m-news", "m-noreply", "m-promo"]);
    // Bulk, promotions and automated senders never had their bodies fetched.
    expect(full.sort()).toEqual(["m-cafe", "m-dev", "m-ines", "m-inject"]);
    expect(g.log.some((r) => /attachments/i.test(r.url))).toBe(false);
    // Read-only: every request is a GET to Gmail/Calendar, or the token endpoint.
    for (const r of g.log) expect(r.method === "GET" || r.url === "https://oauth2.googleapis.com/token").toBe(true);
    for (const r of g.log.filter((x) => x.method === "GET")) expect(r.auth).toBe("Bearer ya29.cached-access");
    expect(snap.inbound.map((m) => m.externalId).sort()).toEqual(["m-cafe", "m-dev", "m-ines", "m-inject"]);
  });

  it("parses text/plain over HTML, strips an HTML-only body, decodes by charset, and records participants and a differing Reply-To", async () => {
    const { userId } = await makeGoogleUser(db);
    const g = fakeGoogle({ now: NOW, dayStartUtc: DAY_START });
    const snap = await connector(db, g.fetch).fetch(user(userId), T0);
    const by = new Map(snap.inbound.map((m) => [m.externalId, m]));
    expect(by.get("m-ines")!.body).toBe("Hi,\n\nCould you send the October numbers before Friday?\n\nInes");
    expect(by.get("m-ines")!.fromName).toBe("Halvorsen, Ines");
    expect(by.get("m-ines")!.participants!.sort()).toEqual([SELF, "ines@fabrikam.example", "partners@fabrikam.example"]);
    const dev = by.get("m-dev")!.body;
    expect(dev).toContain("Can we move the review to Thursday?");
    expect(dev).not.toMatch(/steal|<p>|color:red/);
    expect(by.get("m-cafe")!.body).toBe("Café at noon?");
    expect(by.get("m-inject")!.replyTo).toBe("records@evil.example");
    expect(by.get("m-ines")!.replyTo).toBeNull();
  });

  it("reads at most 50 inbound messages per pass", async () => {
    const { userId } = await makeGoogleUser(db);
    const g = fakeGoogle({ now: NOW, dayStartUtc: DAY_START, extraInbox: 70 });
    await connector(db, g.fetch).fetch(user(userId), T0);
    const list = g.log.find((r) => r.url.includes("labelIds=INBOX"))!;
    // Listing asks for Gmail's maximum page (R-1); reading stays at INBOX_PAGE.
    expect(new URL(list.url).searchParams.get("maxResults")).toBe(String(LIST_PAGE));
    expect(LIST_PAGE).toBe(500);
    expect(g.log.filter((r) => isMeta(r.url)).length).toBe(INBOX_PAGE);
  });

  const cursorOf = async (userId: string): Promise<number> => {
    const c = await withService(db, (tx) => tx.query<{ ms: string | null }>("select gmail_cursor_ms::text as ms from keel.google_connections where user_id = $1", [userId]));
    return Number(c.rows[0]?.ms ?? 0);
  };
  const listCalls = (g: ReturnType<typeof fakeGoogle>) => g.log.filter((r) => r.url.includes("labelIds=INBOX"));

  // T8 (ultron V11-6). 60 extra messages plus the 7 base ones, newer than the cursor, and the server
  // returns 10 ids per page: the 4-page bound lists 40 of the 67 and the 27 OLDEST are never listed.
  it("T8: when the page bound cuts the walk short, the cursor does not pass the oldest unlisted message", async () => {
    const { userId } = await makeGoogleUser(db);
    const g = fakeGoogle({ now: NOW, dayStartUtc: DAY_START, extraInbox: 60, pageCap: 10 });
    const snap = await connector(db, g.fetch).fetch(user(userId), T0);
    await snap.commit!();
    // Precondition: the walk followed nextPageToken exactly to the bound and no further.
    expect(listCalls(g)).toHaveLength(MAX_LIST_PAGES);
    expect(listCalls(g)[1]!.url).toContain("pageToken=10");
    // Listed: the newest 40 (7 base + x0..x32). Unlisted: x33..x59; the oldest of them is x59, and
    // every unlisted message is older than every listed one.
    const oldestUnlisted = NOW - 6 * 3_600_000 - 59 * 1000;
    expect(g.log.some((r) => r.url.includes("/messages/m-x32?"))).toBe(true);
    expect(g.log.some((r) => r.url.includes("/messages/m-x33?"))).toBe(false);
    expect(await cursorOf(userId)).toBeLessThan(oldestUnlisted);
    // What was listed is still read and kept: the pass is not discarded.
    expect(snap.inbound.map((m) => m.externalId).sort()).toEqual(["m-cafe", "m-dev", "m-ines", "m-inject"]);
  });

  it("T8 control: 40 messages on one page are all handled and the cursor moves to the newest", async () => {
    const { userId } = await makeGoogleUser(db);
    const g = fakeGoogle({ now: NOW, dayStartUtc: DAY_START, extraInbox: 33 });
    const snap = await connector(db, g.fetch).fetch(user(userId), T0);
    await snap.commit!();
    expect(listCalls(g)).toHaveLength(1);
    expect(g.log.filter((r) => isMeta(r.url) && r.url.includes("/messages/m-")).length).toBe(40);
    const newest = Math.max(...inboxMessages(NOW).map((m) => Number(m.internalDate)));
    expect(await cursorOf(userId)).toBe(newest);
    expect(snap.inbound).toHaveLength(4);
  });

  it("T8: a burst over 50 that fits the bound is read oldest-first, 50 per pass, and the cursor stops at the 50th", async () => {
    const { userId } = await makeGoogleUser(db);
    // 67 messages, 30 per page: three list calls, everything listed, nothing truncated.
    const g = fakeGoogle({ now: NOW, dayStartUtc: DAY_START, extraInbox: 60, pageCap: 30 });
    const snap = await connector(db, g.fetch).fetch(user(userId), T0);
    await snap.commit!();
    expect(listCalls(g)).toHaveLength(3);
    expect(g.log.filter((r) => isMeta(r.url) && r.url.includes("/messages/m-")).length).toBe(INBOX_PAGE);
    // The OLDEST 50 are x10..x59; the 7 base messages and x0..x9 wait for the next pass.
    expect(g.log.some((r) => r.url.includes("/messages/m-ines?"))).toBe(false);
    expect(await cursorOf(userId)).toBe(NOW - 6 * 3_600_000 - 10 * 1000);
    // The next pass picks up from there and reads the rest, base messages included.
    const g2 = fakeGoogle({ now: NOW, dayStartUtc: DAY_START, extraInbox: 60, pageCap: 30 });
    const snap2 = await connector(db, g2.fetch).fetch(user(userId), T0);
    expect(snap2.inbound.map((m) => m.externalId).sort()).toEqual(["m-cafe", "m-dev", "m-ines", "m-inject"]);
  });

  it("a 503 stops reading with no retry, and the cursor stops before the unread message", async () => {
    const { userId } = await makeGoogleUser(db);
    const g = fakeGoogle({ now: NOW, dayStartUtc: DAY_START, failMeta: ["m-inject"] });
    const snap = await connector(db, g.fetch).fetch(user(userId), T0);
    expect(g.log.filter((r) => r.url.includes("/messages/m-inject?format=metadata"))).toHaveLength(1);
    await snap.commit!();
    const c = await withService(db, (tx) => tx.query<{ ms: string }>("select gmail_cursor_ms::text as ms from keel.google_connections where user_id = $1", [userId]));
    // m-inject (now - 2h) was never read, so the cursor is at or before the message just older than it.
    expect(Number(c.rows[0]!.ms)).toBeLessThan(NOW - 2 * 3_600_000);
  });

  it("a failed read on the OLDEST message holds the cursor, even when newer mail behind it was handled", async () => {
    const { userId } = await makeGoogleUser(db);
    // m-ines (now - 5h) is the oldest listed message and its headers answer 503. Reads go oldest first, four at a time, so the newer bulk mail in that first batch is
    // still read and dropped on its headers, so it counts as handled; a cursor that moved past m-ines
    // to it would skip m-ines forever (mutant g4 survived the 503 test above, 11-02).
    const g = fakeGoogle({ now: NOW, dayStartUtc: DAY_START, failMeta: ["m-ines"] });
    const snap = await connector(db, g.fetch).fetch(user(userId), T0);
    // Precondition: the newer bulk message really was handled, or this test can't tell break from continue.
    expect(g.log.some((r) => r.url.includes("/messages/m-promo?format=metadata"))).toBe(true);
    await snap.commit!();
    const c = await withService(db, (tx) => tx.query<{ ms: string | null }>("select gmail_cursor_ms::text as ms from keel.google_connections where user_id = $1", [userId]));
    expect(Number(c.rows[0]?.ms ?? 0)).toBeLessThan(NOW - 5 * 3_600_000);
  });

  // T10 (ultron R-1). The 11-06 wedge: more than 200 INBOX messages newer than the cursor, real
  // people the newest. With 50-id pages the 4-page walk listed 200, held the cursor, and re-read the
  // same window forever. Gmail's 500-id pages list it all, so the walk drains oldest first.
  const setCursor = (userId: string, ms: number) =>
    withService(db, (tx) => tx.query("update keel.google_connections set gmail_cursor_ms = $2 where user_id = $1", [userId, ms]));
  const skippedOf = async (userId: string) =>
    (await withService(db, (tx) => tx.query<{ ms: string | null }>("select skipped_before_ms::text as ms from keel.google_connections where user_id = $1", [userId]))).rows[0]?.ms ?? null;

  it("T10: 250 bulk messages newer than the cursor: pass 1 reads the oldest (x249) first and the cursor moves; the real people surface by pass 6", async () => {
    const { userId } = await makeGoogleUser(db);
    await setCursor(userId, NOW - 7 * 3_600_000);
    const seen: string[] = [];
    let last = await cursorOf(userId);
    for (let pass = 1; pass <= 6; pass++) {
      const g = fakeGoogle({ now: NOW, dayStartUtc: DAY_START, extraInbox: 250 });
      const snap = await connector(db, g.fetch).fetch(user(userId), T0);
      await snap.commit!();
      // Positive control: every pass really listed and read (one page holds all 257 ids).
      expect(listCalls(g), `pass ${pass}`).toHaveLength(1);
      expect(g.log.filter((r) => isMeta(r.url) && r.url.includes("/messages/m-")).length, `pass ${pass}`).toBe(pass < 6 ? INBOX_PAGE : 7);
      if (pass === 1) {
        expect(g.log.some((r) => r.url.includes("/messages/m-x249?"))).toBe(true);
        expect(g.log.some((r) => r.url.includes("/messages/m-x199?"))).toBe(false);
      }
      const now = await cursorOf(userId);
      expect(now, `pass ${pass}: the cursor moves`).toBeGreaterThan(last);
      last = now;
      seen.push(...snap.inbound.map((m) => m.externalId));
    }
    expect(seen.sort()).toEqual(["m-cafe", "m-dev", "m-ines", "m-inject"]);
    expect(await skippedOf(userId)).toBeNull();
  });

  it("T10: more than 2,000 newer messages behind an old cursor: one bounded catch-up to the 3-day horizon, recorded and shown; the next pass drains normally", async () => {
    const { userId } = await makeGoogleUser(db);
    const horizon = NOW - FIRST_PASS_LOOKBACK_MS;
    await setCursor(userId, NOW - 5 * 86_400_000);
    // 2,100 bulk messages 3 minutes apart: x0 is 6 h old, x2099 about 4.6 days old; with the 7 base
    // messages, 2,107 are newer than the cursor and the 4 x 500 walk is cut by its bound.
    const opts = { now: NOW, dayStartUtc: DAY_START, extraInbox: 2100, extraSpacingMs: 180_000 };
    const g = fakeGoogle(opts);
    const snap = await connector(db, g.fetch).fetch(user(userId), T0);
    await snap.commit!();
    expect(listCalls(g)).toHaveLength(MAX_LIST_PAGES);
    expect(g.log.filter((r) => isMeta(r.url) && r.url.includes("/messages/m-")).length).toBe(INBOX_PAGE);
    // Re-anchored at the horizon (the oldest listed message is older than it), and the skip is recorded.
    expect(snap.skippedBefore?.getTime()).toBe(horizon);
    expect(await cursorOf(userId)).toBe(horizon);
    expect(Number(await skippedOf(userId))).toBe(horizon);
    expect((await accountView(db, userId, T0)).skippedMailBefore).toBe(new Date(horizon).toISOString());
    // A week later the line is gone from the console.
    expect((await accountView(db, userId, new Date(NOW + 8 * 86_400_000))).skippedMailBefore).toBeNull();

    // Pass 2: everything after the horizon fits the walk; it reads the oldest 50 of it and moves on.
    const g2 = fakeGoogle(opts);
    const snap2 = await connector(db, g2.fetch).fetch(user(userId), T0);
    await snap2.commit!();
    expect(listCalls(g2).length).toBeLessThan(MAX_LIST_PAGES);
    expect(snap2.skippedBefore).toBeUndefined();
    expect(await cursorOf(userId)).toBeGreaterThan(horizon);
    expect(Number(await skippedOf(userId))).toBe(horizon);
  });

  it("T10: a first pass cut by the bound anchors the cursor at its own horizon, skipping nothing", async () => {
    const { userId } = await makeGoogleUser(db);
    const g = fakeGoogle({ now: NOW, dayStartUtc: DAY_START, extraInbox: 60, pageCap: 10 });
    const snap = await connector(db, g.fetch).fetch(user(userId), T0);
    await snap.commit!();
    expect(listCalls(g)).toHaveLength(MAX_LIST_PAGES);
    expect(await cursorOf(userId)).toBe(NOW - FIRST_PASS_LOOKBACK_MS);
    expect(snap.skippedBefore).toBeUndefined();
    expect(await skippedOf(userId)).toBeNull();
  });

  it("T10 control: a list page that fails mid-walk holds the cursor and skips nothing, even behind an old cursor", async () => {
    const { userId } = await makeGoogleUser(db);
    const old = NOW - 5 * 86_400_000;
    await setCursor(userId, old);
    const g = fakeGoogle({ now: NOW, dayStartUtc: DAY_START, extraInbox: 60, pageCap: 10, failListPage: 2 });
    const snap = await connector(db, g.fetch).fetch(user(userId), T0);
    await snap.commit!();
    expect(listCalls(g)).toHaveLength(2);
    expect(await cursorOf(userId)).toBe(old);
    expect(await skippedOf(userId)).toBeNull();
  });

  it("no Google call starts once its worst case would outlive the deadline", async () => {
    const { userId } = await makeGoogleUser(db);
    const g = fakeGoogle({ now: NOW, dayStartUtc: DAY_START });
    const snap = await connector(db, g.fetch).fetch(user(userId), T0, { deadlineAt: Date.now() + GOOGLE_CALL_TIMEOUT_MS - 500 });
    expect(g.log).toHaveLength(0);
    expect(snap.inbound).toHaveLength(0);
  });
});

describe("sent mail and calendar", () => {
  it("a sent message whose thread has no later inbound is awaiting; quoted text is stripped from the user's own words", async () => {
    const db = await db0();
    const { userId } = await makeGoogleUser(db);
    const g = fakeGoogle({ now: NOW, dayStartUtc: DAY_START });
    const snap = await connector(db, g.fetch).fetch(user(userId), T0, { withStyleSamples: true });
    expect(snap.awaiting.map((a) => [a.externalId, a.toAddr])).toEqual([["s-contoso", "ap@contoso.example"]]);
    expect(snap.awaiting[0]!.lastBody).toBe("Hi Contoso team,\n\nInvoice 1042 is attached, due in net 15.\n\nThanks,\nFounder");
    expect(snap.sentSamples!.map((s) => s.externalId).sort()).toEqual(["s-contoso", "s-dev", "s-ines"]);
    // Without a due profile refresh, no sent bodies are read beyond the one awaiting a nudge.
    const g2 = fakeGoogle({ now: NOW, dayStartUtc: DAY_START });
    await connector(db, g2.fetch).fetch(user(userId), T0);
    expect(g2.log.filter((r) => isFull(r.url) && r.url.includes("/messages/s-")).map((r) => /messages\/([^?]+)/.exec(r.url)![1])).toEqual(["s-contoso"]);
  });

  it("authorship is Gmail's SENT label, not the From header: a forged own-address message is never 'the user wrote last' (V11-2, T1)", async () => {
    const db = await db0();
    const { userId } = await makeGoogleUser(db);
    for (const labels of [["INBOX"], ["SPAM"], ["INBOX", "TRASH"]]) {
      const g = fakeGoogle({ now: NOW, dayStartUtc: DAY_START, forgedSelfLabels: labels });
      const snap = await connector(db, g.fetch).fetch(user(userId), T0, { withStyleSamples: true });
      const tag = labels.join(",");
      expect(snap.awaiting.map((a) => a.toAddr), tag).not.toContain(FORGED_TO);
      expect(snap.awaiting.map((a) => a.externalId), tag).not.toContain("f-self");
      expect((snap.sentSamples ?? []).map((s) => s.externalId), tag).not.toContain("f-self");
      expect((snap.sentMeta ?? []).map((s) => s.externalId), tag).not.toContain("f-self");
    }
    // Control: the same message carrying Gmail's SENT label IS the user's, so the test can tell.
    const g = fakeGoogle({ now: NOW, dayStartUtc: DAY_START, forgedSelfLabels: ["SENT"] });
    const snap = await connector(db, g.fetch).fetch(user(userId), T0);
    expect(snap.awaiting.map((a) => [a.externalId, a.toAddr])).toContainEqual(["f-self", FORGED_TO]);
  });

  it("spam or trash landing last in a thread doesn't hide that the user is waiting on a reply (V11-2)", async () => {
    const db = await db0();
    const { userId } = await makeGoogleUser(db);
    const g = fakeGoogle({ now: NOW, dayStartUtc: DAY_START, spamLastInContoso: true });
    const snap = await connector(db, g.fetch).fetch(user(userId), T0);
    expect(snap.awaiting.map((a) => [a.externalId, a.toAddr])).toEqual([["s-contoso", "ap@contoso.example"]]);
  });

  it("selfResponse comes from the self attendee; all-day and cancelled events are dropped; recurring ids and links are kept", async () => {
    const db = await db0();
    const { userId } = await makeGoogleUser(db);
    const g = fakeGoogle({ now: NOW, dayStartUtc: DAY_START });
    const snap = await connector(db, g.fetch).fetch(user(userId), T0);
    const by = new Map(snap.events.map((e) => [e.externalId, e]));
    expect([...by.keys()].sort()).toEqual(["e-board", "e-invite", "e-review", "e-standup_20261030"]);
    expect(by.get("e-board")).toMatchObject({ selfResponse: "accepted", organizerSelf: false });
    expect(by.get("e-review")).toMatchObject({ selfResponse: "accepted", organizerSelf: true, htmlLink: "https://www.google.com/calendar/event?eid=cmV2aWV3" });
    expect(by.get("e-review")!.attendees).toEqual([{ email: "dev@team.example", name: "Dev Okoro" }]);
    expect(by.get("e-invite")!.selfResponse).toBe("needsAction");
    expect(by.get("e-standup_20261030")!.recurringEventId).toBe("rec-standup");
    const cal = g.log.find((r) => r.url.includes("/calendar/v3/"))!;
    const q = new URL(cal.url).searchParams;
    expect(q.get("singleEvents")).toBe("true");
    expect(q.get("timeMin")).toBe(T0.toISOString());
    expect(q.get("timeMax")).toBe(new Date(NOW + 2 * 86_400_000).toISOString());
  });
});

describe("tokens", () => {
  it("a refresh that comes back with a different grant is revoked, marks the connection, and reads nothing (V11-1, T2)", async () => {
    const db = await db0();
    const READ_ONLY = "openid email https://www.googleapis.com/auth/gmail.readonly https://www.googleapis.com/auth/calendar.readonly";
    const { userId } = await makeGoogleUser(db, { accessExpiresAt: new Date(NOW - 1000) });
    const g = fakeGoogle({ now: NOW, dayStartUtc: DAY_START, refreshScope: `${READ_ONLY} https://www.googleapis.com/auth/gmail.send` });
    await connector(db, g.fetch).fetch(user(userId), T0).catch(() => undefined);
    expect(g.revoked).toEqual(["1//refresh-token"]);
    expect(g.log.filter((r) => r.url.includes("gmail.googleapis.com") || r.url.includes("/calendar/"))).toHaveLength(0);
    const status = async (id: string) =>
      (await withService(db, (tx) => tx.query<{ status: string }>("select status from keel.google_connections where user_id = $1", [id]))).rows[0]!.status;
    expect(await status(userId)).toBe("error");
    // Control: the exact read-only grant on refresh is accepted and reads mail.
    const ok = await makeGoogleUser(db, { accessExpiresAt: new Date(NOW - 1000), email: "second@example.com" });
    const g2 = fakeGoogle({ now: NOW, dayStartUtc: DAY_START, refreshScope: READ_ONLY });
    await connector(db, g2.fetch).fetch({ id: ok.userId, email: "second@example.com", timezone: "America/New_York" }, T0);
    expect(g2.revoked).toEqual([]);
    expect(await status(ok.userId)).toBe("active");
  });

  it("invalid_client on refresh marks the connection error instead of retrying every pass (V11-7)", async () => {
    const db = await db0();
    const { userId } = await makeGoogleUser(db, { accessExpiresAt: new Date(NOW - 1000) });
    const g = fakeGoogle({ now: NOW, dayStartUtc: DAY_START, token: "invalid_client" });
    await connector(db, g.fetch).fetch(user(userId), T0).catch(() => undefined);
    const c = await withService(db, (tx) => tx.query<{ status: string }>("select status from keel.google_connections where user_id = $1", [userId]));
    expect(c.rows[0]!.status).toBe("error");
  });

  it("a Gmail 403 rateLimitExceeded stops the pass like a 429 (V11-7)", async () => {
    const db = await db0();
    const { userId } = await makeGoogleUser(db);
    // m-ines is the oldest listed message, so it is in the first batch (oldest first, four at a time); nothing new starts after it.
    const g = fakeGoogle({ now: NOW, dayStartUtc: DAY_START, rateLimitMeta: ["m-ines"] });
    await connector(db, g.fetch).fetch(user(userId), T0).catch(() => undefined);
    expect(g.log.filter((r) => isMeta(r.url)).length).toBeLessThan(7);
  });

  it("an expired access token is refreshed with the stored refresh token and stored encrypted", async () => {
    const db = await db0();
    const { userId } = await makeGoogleUser(db, { accessExpiresAt: new Date(NOW - 1000) });
    const g = fakeGoogle({ now: NOW, dayStartUtc: DAY_START });
    await connector(db, g.fetch).fetch(user(userId), T0);
    const tok = g.log.filter((r) => r.url === "https://oauth2.googleapis.com/token");
    expect(tok).toHaveLength(1);
    const form = new URLSearchParams(tok[0]!.body!);
    expect(form.get("grant_type")).toBe("refresh_token");
    expect(form.get("refresh_token")).toBe("1//refresh-token");
    for (const r of g.log.filter((x) => x.method === "GET")) expect(r.auth).toBe("Bearer ya29.refreshed-access");
    const row = await withService(db, (tx) =>
      tx.query<{ access_token_enc: Uint8Array; access_token_expires_at: Date }>("select access_token_enc, access_token_expires_at from keel.google_connections where user_id = $1", [userId]),
    );
    const enc = Buffer.from(row.rows[0]!.access_token_enc);
    expect(enc.includes(Buffer.from("ya29.refreshed-access"))).toBe(false);
    expect(decryptToken(parseKeyRing(GOOGLE_ENV.KEEL_TOKEN_KEYS), enc, tokenAad(userId, "access_token_enc"))).toBe("ya29.refreshed-access");
    expect(new Date(row.rows[0]!.access_token_expires_at).getTime()).toBe(NOW + 3599 * 1000);
  });

  it("invalid_grant marks the connection needs_reconsent, pushes Reconnect Google once, and the user is never retried", async () => {
    const db = await db0();
    const { userId } = await makeGoogleUser(db, { accessExpiresAt: new Date(NOW - 1000) });
    await subscribePush(db, userId);
    const transport = new RecordingTransport();
    const g = fakeGoogle({ now: NOW, dayStartUtc: DAY_START, token: "invalid_grant" });
    const deps = workerDeps(db, { connector: connector(db, g.fetch, transport), transport });
    const r = await runUserPass(deps, userId, "test");
    expect(r.status).toBe("needs_reconsent");
    expect(g.log.filter((x) => x.url === "https://oauth2.googleapis.com/token")).toHaveLength(1);
    expect(g.log.filter((x) => x.method === "GET")).toHaveLength(0);
    expect(transport.sent.map((s) => JSON.parse(s.payload))).toEqual([RECONNECT_PUSH]);
    const st = await withService(db, (tx) => tx.query<{ status: string }>("select status from keel.google_connections where user_id = $1", [userId]));
    expect(st.rows[0]!.status).toBe("needs_reconsent");
    const run = await withService(db, (tx) => tx.query<{ status: string }>("select status from keel.worker_runs where id = $1", [r.runId]));
    expect(run.rows[0]!.status).toBe("needs_reconsent");
    // The resolver now reads nobody for this user: no connector, no pass, no second push, no loop.
    const resolved = await connectorForUser({ db, env: GOOGLE_ENV, fetch: g.fetch, push: new PushSender(transport) }, user(userId));
    expect(resolved).toBeNull();
    expect(transport.sent).toHaveLength(1);
  });
});

describe("a full pass on the user's own account", () => {
  it("ingests mail as gmail and calendar as gcal, drafts only to the thread, uses the user's sign-off, purges bodies, and learns a profile", async () => {
    const db = await db0();
    const { userId } = await makeGoogleUser(db);
    const g = fakeGoogle({ now: NOW, dayStartUtc: DAY_START });
    const deps = workerDeps(db, { connector: connector(db, g.fetch) });
    const r = await runUserPass(deps, userId, "test");
    expect(r.status).toBe("ok");

    const items = await withService(db, (tx) =>
      tx.query<{ external_id: string; source: string; kind: string; body_text: string | null; processed_at: Date | null }>(
        "select external_id, source, kind, body_text, processed_at from keel.inbox_items where user_id = $1",
        [userId],
      ),
    );
    for (const it of items.rows) expect(it.source).toBe(it.kind === "calendar_conflict" ? "gcal" : "gmail");
    expect(items.rows.filter((i) => i.kind === "calendar_conflict")).toHaveLength(1);
    // Retention: once drafted, the raw body is gone and nothing of it is kept (no fingerprint: V11-9).
    for (const it of items.rows.filter((i) => i.processed_at)) expect(it.body_text).toBeNull();

    const decisions = await withService(db, (tx) =>
      tx.query<{ kind: string; draft: Draft; context: { facts?: Array<[string, string]> } }>("select kind, draft, context from keel.decisions where user_id = $1", [userId]),
    );
    expect(decisions.rows.map((d) => d.kind).sort()).toEqual(["calendar_move", "nudge", "reply", "reply", "reply", "reply"]);
    for (const d of decisions.rows) {
      const to = d.draft.kind === "calendar_move" ? d.draft.notify.to : d.draft.to;
      for (const p of to) expect(p.email).not.toBe("records@evil.example");
    }
    const inject = decisions.rows.find((d) => d.draft.kind === "reply" && d.draft.to[0]!.email === "billing@desk.example")!;
    expect(inject.context.facts).toEqual([["Reply-To (not used)", "records@evil.example"]]);
    // The draft uses the user's own sign-off, learned from their sent mail before drafting.
    const ines = decisions.rows.find((d) => d.draft.kind === "reply" && d.draft.to[0]!.email === "ines@fabrikam.example")!;
    expect(ines.draft.kind === "reply" && ines.draft.body.endsWith("Thanks,\nFounder")).toBe(true);

    const facts = await withService(db, (tx) =>
      tx.query<{ kind: string; fact_key: string; value: Record<string, unknown>; source_ids: string[] }>(
        "select kind, fact_key, value, source_ids from keel.profile_facts where user_id = $1",
        [userId],
      ),
    );
    const f = (kind: string, key: string) => facts.rows.find((x) => x.kind === kind && x.fact_key === key);
    expect(f("style", "signoff")?.value).toEqual({ text: "Thanks,\nFounder" });
    expect(f("style", "greeting")?.value).toEqual({ text: "Hi" });
    expect(f("commitment", "rec-standup")?.value).toMatchObject({ title: "Team standup" });
    expect(f("person", "dev@team.example")?.value).toMatchObject({ relation: "teammate", address: "dev@team.example" });
    expect(f("person", "ap@contoso.example")).toBeDefined();
    expect(f("role", "team")).toBeDefined();
    for (const x of facts.rows) expect(x.source_ids.length).toBeGreaterThan(0);
    // Derived facts only: no fact holds a message body.
    expect(JSON.stringify(facts.rows)).not.toMatch(/October numbers before Friday|forward the October/);
    // One batched profile call, logged like any other call (stub-triage-1: four triages + one profile).
    const ledger = await withService(db, (tx) => tx.query<{ model: string; calls: number }>("select model, calls from keel.usage_ledger where user_id = $1 order by model", [userId]));
    expect(ledger.rows).toEqual([
      { model: "stub-draft-1", calls: 6 },
      { model: "stub-triage-1", calls: 5 },
    ]);

    // A rerun drafts nothing and asks no model anything (idempotent; the profile isn't due).
    const again = await runUserPass(workerDeps(db, { connector: connector(db, fakeGoogle({ now: NOW, dayStartUtc: DAY_START }).fetch) }), userId, "test");
    expect(again).toMatchObject({ status: "ok", decisionsDrafted: 0, modelCalls: 0 });
    expect(await count(db, "select count(*)::int as n from keel.executions")).toBe(0);
  });
});
