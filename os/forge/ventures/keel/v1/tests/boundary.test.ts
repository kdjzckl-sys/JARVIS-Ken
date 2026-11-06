import { afterEach, describe, expect, it } from "vitest";
import { devToolsEnabled, googleOAuthEnabled } from "@/lib/config";
import { resetDbForTests } from "@/lib/db";
import { pgPoolConfig } from "@/lib/db/client";
import { checkCronAuth } from "@/lib/http/cron";
import { isSameOrigin } from "@/lib/http/guard";
import { AnthropicProvider, assertLoopback, providerFromEnv } from "@/lib/model";
import { DEADLINE_MARGIN_MS, deadlineFor } from "@/lib/worker/pass";
import { PushSubscriptionInput, isAllowedPushEndpoint } from "@/lib/push/validate";

// Edges of the system: the cron secret, push endpoints (SSRF), the Class A model routes, CSRF.

const SECRET = "s".repeat(40);
const env = (o: Record<string, string>) => o as unknown as NodeJS.ProcessEnv;

describe("cron route auth", () => {
  it("fails closed without a (long enough) secret, and compares in constant time", () => {
    expect(checkCronAuth(`Bearer ${SECRET}`, undefined)).toBe("not_configured");
    expect(checkCronAuth("Bearer short", "short")).toBe("not_configured");
    expect(checkCronAuth(null, SECRET)).toBe("unauthorized");
    expect(checkCronAuth(SECRET, SECRET)).toBe("unauthorized");
    expect(checkCronAuth(`bearer ${SECRET}`, SECRET)).toBe("unauthorized");
    expect(checkCronAuth(`Bearer ${SECRET}x`, SECRET)).toBe("unauthorized");
    expect(checkCronAuth(`Bearer ${SECRET}`, SECRET)).toBe("ok");
  });

  describe("the route handler", () => {
    const saved = { ...process.env };
    afterEach(async () => {
      process.env = { ...saved };
      await resetDbForTests();
    });

    // P3-4: one Anthropic call, retries included, ends inside the function, so a pass that starts
    // a call only when its worst case fits the deadline never dies with a billed call in flight.
    it("a model call's worst case fits inside the cron function's maxDuration", async () => {
      const route = await import("@/app/api/cron/worker/route");
      const provider = new AnthropicProvider({ apiKey: "sk-test-not-real" });
      const deadline = deadlineFor(route.maxDuration, 0);
      expect(provider.worstCaseMs).toBeGreaterThan(0);
      expect(provider.worstCaseMs).toBeLessThan(deadline);
      expect(deadline).toBe(route.maxDuration * 1000 - DEADLINE_MARGIN_MS);
    });

    it("503 unconfigured, 401 wrong secret, 200 with counts only when authorized", async () => {
      const { GET } = await import("@/app/api/cron/worker/route");
      delete process.env.CRON_SECRET;
      expect((await GET(new Request("http://localhost/api/cron/worker"))).status).toBe(503);
      process.env.CRON_SECRET = SECRET;
      expect((await GET(new Request("http://localhost/api/cron/worker", { headers: { authorization: "Bearer nope" } }))).status).toBe(401);
      process.env.KEEL_PGLITE_DIR = "memory://";
      process.env.KEEL_MODEL_PROVIDER = "stub";
      // Fails closed (V11-9): without KEEL_COOKIE_SECRET there is no fingerprint key, so no pass runs.
      delete process.env.KEEL_COOKIE_SECRET;
      expect((await GET(new Request("http://localhost/api/cron/worker", { headers: { authorization: `Bearer ${SECRET}` } }))).status).toBe(503);
      process.env.KEEL_COOKIE_SECRET = "c".repeat(64);
      const ok = await GET(new Request("http://localhost/api/cron/worker", { headers: { authorization: `Bearer ${SECRET}` } }));
      expect(ok.status).toBe(200);
      expect(await ok.json()).toEqual({ ok: true, users: 0, drafted: 0, paused: 0, errors: 0 });
    });
  });
});

describe("push endpoints (the server POSTs to them: SSRF allowlist)", () => {
  it("accepts the browser push services only", () => {
    for (const ok of [
      "https://fcm.googleapis.com/fcm/send/abc",
      "https://updates.push.services.mozilla.com/wpush/v2/abc",
      "https://web.push.apple.com/QAbc",
      "https://wns2-par02p.notify.windows.com/w/?token=abc",
    ]) {
      expect(isAllowedPushEndpoint(ok)).toBe(true);
    }
    for (const bad of [
      "http://fcm.googleapis.com/fcm/send/abc",
      "https://fcm.googleapis.com.evil.example/x",
      "https://evil.example/fcm.googleapis.com",
      "https://fcm.googleapis.com:8443/x",
      "https://user:pw@fcm.googleapis.com/x",
      "https://169.254.169.254/latest/meta-data",
      "https://localhost/x",
      "not a url",
    ]) {
      expect(isAllowedPushEndpoint(bad)).toBe(false);
    }
  });

  it("validates the subscription shape strictly", () => {
    const good = {
      endpoint: "https://fcm.googleapis.com/fcm/send/abc",
      expirationTime: null,
      keys: { p256dh: "B".repeat(87), auth: "A".repeat(22) },
    };
    expect(PushSubscriptionInput.safeParse(good).success).toBe(true);
    expect(PushSubscriptionInput.safeParse({ ...good, extra: 1 }).success).toBe(false);
    expect(PushSubscriptionInput.safeParse({ ...good, keys: { p256dh: "x", auth: "A".repeat(22) } }).success).toBe(false);
    expect(PushSubscriptionInput.safeParse({ ...good, endpoint: "https://evil.example/x" }).success).toBe(false);
  });
});

describe("Class A model routes", () => {
  it("Ollama must be on this machine", () => {
    for (const ok of ["http://127.0.0.1:11434", "http://localhost:11434", "http://[::1]:11434"]) expect(() => assertLoopback(ok)).not.toThrow();
    for (const bad of [
      "https://api.example.com",
      "http://10.0.0.5:11434",
      "http://127.0.0.1.nip.io:11434",
      "http://user:pw@127.0.0.1:11434",
      "ftp://127.0.0.1",
      "nonsense",
    ]) {
      expect(() => assertLoopback(bad)).toThrow();
    }
  });

  it("there is no open-model or revolver provider, and production must choose explicitly", () => {
    expect(() => providerFromEnv(env({ KEEL_MODEL_PROVIDER: "revolver" }))).toThrow();
    expect(() => providerFromEnv(env({ KEEL_MODEL_PROVIDER: "openai" }))).toThrow();
    expect(() => providerFromEnv(env({ NODE_ENV: "production" }))).toThrow();
    expect(() => providerFromEnv(env({ KEEL_MODEL_PROVIDER: "anthropic" }))).toThrow(/ANTHROPIC_API_KEY/);
    expect(() => providerFromEnv(env({ KEEL_MODEL_PROVIDER: "ollama", KEEL_OLLAMA_BASE_URL: "https://ollama.example.com", KEEL_OLLAMA_MODEL: "m" }))).toThrow();
    expect(providerFromEnv(env({})).name).toBe("stub");
    expect(providerFromEnv(env({ KEEL_MODEL_PROVIDER: "anthropic", ANTHROPIC_API_KEY: "sk-test-not-real" })).modelFor("triage")).toBe("claude-haiku-5-5");
    expect(providerFromEnv(env({ KEEL_MODEL_PROVIDER: "anthropic", ANTHROPIC_API_KEY: "sk-test-not-real" })).modelFor("draft")).toBe("claude-sonnet-5-5");
  });
});

describe("request guards and feature gates", () => {
  it("mutations must come from this origin", () => {
    const req = (headers: Record<string, string>) => new Request("http://localhost:3070/api/x", { method: "POST", headers });
    expect(isSameOrigin(req({ origin: "http://localhost:3070" }), env({}))).toBe(true);
    expect(isSameOrigin(req({ "sec-fetch-site": "same-origin" }), env({}))).toBe(true);
    expect(isSameOrigin(req({ origin: "https://evil.example" }), env({}))).toBe(false);
    expect(isSameOrigin(req({ origin: "http://localhost:3070", "sec-fetch-site": "cross-site" }), env({}))).toBe(false);
    expect(isSameOrigin(req({}), env({}))).toBe(false);
    expect(isSameOrigin(req({ origin: "http://localhost:3070" }), env({ KEEL_APP_URL: "https://keel.example.com" }))).toBe(false);
  });

  it("local runs accept the Host the browser used (next start reports localhost for 127.0.0.1)", () => {
    const req = (headers: Record<string, string>) => new Request("http://localhost:3070/api/x", { method: "POST", headers });
    expect(isSameOrigin(req({ host: "127.0.0.1:3070", origin: "http://127.0.0.1:3070" }), env({}))).toBe(true);
    expect(isSameOrigin(req({ host: "127.0.0.1:3070", origin: "https://evil.example" }), env({}))).toBe(false);
    expect(isSameOrigin(req({ host: "evil.example", origin: "http://127.0.0.1:3070" }), env({}))).toBe(false);
    // In production KEEL_APP_URL pins the one origin; the Host header is not consulted.
    expect(isSameOrigin(req({ host: "evil.example", origin: "https://evil.example" }), env({ KEEL_APP_URL: "https://keel.example.com" }))).toBe(false);
  });

  it("dev sign-in is off by default and never on Vercel; Google sign-in needs every secret", () => {
    expect(devToolsEnabled(env({}))).toBe(false);
    // N-1: no KEEL_APP_URL is no proof of locality, so dev tools stay off.
    expect(devToolsEnabled(env({ KEEL_DEV_LOGIN: "true" }))).toBe(false);
    expect(devToolsEnabled(env({ KEEL_DEV_LOGIN: "true", KEEL_APP_URL: "" }))).toBe(false);
    expect(devToolsEnabled(env({ KEEL_DEV_LOGIN: "true", KEEL_APP_URL: "http://localhost:3070" }))).toBe(true);
    expect(devToolsEnabled(env({ KEEL_DEV_LOGIN: "true", VERCEL: "1" }))).toBe(false);
    expect(googleOAuthEnabled(env({ KEEL_GOOGLE_OAUTH_ENABLED: "true" }))).toBe(false);
  });

  // P2-1: the gate has to prove it is local, not trust one Vercel system variable.
  it("dev tools stay off on any sign of a real deployment", () => {
    // The base is ON (loopback app URL), so each case below proves its own check. Without the URL,
    // N-1 alone turned every case off and the Vercel check went untested (mutant x4 survived, 11-02).
    const on = { KEEL_DEV_LOGIN: "true", KEEL_APP_URL: "http://localhost:3070" };
    expect(devToolsEnabled(env(on))).toBe(true);
    const fullOAuth = {
      KEEL_GOOGLE_OAUTH_ENABLED: "true",
      GOOGLE_CLIENT_ID: "test-client.apps.googleusercontent.com",
      GOOGLE_CLIENT_SECRET: "test-client-secret",
      KEEL_APP_URL: "http://localhost:3070",
      KEEL_TOKEN_KEYS: "1:AAAA",
      KEEL_COOKIE_SECRET: "c".repeat(64),
    };
    expect(devToolsEnabled(env({ ...on, VERCEL_ENV: "production" }))).toBe(false);
    expect(devToolsEnabled(env({ ...on, VERCEL_ENV: "preview" }))).toBe(false);
    expect(devToolsEnabled(env({ ...on, VERCEL_URL: "keel-abc123.vercel.app" }))).toBe(false);
    expect(devToolsEnabled(env({ ...on, VERCEL: "true" }))).toBe(false);
    expect(devToolsEnabled(env({ ...on, KEEL_APP_URL: "https://keel.example.com" }))).toBe(false);
    expect(devToolsEnabled(env({ ...on, KEEL_APP_URL: "http://127.0.0.1.nip.io:3070" }))).toBe(false);
    expect(devToolsEnabled(env({ ...on, KEEL_APP_URL: "not a url" }))).toBe(false);
    expect(devToolsEnabled(env({ ...on, ...fullOAuth }))).toBe(false);
    // Loopback origins are still local.
    for (const u of ["http://localhost:3070", "http://127.0.0.1:3070", "http://[::1]:3070"]) {
      expect(devToolsEnabled(env({ ...on, KEEL_APP_URL: u }))).toBe(true);
    }
  });
});

// P2-2 (code half): the database transport is pinned in code. The live pg_stat_ssl check waits
// for a real project.
describe("database TLS", () => {
  const URL_PLAIN = "postgresql://keel_app:pw@db.abcdefgh.supabase.co:5432/postgres";
  const CA = "-----BEGIN CERTIFICATE-----\nMIIBnotarealcertificate\n-----END CERTIFICATE-----";

  it("production requires a CA and verifies TLS against it", () => {
    expect(() => pgPoolConfig(URL_PLAIN, env({ NODE_ENV: "production" }))).toThrow(/KEEL_DB_CA_PEM/);
    expect(() => pgPoolConfig(URL_PLAIN, env({ VERCEL: "1" }))).toThrow(/KEEL_DB_CA_PEM/);
    expect(() => pgPoolConfig(URL_PLAIN, env({ NODE_ENV: "production", KEEL_DB_CA_PEM: "not a pem" }))).toThrow(/PEM/);
    const c = pgPoolConfig(URL_PLAIN, env({ NODE_ENV: "production", KEEL_DB_CA_PEM: CA }));
    expect(c.ssl).toEqual({ ca: CA, rejectUnauthorized: true });
    expect(c.connectionString).toBe(URL_PLAIN);
    // An env var that holds the PEM with literal \n escapes still works.
    const escaped = pgPoolConfig(URL_PLAIN, env({ NODE_ENV: "production", KEEL_DB_CA_PEM: CA.replace(/\n/g, "\\n") }));
    expect(escaped.ssl).toEqual({ ca: CA, rejectUnauthorized: true });
  });

  it("refuses a connection string whose TLS parameters would override the code", () => {
    for (const q of ["sslmode=disable", "sslmode=require", "sslmode=no-verify", "ssl=false", "sslrootcert=system", "SSLMODE=disable", "uselibpqcompat=true"]) {
      expect(() => pgPoolConfig(`${URL_PLAIN}?${q}`, env({ NODE_ENV: "production", KEEL_DB_CA_PEM: CA }))).toThrow(/TLS parameters/);
    }
    expect(pgPoolConfig(`${URL_PLAIN}?application_name=keel`, env({ NODE_ENV: "production", KEEL_DB_CA_PEM: CA })).ssl).toEqual({
      ca: CA,
      rejectUnauthorized: true,
    });
  });

  it("outside production, no CA means a plain local connection", () => {
    expect(pgPoolConfig("postgresql://localhost:5432/keel", env({})).ssl).toBeUndefined();
    // V11-12: outside production, going without a CA is allowed only for a LOCAL Postgres.
    expect(pgPoolConfig("postgresql://127.0.0.1:5432/keel", env({})).ssl).toBeUndefined();
    expect(() => pgPoolConfig("postgresql://keel_app:pw@db.abcdefgh.supabase.co:5432/postgres", env({}))).toThrow(/even in development/);
  });
});
