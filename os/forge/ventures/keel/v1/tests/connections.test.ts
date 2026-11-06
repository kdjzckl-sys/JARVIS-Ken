import { randomBytes } from "node:crypto";
import { NextRequest } from "next/server";
import { afterAll, afterEach, describe, expect, it } from "vitest";
import { GOOGLE_SCOPES, buildAuthStart, completeCallback } from "@/lib/auth/google";
import { createSession, sessionCookieName } from "@/lib/auth/session";
import { DisconnectBusyError, connectionsView, describeGrant, disconnectGoogle } from "@/lib/connections";
import { GoogleConnector } from "@/lib/connectors/google";
import { connectorForUser } from "@/lib/connectors/resolve";
import { getDb, resetDbForTests } from "@/lib/db";
import { type Db, withUser } from "@/lib/db/client";
import { RECONSENT_NUDGE_FROM_MS, TESTING_TOKEN_LIFE_MS } from "@/lib/google-access";
import { PushSender } from "@/lib/push/sender";
import { accountView } from "@/lib/queue/repo";
import { claimRunSlot } from "@/lib/worker/pass";
import { fakeGoogle } from "./fixtures/google";
import { DAY_START, GOOGLE_ENV, NOW, makeGoogleUser } from "./google-helpers";
import { RecordingTransport, T0, count, freshDb, seedDecision } from "./helpers";

// The Connections screen: the grant shown is derived from the scopes Google returned (the "cannot
// send" proof), the Testing-mode 7-day clock, and disconnect.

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

const G = "https://www.googleapis.com/auth/";
const READ_ONLY = ["openid", `${G}userinfo.email`, `${G}gmail.readonly`, `${G}calendar.readonly`];
const can = (scopes: string[]) =>
  Object.fromEntries(describeGrant(scopes).capabilities.map((c) => [c.id, c.via.length > 0])) as Record<string, boolean>;

describe("the grant, derived from scopes (never hardcoded)", () => {
  it("the read-only grant reads mail and calendar and can't send, change, forward or move", () => {
    expect(can(READ_ONLY)).toEqual({
      read_mail: true,
      read_calendar: true,
      send_mail: false,
      change_mail: false,
      forward_mail: false,
      change_calendar: false,
    });
    expect(describeGrant(READ_ONLY).canSend).toBe(false);
  });

  // The mutant the brief asks for: add a scope to the stored token and the panel must turn red.
  it("adding any send-capable scope flips 'Send mail' to Can", () => {
    for (const s of [`${G}gmail.send`, `${G}gmail.compose`, `${G}gmail.modify`, "https://mail.google.com/"]) {
      expect(describeGrant([...READ_ONLY, s]).canSend, s).toBe(true);
      expect(can([...READ_ONLY, s]).send_mail, s).toBe(true);
    }
    expect(can([...READ_ONLY, `${G}calendar.events`]).change_calendar).toBe(true);
    expect(can([...READ_ONLY, `${G}gmail.settings.sharing`]).forward_mail).toBe(true);
  });

  it("lists every granted scope verbatim and labels one it doesn't know", () => {
    const g = describeGrant([...READ_ONLY, `${G}drive.readonly`]);
    expect(g.scopes.map((s) => s.scope)).toEqual([...READ_ONLY, `${G}drive.readonly`]);
    expect(g.scopes.find((s) => s.scope === `${G}drive.readonly`)).toMatchObject({ known: false, label: "A permission Keel doesn't recognize" });
    expect(describeGrant([]).capabilities.every((c) => c.via.length === 0)).toBe(true);
  });
});

describe("what the callback and the refresh store is what the screen shows", () => {
  const env = {
    KEEL_APP_URL: "http://localhost:3070",
    GOOGLE_CLIENT_ID: "test-client.apps.googleusercontent.com",
    GOOGLE_CLIENT_SECRET: "test-client-secret",
    KEEL_COOKIE_SECRET: randomBytes(32).toString("hex"),
    KEEL_TOKEN_KEYS: `1:${randomBytes(32).toString("base64")}`,
    KEEL_ALLOWED_EMAILS: "kenneth.test@example.com",
  } as unknown as NodeJS.ProcessEnv;

  async function signIn(db: Db, now: Date, refresh: string | null) {
    const s = buildAuthStart(env, now);
    const url = new URL(s.url);
    const nonce = url.searchParams.get("nonce")!;
    const claims = {
      iss: "https://accounts.google.com",
      aud: env.GOOGLE_CLIENT_ID,
      exp: Math.floor(now.getTime() / 1000) + 3600,
      nonce,
      sub: "1234567890",
      email: "kenneth.test@example.com",
      email_verified: true,
    };
    const enc = (o: object) => Buffer.from(JSON.stringify(o)).toString("base64url");
    const fake = (async () =>
      new Response(
        JSON.stringify({
          access_token: "ya29.test-access",
          ...(refresh ? { refresh_token: refresh } : {}),
          expires_in: 3599,
          scope: `${GOOGLE_SCOPES.join(" ")} ${G}userinfo.email`,
          token_type: "Bearer",
          id_token: `${enc({ alg: "RS256" })}.${enc(claims)}.sig`,
        }),
        { status: 200, headers: { "content-type": "application/json" } },
      )) as typeof fetch;
    const r = await completeCallback({ db, env, fetch: fake, now }, { code: "c", state: url.searchParams.get("state"), error: null }, s.cookie);
    if (!r.ok) throw new Error(r.code);
    return r.userId;
  }

  it("scopes come from Google's answer; consent time starts the 7-day clock; a consent with a new refresh token restarts it", async () => {
    const db = await db0();
    const t1 = new Date("2026-11-01T14:00:00Z");
    const userId = await signIn(db, t1, "1//first");
    const v1 = await connectionsView(db, userId, t1, env);
    expect(v1.google?.grant.scopes.map((s) => s.scope)).toEqual([...GOOGLE_SCOPES, `${G}userinfo.email`]);
    expect(v1.google?.grant.canSend).toBe(false);
    expect(v1.google?.consentedAt).toBe(t1.toISOString());
    expect(v1.google?.accessEndsAt).toBe(new Date(t1.getTime() + TESTING_TOKEN_LIFE_MS).toISOString());
    expect(v1.google?.reconsentSoon).toBe(false);

    // Day 5: the banner shows, here and on the console.
    const day5 = new Date(t1.getTime() + RECONSENT_NUDGE_FROM_MS + 60_000);
    expect((await connectionsView(db, userId, day5, env)).google?.reconsentSoon).toBe(true);
    expect((await accountView(db, userId, day5, env)).reconsentBy).toBe(v1.google?.accessEndsAt);
    // A verified (non-Testing) client: no clock at all.
    const verified = { ...env, KEEL_GOOGLE_OAUTH_TESTING: "false" } as NodeJS.ProcessEnv;
    expect((await connectionsView(db, userId, day5, verified)).google).toMatchObject({ accessEndsAt: null, reconsentSoon: false });
    expect((await accountView(db, userId, day5, verified)).reconsentBy).toBeNull();

    // Re-consent without a new refresh token: the old one (and its clock) stays.
    await signIn(db, day5, null);
    expect((await connectionsView(db, userId, day5, env)).google?.consentedAt).toBe(t1.toISOString());
    // Re-consent with a new refresh token: the clock restarts.
    await signIn(db, day5, "1//second");
    const v2 = await connectionsView(db, userId, day5, env);
    expect(v2.google).toMatchObject({ consentedAt: day5.toISOString(), reconsentSoon: false });
  });

  it("a token refresh records the scopes Google returned with it", async () => {
    const db = await db0();
    const u = await makeGoogleUser(db, { accessExpiresAt: new Date(NOW - 1000) });
    const g = fakeGoogle({ now: NOW, dayStartUtc: DAY_START });
    const refreshing = (async (url: RequestInfo | URL, init?: RequestInit) => {
      if (String(url) === "https://oauth2.googleapis.com/token") {
        return new Response(JSON.stringify({ access_token: "ya29.fresh", expires_in: 3599, scope: `${G}gmail.readonly ${G}calendar.readonly openid` }), {
          status: 200,
          headers: { "content-type": "application/json" },
        });
      }
      return g.fetch(url, init);
    }) as typeof fetch;
    const connector = new GoogleConnector({ db, env: GOOGLE_ENV, fetch: refreshing, push: new PushSender(new RecordingTransport()) });
    await connector.fetch({ id: u.userId, email: u.email, timezone: "America/New_York" }, T0);
    const stored = await withUser(db, u.userId, (tx) => tx.query<{ scopes: string[] }>("select scopes from keel.google_connections where user_id = $1", [u.userId]));
    expect(stored.rows[0]!.scopes).toEqual([`${G}gmail.readonly`, `${G}calendar.readonly`, "openid"]);
  });
});

describe("disconnect", () => {
  async function connectedUserWithMail(db: Db) {
    const u = await makeGoogleUser(db);
    const revoked: string[] = [];
    const fetchFn = (async (url: RequestInfo | URL, init?: RequestInit) => {
      if (String(url) === "https://oauth2.googleapis.com/revoke") {
        revoked.push(new URLSearchParams(String(init?.body)).get("token") ?? "");
        return new Response("", { status: 200 });
      }
      return new Response("unexpected", { status: 500 });
    }) as typeof fetch;
    const decided = await seedDecision(db, u.userId, "Hi", { source: "gmail" });
    // An item read but not drafted yet, with its body still held.
    await withUser(db, u.userId, (tx) =>
      tx.query(
        `insert into keel.inbox_items (user_id, source, external_id, kind, occurred_at, counterpart_addr, subject, body_text)
         values ($1, 'gmail', 'undrafted-1', 'email_in', now(), 'x@example.com', 'Later', 'body text')`,
        [u.userId],
      ),
    );
    return { ...u, revoked, fetchFn, decided };
  }

  it("revokes at Google, deletes the tokens, drops undrafted mail, purges every held body, keeps the queue", async () => {
    const db = await db0();
    const u = await connectedUserWithMail(db);
    const r = await disconnectGoogle(db, u.userId, { env: GOOGLE_ENV, fetch: u.fetchFn });
    expect(r).toEqual({ revoked: true });
    expect(u.revoked).toEqual(["1//refresh-token"]);
    expect(await count(db, "select count(*)::int as n from keel.google_connections where user_id = $1", [u.userId])).toBe(0);
    expect(await count(db, "select count(*)::int as n from keel.inbox_items where external_id = 'undrafted-1'")).toBe(0);
    expect(await count(db, "select count(*)::int as n from keel.inbox_items where user_id = $1 and body_text is not null", [u.userId])).toBe(0);
    expect(await count(db, "select count(*)::int as n from keel.decisions where id = $1", [u.decided])).toBe(1);
    // Nobody reads this account now, and the slot is free for the next pass.
    expect(await connectorForUser({ db, env: GOOGLE_ENV, fetch: u.fetchFn, push: null }, { id: u.userId, email: u.email, timezone: "America/New_York" })).toBeNull();
    expect(await count(db, "select count(*)::int as n from keel.worker_runs where user_id = $1 and status = 'running'", [u.userId])).toBe(0);
    const v = await connectionsView(db, u.userId, T0, GOOGLE_ENV);
    expect(v).toMatchObject({ kind: "google", google: null });
    expect((await accountView(db, u.userId, T0)).connection).toBeNull();
  });

  it("refuses while a pass is reading the account, and changes nothing", async () => {
    const db = await db0();
    const u = await connectedUserWithMail(db);
    expect(await claimRunSlot(db, u.userId, "test", new Date())).not.toBeNull();
    await expect(disconnectGoogle(db, u.userId, { env: GOOGLE_ENV, fetch: u.fetchFn })).rejects.toBeInstanceOf(DisconnectBusyError);
    expect(u.revoked).toEqual([]);
    expect(await count(db, "select count(*)::int as n from keel.google_connections where user_id = $1", [u.userId])).toBe(1);
  });

  describe("the route", () => {
    const saved = { ...process.env };
    afterEach(async () => {
      process.env = { ...saved };
      await resetDbForTests();
    });

    it("needs a session, same origin and an explicit confirm", async () => {
      process.env.KEEL_PGLITE_DIR = "memory://";
      delete process.env.KEEL_APP_URL;
      const db = await getDb();
      const u = await makeGoogleUser(db);
      const token = (await createSession(db, u.userId, "vitest")).token;
      const { POST } = await import("@/app/api/connections/google/disconnect/route");
      const call = (body: unknown, opts: { token?: string | null; origin?: string } = {}) =>
        POST(
          new NextRequest("http://localhost/api/connections/google/disconnect", {
            method: "POST",
            headers: {
              "content-type": "application/json",
              origin: opts.origin ?? "http://localhost",
              ...(opts.token === null ? {} : { cookie: `${sessionCookieName()}=${opts.token ?? token}` }),
            },
            body: JSON.stringify(body),
          }),
        );
      expect((await call({ confirm: "disconnect" }, { token: null })).status).toBe(401);
      expect((await call({ confirm: "disconnect" }, { origin: "https://evil.example" })).status).toBe(403);
      expect((await call({})).status).toBe(400);
      expect(await count(db, "select count(*)::int as n from keel.google_connections")).toBe(1);
    });
  });
});
