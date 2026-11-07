import fs from "node:fs";
import path from "node:path";
import { NextRequest } from "next/server";
import { afterEach, describe, expect, it } from "vitest";
import { createSession, resolveSession, revokeAllSessions, sessionCookieName } from "@/lib/auth/session";
import { getDb, resetDbForTests, withService } from "@/lib/db";
import { count, makeUser, subscribePush } from "./helpers";

// ultron 2026-11-07 P3-2: Remove is not revocation, and a lost phone's 30-day cookie could only be cut off
// with Delete everything. POST /api/auth/signout-all ends every live session of the signed-in user, this
// one included, and clears the cookie. Nobody else's sessions move.

const saved = { ...process.env };
afterEach(async () => {
  process.env = { ...saved };
  await resetDbForTests();
});

async function setup() {
  process.env.KEEL_PGLITE_DIR = "memory://";
  delete process.env.KEEL_APP_URL;
  const db = await getDb();
  const a = await makeUser(db, "rae@example.com");
  const phone = await createSession(db, a.userId, "Mozilla/5.0 (iPhone)");
  const laptop = await createSession(db, a.userId, "Mozilla/5.0 (Windows NT 10.0)");
  const b = await makeUser(db, "other@example.com", "Other Person");
  return { db, a, phone, laptop, b };
}

/** origin: undefined = this origin, null = no Origin header at all. */
const call = async (token: string | null, opts: { origin?: string | null; site?: string; body?: unknown } = {}) => {
  const { POST } = await import("@/app/api/auth/signout-all/route");
  return POST(
    new NextRequest("http://localhost/api/auth/signout-all", {
      method: "POST",
      headers: {
        "content-type": "application/json",
        ...(opts.origin === undefined ? { origin: "http://localhost" } : opts.origin ? { origin: opts.origin } : {}),
        ...(opts.site ? { "sec-fetch-site": opts.site } : {}),
        ...(token ? { cookie: `${sessionCookieName()}=${token}` } : {}),
      },
      body: JSON.stringify(opts.body === undefined ? { confirm: "everywhere" } : opts.body),
    }),
  );
};

const live = (db: Awaited<ReturnType<typeof getDb>>, userId: string) =>
  count(db, "select count(*)::int as n from keel.sessions where user_id = $1 and revoked_at is null", [userId]);

describe("POST /api/auth/signout-all", () => {
  it("refuses a cross-site request, no session and a missing confirm, and ends nothing", async () => {
    const { db, a, b } = await setup();
    // A valid session and a valid confirm: only the origin check stands in the way.
    expect((await call(a.token, { origin: "https://evil.example" })).status).toBe(403);
    expect((await call(a.token, { origin: null, site: "cross-site" })).status).toBe(403);
    expect((await call(a.token, { origin: null })).status).toBe(403);
    expect((await call(null)).status).toBe(401);
    expect((await call("x".repeat(43))).status).toBe(401);
    for (const body of [{}, { confirm: "yes" }, { confirm: "everywhere", extra: 1 }, "everywhere"]) {
      expect((await call(a.token, { body })).status, JSON.stringify(body)).toBe(400);
    }
    expect(await live(db, a.userId)).toBe(3);
    expect(await live(db, b.userId)).toBe(1);
  });

  it("ends every live session of the signed-in user, this one included, and clears this browser's cookie", async () => {
    const { db, a, phone, laptop } = await setup();
    // One session the user already signed out of keeps its original timestamp.
    const old = await createSession(db, a.userId, "old");
    await withService(db, (tx) => tx.query("update keel.sessions set revoked_at = now() - interval '2 days' where id = $1", [old.sessionId]));

    const res = await call(laptop.token);
    expect(res.status).toBe(200);
    expect(await res.json()).toEqual({ ok: true, ended: 3 });
    expect(res.headers.get("cache-control")).toBe("no-store");
    expect(res.headers.get("clear-site-data")).toBe('"cache"');
    const cookie = res.headers.get("set-cookie") ?? "";
    expect(cookie).toContain(`${sessionCookieName()}=;`);
    expect(cookie).toMatch(/Max-Age=0/i);
    expect(cookie).toMatch(/HttpOnly/i);

    // The lost phone's cookie, this laptop's and the first one all stop working at once.
    for (const t of [a.token, phone.token, laptop.token]) expect(await resolveSession(db, t)).toBeNull();
    expect(await live(db, a.userId)).toBe(0);
    const r = await withService(db, (tx) =>
      tx.query<{ ok: boolean }>("select revoked_at < now() - interval '1 day' as ok from keel.sessions where id = $1", [old.sessionId]),
    );
    expect(r.rows[0]!.ok).toBe(true);
    // A second call has no session left to use.
    expect((await call(phone.token)).status).toBe(401);
  });

  it("never touches another account: its sessions stay live and its cookie keeps working", async () => {
    const { db, a, b } = await setup();
    const b2 = await createSession(db, b.userId, "b-laptop");
    expect((await call(a.token)).status).toBe(200);
    expect(await live(db, b.userId)).toBe(2);
    expect(await resolveSession(db, b.token)).toEqual({ userId: b.userId, sessionId: b.sessionId });
    expect(await resolveSession(db, b2.token)).toEqual({ userId: b.userId, sessionId: b2.sessionId });
    // And the helper on its own: one user id, that user's sessions only; a bad id ends nothing.
    expect(await revokeAllSessions(db, b.userId)).toBe(2);
    expect(await revokeAllSessions(db, "not-a-uuid")).toBe(0);
  });

  it("leaves push subscriptions alone: Remove stops a device's pushes, signing out does not", async () => {
    const { db, a } = await setup();
    await subscribePush(db, a.userId, "https://fcm.googleapis.com/fcm/send/lost-phone");
    expect((await call(a.token)).status).toBe(200);
    expect(await count(db, "select count(*)::int as n from keel.push_subscriptions")).toBe(1);
  });
});

describe("the copy says what Remove and Sign out everywhere really do", () => {
  const read = (...p: string[]) => fs.readFileSync(path.join(process.cwd(), ...p), "utf8");
  it("Remove no longer claims Keel stops pushing for good, and points a lost phone to Sign out everywhere", () => {
    const route = read("app", "api", "push", "devices", "[id]", "route.ts");
    expect(route).not.toMatch(/no longer pushes/);
    expect(route).toContain("until that device opens Settings again. Lost the phone? Sign out everywhere.");
    const ui = read("components", "NotificationSettings.tsx");
    expect(ui).not.toMatch(/turn them on again from that device/);
    expect(ui).toMatch(/until that device opens Settings again, signed in/);
  });

  it("Settings > Devices has the control: a confirm step, then the route with its JSON confirm", () => {
    const ui = read("components", "NotificationSettings.tsx");
    expect(ui).toMatch(/onClick=\{\(\) => setConfirmAll\(true\)\}/);
    expect(ui).toMatch(/role="alertdialog" aria-labelledby="out-all-title"/);
    expect(ui).toMatch(/send\("\/api\/auth\/signout-all", "POST", \{ confirm: "everywhere" \}\)/);
    expect(ui).toMatch(/window\.location\.replace\("\/"\)/);
    // The route takes the user from the session, never from the request.
    const route = read("app", "api", "auth", "signout-all", "route.ts");
    expect(route).toMatch(/revokeAllSessions\(await getDb\(\), session\.userId\)/);
    expect(read("lib", "auth", "session.ts")).toMatch(/update keel\.sessions set revoked_at = now\(\) where user_id = \$1 and revoked_at is null returning id/);
  });
});
