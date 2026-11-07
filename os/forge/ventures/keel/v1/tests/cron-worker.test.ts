import fs from "node:fs";
import path from "node:path";
import { describe, expect, it } from "vitest";
import worker, { MIN_SECRET_LENGTH, TIMEOUT_MS, trigger } from "../deploy/cron-worker/worker.js";

// The 15-minute trigger is Vercel Schedules (vercel.json, 2026-11-07). The Cloudflare Worker stays as an
// UNDEPLOYED fallback; if it is ever deployed it must send the Bearer header to the configured URL only, over
// https, and log nothing but a status code.

const SECRET = "s3cr3t-".repeat(6); // 42 chars, above the route's 32-char floor
const URL_ = "https://keel.example.app/api/cron/worker";
const ENV = { CRON_SECRET: SECRET, KEEL_WORKER_URL: URL_ };
const ROOT = path.resolve(__dirname, "..");

type Call = { url: string; init: RequestInit };
function fakeFetch(status: number, body = '{"ok":true,"users":1}') {
  const calls: Call[] = [];
  const fn = async (url: string, init: RequestInit) => {
    calls.push({ url, init });
    return new Response(body, { status });
  };
  return { calls, fn };
}
function logger() {
  const lines: string[] = [];
  return { lines, log: (l: string) => void lines.push(l) };
}
function noValueIn(lines: string[]) {
  const all = lines.join("\n");
  expect(all).not.toContain(SECRET);
  expect(all).not.toContain("keel.example.app");
  expect(all).not.toContain("users");
}

describe("keel-cron worker", () => {
  it("calls the configured URL with the Bearer header, a timeout, no redirects; logs the status only", async () => {
    const f = fakeFetch(200);
    const l = logger();
    expect(await trigger(ENV, f.fn, l.log)).toBe(200);
    expect(f.calls).toHaveLength(1);
    const c = f.calls[0]!;
    expect(c.url).toBe(URL_);
    expect(c.init.method).toBe("GET");
    expect((c.init.headers as Record<string, string>).Authorization).toBe(`Bearer ${SECRET}`);
    expect(c.init.redirect).toBe("manual");
    expect(c.init.signal).toBeInstanceOf(AbortSignal);
    expect(TIMEOUT_MS).toBe(70_000);
    expect(l.lines).toEqual(["keel-cron: status 200"]);
    noValueIn(l.lines);
  });

  it("a non-2xx status is logged as a number and fails the run, with no value in the error", async () => {
    for (const status of [401, 503, 302]) {
      const f = fakeFetch(status, `{"secret":"${SECRET}"}`);
      const l = logger();
      const err = await trigger(ENV, f.fn, l.log).catch((e: Error) => e);
      expect(err).toBeInstanceOf(Error);
      expect((err as Error).message).toBe(`keel-cron: status ${status}`);
      expect(l.lines).toEqual([`keel-cron: status ${status}`]);
      noValueIn(l.lines);
    }
  });

  it("a network error logs its name only, never its message (which can carry the host)", async () => {
    const l = logger();
    const boom = async () => {
      throw new TypeError(`fetch failed: getaddrinfo ENOTFOUND keel.example.app ${SECRET}`);
    };
    const err = await trigger(ENV, boom, l.log).catch((e: Error) => e);
    expect((err as Error).message).toBe("keel-cron: request failed");
    expect(l.lines).toEqual(["keel-cron: request failed (TypeError)"]);
    noValueIn(l.lines);
  });

  it("sends nothing when unconfigured, when the secret is short, or when the URL is not https", async () => {
    const bad = [
      {},
      { CRON_SECRET: SECRET },
      { KEEL_WORKER_URL: URL_ },
      { CRON_SECRET: "x".repeat(MIN_SECRET_LENGTH - 1), KEEL_WORKER_URL: URL_ },
      { CRON_SECRET: SECRET, KEEL_WORKER_URL: "http://keel.example.app/api/cron/worker" },
      { CRON_SECRET: SECRET, KEEL_WORKER_URL: "not a url" },
    ];
    for (const env of bad) {
      const f = fakeFetch(200);
      const l = logger();
      await expect(trigger(env, f.fn, l.log), JSON.stringify(Object.keys(env))).rejects.toThrow(/^keel-cron: /);
      expect(f.calls).toHaveLength(0);
      noValueIn(l.lines);
    }
  });

  it("the scheduled handler awaits the trigger, so a failure surfaces in the Cron Events log", async () => {
    const saved = globalThis.fetch;
    const calls: string[] = [];
    globalThis.fetch = (async (u: string) => {
      calls.push(String(u));
      return new Response("", { status: 401 });
    }) as typeof fetch;
    const savedLog = console.log;
    console.log = () => undefined;
    try {
      await expect(worker.scheduled({}, ENV)).rejects.toThrow("keel-cron: status 401");
      expect(calls).toEqual([URL_]);
    } finally {
      globalThis.fetch = saved;
      console.log = savedLog;
    }
  });
});

describe("the trigger config", () => {
  // vercel.com/docs/schedules/configuration + /limits + /handle-runs, read 2026-11-07: `schedules` is an object
  // keyed by name; a path target defaults to POST; Hobby allows */15 at most, with jitter fixed at 15 minutes.
  it("vercel.json: one Vercel Schedule, */15, GET to the cron route; no legacy crons block", async () => {
    const vercel = JSON.parse(fs.readFileSync(path.join(ROOT, "vercel.json"), "utf8")) as Record<string, unknown>;
    // Legacy Cron Jobs refuse */15 on Hobby at deploy time, and both blocks together run the pass twice.
    expect(vercel.crons).toBeUndefined();
    expect(vercel.schedules).toEqual({
      "keel-worker": { schedule: "*/15 * * * *", path: "/api/cron/worker", requestMethod: "GET" },
    });
    // No jitter key: Hobby always uses 15, and a value other than 15 is refused there.
    expect(Object.keys((vercel.schedules as Record<string, object>)["keel-worker"]!)).not.toContain("jitter");
    // The method the scheduler sends is the one the route answers, and the route outlasts nothing it shouldn't.
    const route = await import("../app/api/cron/worker/route");
    expect(typeof route.GET).toBe("function");
    expect(Object.keys(route)).not.toContain("POST");
    expect(route.maxDuration).toBe(60);
    // The fallback Worker, if ever deployed, waits longer than the route may run.
    expect(TIMEOUT_MS).toBeGreaterThan(route.maxDuration * 1000);
  });

  it("the Worker is marked an undeployed fallback, in the README and the source", () => {
    const readme = fs.readFileSync(path.join(ROOT, "deploy/cron-worker/README.md"), "utf8");
    expect(readme.split(/\r?\n/)[0]).toMatch(/UNDEPLOYED FALLBACK/);
    expect(readme).toMatch(/Do not deploy this unless Vercel Schedules stops working/);
    expect(readme).toMatch(/Never run wrangler inside the JARVIS repo/);
    expect(fs.readFileSync(path.join(ROOT, "deploy/cron-worker/worker.js"), "utf8")).toMatch(/^\/\/ keel-cron: an UNDEPLOYED FALLBACK/);
  });

  it("wrangler.toml (fallback) carries the */15 trigger and no secret, URL or account", () => {
    const toml = fs.readFileSync(path.join(ROOT, "deploy/cron-worker/wrangler.toml"), "utf8");
    expect(toml).toMatch(/^name = "keel-cron"$/m);
    expect(toml).toMatch(/^main = "worker\.js"$/m);
    expect(toml).toMatch(/^compatibility_date = "\d{4}-\d{2}-\d{2}"$/m);
    expect(toml).toMatch(/^\[triggers\]\r?\ncrons = \["\*\/15 \* \* \* \*"\]$/m);
    expect(toml).toMatch(/^workers_dev = false$/m);
    const settings = toml
      .split(/\r?\n/)
      .filter((l) => l.trim() && !l.trim().startsWith("#"))
      .join("\n");
    expect(settings).not.toMatch(/account_id|CRON_SECRET|KEEL_WORKER_URL|https?:\/\/|\[vars\]/);
  });

  it("the README pins one exact wrangler version everywhere", () => {
    const readme = fs.readFileSync(path.join(ROOT, "deploy/cron-worker/README.md"), "utf8");
    const pins = [...readme.matchAll(/wrangler@([^\s]+)/g)].map((m) => m[1]);
    expect(pins.length).toBeGreaterThanOrEqual(5);
    expect(new Set(pins).size).toBe(1);
    expect(pins[0]).toMatch(/^\d+\.\d+\.\d+$/);
  });
});
