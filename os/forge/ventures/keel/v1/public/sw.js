/* Keel service worker (phase 1). Hand-written, no dependencies.
 *
 * Caching:
 *   /_next/static/*   cache-first (content-hashed, immutable)
 *   navigations       network-first; the last good "/" is kept for offline launches
 *   /api/queue        network-first; the last good queue is kept and served offline with
 *                     x-keel-offline: 1, so the console can say it is stale and disable actions
 *   every other /api  never cached, never intercepted (auth, decide, push, cron)
 *   icons, manifest   stale-while-revalidate
 * The saved queue is the user's own data on their own device. Sign-out deletes every keel-* cache.
 *
 * Push: every push shows a notification (iOS requires it). The payload is only a count; a click
 * opens Keel at a same-origin path, never at a URL taken from the payload.
 */

const VERSION = "keel-v1-3";
const SHELL = "keel-shell-" + VERSION;
// Not versioned: /_next/static files are content-hashed and immutable, so a worker update must
// not throw them away (that broke the first offline launch after an update). Old hashes linger
// until sign-out clears every keel-* cache.
const STATIC = "keel-static";
const DATA = "keel-data-v1";
const KEEP = [SHELL, STATIC, DATA];
const SHELL_URLS = [
  "/",
  "/manifest.webmanifest",
  "/icons/icon-192.png",
  "/icons/icon-512.png",
  "/icons/apple-touch-icon.png",
  "/icons/badge-72.png",
  "/icons/icon.svg",
  "/icons/favicon-32.png",
];

self.addEventListener("install", (event) => {
  event.waitUntil(
    (async () => {
      const cache = await caches.open(SHELL);
      // One at a time and tolerant: a single missing file must not abort the install.
      await Promise.all(
        SHELL_URLS.map(async (u) => {
          try {
            const res = await fetch(u, { cache: "reload", credentials: "same-origin" });
            if (res.ok) await cache.put(u, res);
          } catch (e) {
            /* offline during install: the runtime handlers fill the cache later */
          }
        }),
      );
      await self.skipWaiting();
    })(),
  );
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    (async () => {
      const names = await caches.keys();
      await Promise.all(names.filter((n) => n.startsWith("keel-") && !KEEP.includes(n)).map((n) => caches.delete(n)));
      await self.clients.claim();
    })(),
  );
});

function offlinePage() {
  const html =
    '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">' +
    "<title>Keel</title><style>body{margin:0;background:#0F1F22;color:#EAF1ED;font:17px/1.55 system-ui,sans-serif}" +
    "main{max-width:560px;margin:0 auto;padding:12vh 16px}h1{font:600 32px/1.1 Georgia,serif}p{color:#AFC3BE}</style></head>" +
    "<body><main><h1>Keel is offline.</h1><p>Open Keel once with a connection and it will keep a copy of your queue on this device.</p></main></body></html>";
  return new Response(html, { status: 503, headers: { "content-type": "text/html; charset=utf-8" } });
}

async function cacheFirst(req, cacheName) {
  const cache = await caches.open(cacheName);
  const hit = await cache.match(req);
  if (hit) return hit;
  const res = await fetch(req);
  if (res.ok) await cache.put(req, res.clone());
  return res;
}

async function staleWhileRevalidate(req, cacheName) {
  const cache = await caches.open(cacheName);
  const hit = await cache.match(req);
  const refresh = fetch(req)
    .then(async (res) => {
      if (res.ok) await cache.put(req, res.clone());
      return res;
    })
    .catch(() => undefined);
  return hit || (await refresh) || new Response("", { status: 504 });
}

async function navigationNetworkFirst(req) {
  const isRoot = new URL(req.url).pathname === "/";
  try {
    const res = await fetch(req);
    if (isRoot && res.ok) await (await caches.open(SHELL)).put("/", res.clone());
    return res;
  } catch (e) {
    const cached = await (await caches.open(SHELL)).match("/");
    return cached || offlinePage();
  }
}

async function queueNetworkFirst(req) {
  const cache = await caches.open(DATA);
  try {
    const res = await fetch(req);
    if (res.status === 200) await cache.put("/api/queue", res.clone());
    else if (res.status === 401) await caches.delete(DATA);
    return res;
  } catch (e) {
    const cached = await cache.match("/api/queue");
    if (cached) {
      const headers = new Headers(cached.headers);
      headers.set("x-keel-offline", "1");
      return new Response(await cached.blob(), { status: 200, headers });
    }
    return new Response(JSON.stringify({ ok: false, code: "offline" }), {
      status: 503,
      headers: { "content-type": "application/json", "x-keel-offline": "1" },
    });
  }
}

self.addEventListener("fetch", (event) => {
  const req = event.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return;
  if (url.pathname.startsWith("/api/")) {
    if (url.pathname === "/api/queue") event.respondWith(queueNetworkFirst(req));
    return;
  }
  if (url.pathname.startsWith("/_next/static/")) {
    event.respondWith(cacheFirst(req, STATIC));
    return;
  }
  if (req.mode === "navigate") {
    event.respondWith(navigationNetworkFirst(req));
    return;
  }
  if (url.pathname.startsWith("/icons/") || url.pathname === "/manifest.webmanifest") {
    event.respondWith(staleWhileRevalidate(req, SHELL));
  }
});

function samePath(p) {
  return typeof p === "string" && p.startsWith("/") && !p.startsWith("//") && !p.includes("\\") ? p : "/";
}

self.addEventListener("push", (event) => {
  let data = { title: "Keel", body: "Decisions are waiting. Nothing has been sent.", tag: "keel-drafts", url: "/" };
  try {
    if (event.data) {
      const d = event.data.json();
      data = {
        title: typeof d.title === "string" ? d.title.slice(0, 60) : data.title,
        body: typeof d.body === "string" ? d.body.slice(0, 200) : data.body,
        tag: typeof d.tag === "string" ? d.tag.slice(0, 40) : data.tag,
        url: samePath(d.url),
      };
    }
  } catch (e) {
    /* malformed payload: show the default text */
  }
  event.waitUntil(
    self.registration.showNotification(data.title, {
      body: data.body,
      tag: data.tag,
      icon: "/icons/icon-192.png",
      badge: "/icons/badge-72.png",
      data: { url: data.url },
    }),
  );
});

self.addEventListener("notificationclick", (event) => {
  event.notification.close();
  const target = new URL(samePath(event.notification.data && event.notification.data.url), self.location.origin).href;
  event.waitUntil(
    (async () => {
      const wins = await self.clients.matchAll({ type: "window", includeUncontrolled: true });
      for (const w of wins) {
        if (new URL(w.url).origin === self.location.origin && "focus" in w) {
          await w.focus();
          if ("navigate" in w) await w.navigate(target).catch(() => undefined);
          return;
        }
      }
      await self.clients.openWindow(target);
    })(),
  );
});

/* The worker registers AFTER the first page has loaded its chunks and its queue, so nothing from
 * that first visit passed through it. "keel:warm" hands it the /_next/static URLs the page already
 * has; it caches those (same-origin, /_next/static/ only, at most 200) and the current queue, so the
 * very next launch works offline. Without this, an offline launch loads the cached shell and then
 * fails on every chunk. */
async function warm(urls) {
  const cache = await caches.open(STATIC);
  for (const u of urls.slice(0, 200)) {
    let url;
    try {
      url = new URL(u, self.location.origin);
    } catch (e) {
      continue;
    }
    if (url.origin !== self.location.origin || !url.pathname.startsWith("/_next/static/")) continue;
    if (await cache.match(url.href)) continue;
    try {
      const res = await fetch(url.href, { credentials: "same-origin" });
      if (res.ok) await cache.put(url.href, res);
    } catch (e) {
      /* offline: the runtime handler fills it later */
    }
  }
  try {
    const res = await fetch("/api/queue", { credentials: "same-origin", headers: { accept: "application/json" } });
    if (res.status === 200) await (await caches.open(DATA)).put("/api/queue", res);
  } catch (e) {
    /* offline */
  }
}

self.addEventListener("message", (event) => {
  const d = event.data || {};
  if (d.type === "keel:clear") {
    event.waitUntil(caches.keys().then((names) => Promise.all(names.filter((n) => n.startsWith("keel-")).map((n) => caches.delete(n)))));
  } else if (d.type === "keel:warm" && Array.isArray(d.urls)) {
    event.waitUntil(warm(d.urls.filter((u) => typeof u === "string")));
  }
});
