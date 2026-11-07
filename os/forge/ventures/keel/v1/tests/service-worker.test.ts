import fs from "node:fs";
import path from "node:path";
import vm from "node:vm";
import { describe, expect, it } from "vitest";

// public/sw.js run in a sandbox: its one hard rule (nothing that belongs to an account is cached),
// the offline shell, and push deep links. Reads only public/sw.js, so the mutation runner's copy can run it.
// ---------------------------------------------------------------------------- the service worker

type Handler = (event: Record<string, unknown>) => void;

/** Loads public/sw.js in a sandbox with an in-memory Cache Storage and a scripted network. */
function loadWorker(network: (url: string) => Response | Promise<Response>) {
  const handlers: Record<string, Handler> = {};
  const stores = new Map<string, Map<string, Response>>();
  const key = (r: unknown) => new URL(typeof r === "string" ? r : (r as { url: string }).url, "https://keel.test").href;
  const caches = {
    async open(name: string) {
      if (!stores.has(name)) stores.set(name, new Map());
      const s = stores.get(name)!;
      return {
        async match(r: unknown) {
          return s.get(key(r))?.clone();
        },
        async put(r: unknown, res: Response) {
          s.set(key(r), res);
        },
      };
    },
    async keys() {
      return [...stores.keys()];
    },
    async delete(name: string) {
      return stores.delete(name);
    },
  };
  const shown: Array<{ title: string; options: { data: { url: string } } }> = [];
  const opened: string[] = [];
  const self = {
    location: new URL("https://keel.test/sw.js"),
    addEventListener: (type: string, fn: Handler) => {
      handlers[type] = fn;
    },
    skipWaiting: async () => undefined,
    clients: { claim: async () => undefined, matchAll: async () => [], openWindow: async (u: string) => void opened.push(u) },
    registration: { showNotification: async (title: string, options: { data: { url: string } }) => void shown.push({ title, options }) },
  };
  const fetched: string[] = [];
  const context = vm.createContext({
    self,
    caches,
    URL,
    Response,
    Headers,
    fetch: async (r: unknown) => {
      const u = key(r);
      fetched.push(u);
      return network(u);
    },
  });
  vm.runInContext(fs.readFileSync(path.join(process.cwd(), "public", "sw.js"), "utf8"), context);

  async function request(url: string, mode = "cors", method = "GET"): Promise<Response | undefined> {
    let responded: Promise<Response> | undefined;
    handlers.fetch!({ request: { url, mode, method }, respondWith: (p: Promise<Response>) => (responded = p) });
    return responded ? await responded : undefined;
  }
  async function dispatch(type: string, extra: Record<string, unknown>): Promise<void> {
    let wait: Promise<unknown> = Promise.resolve();
    handlers[type]!({ ...extra, waitUntil: (p: Promise<unknown>) => (wait = p) });
    await wait;
  }
  const cachedUrls = () => [...stores.values()].flatMap((s) => [...s.keys()]);
  return { request, dispatch, stores, cachedUrls, fetched, shown, opened };
}

describe("the service worker never caches what belongs to an account", () => {
  const ok = (body = "x") => new Response(body, { status: 200 });

  it("API calls are never intercepted, so neither cached nor served from cache", async () => {
    const w = loadWorker(() => ok('{"pending":[{"draft":"secret"}]}'));
    for (const p of ["/api/queue", "/api/profile", "/api/connections", "/api/auth/google/callback"]) {
      expect(await w.request(`https://keel.test${p}`)).toBeUndefined();
    }
    expect(w.cachedUrls()).toEqual([]);
  });

  it("pages go to the network every time and are never stored; offline gets the static shell", async () => {
    let online = true;
    const w = loadWorker(() => {
      if (!online) throw new TypeError("offline");
      return ok("<html>Rae's queue: Reply to Ines</html>");
    });
    for (const p of ["/", "/profile", "/connections", "/receipt"]) {
      const res = await w.request(`https://keel.test${p}`, "navigate");
      expect(await res!.text()).toContain("Reply to Ines");
    }
    expect(w.cachedUrls()).toEqual([]);
    online = false;
    const off = await w.request("https://keel.test/", "navigate");
    expect(off!.status).toBe(200);
    expect(off!.headers.get("cache-control")).toBe("no-store");
    expect(off!.headers.get("x-keel-offline")).toBe("1");
    const html = await off!.text();
    expect(html).toContain("Keel is offline.");
    expect(html).not.toContain("Ines");
  });

  it("build files and icons are cached; other origins are never touched", async () => {
    const w = loadWorker(() => ok("js"));
    await w.request("https://keel.test/_next/static/chunks/app.js");
    await w.request("https://keel.test/brand-icon/any-192.png");
    expect(await w.request("https://accounts.google.com/x")).toBeUndefined();
    expect(w.cachedUrls().sort()).toEqual(["https://keel.test/_next/static/chunks/app.js", "https://keel.test/brand-icon/any-192.png"]);
  });

  it("activate deletes the old queue cache the earlier worker kept", async () => {
    const w = loadWorker(() => ok());
    w.stores.set("keel-data-v1", new Map());
    w.stores.set("keel-shell-keel-v1-3", new Map());
    await w.dispatch("activate", {});
    expect([...w.stores.keys()]).not.toContain("keel-data-v1");
    expect([...w.stores.keys()]).not.toContain("keel-shell-keel-v1-3");
  });

  it("warm caches /_next/static only, never an API or a page", async () => {
    const w = loadWorker(() => ok());
    await w.dispatch("message", {
      data: { type: "keel:warm", urls: ["/_next/static/a.js", "/api/queue", "/", "https://evil.example/_next/static/b.js"] },
    });
    expect(w.cachedUrls()).toEqual(["https://keel.test/_next/static/a.js"]);
  });

  it("push shows the count and deep-links only to allowlisted same-origin screens", async () => {
    const w = loadWorker(() => ok());
    const push = (payload: unknown) => w.dispatch("push", { data: { json: () => payload } });
    await push({ title: "Your week with Keel", body: "1 draft", tag: "keel-week", url: "/receipt" });
    await push({ title: "Keel", body: "x", tag: "t", url: "https://evil.example/" });
    await push({ title: "Keel", body: "x", tag: "t", url: "//evil.example/" });
    await push({ title: "Keel", body: "x", tag: "t", url: "/?focus=nudge" });
    expect(w.shown.map((s) => s.options.data.url)).toEqual(["/receipt", "/", "/", "/?focus=nudge"]);
    await w.dispatch("notificationclick", { notification: { close: () => undefined, data: { url: "/connections" } } });
    await w.dispatch("notificationclick", { notification: { close: () => undefined, data: { url: "javascript:alert(1)" } } });
    expect(w.opened).toEqual(["https://keel.test/connections", "https://keel.test/"]);
  });
});
