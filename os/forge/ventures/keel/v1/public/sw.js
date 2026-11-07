/* Keel service worker. Hand-written, no dependencies.
 *
 * What it caches, and the rule it keeps: NOTHING THAT BELONGS TO AN ACCOUNT. No API response, no
 * page HTML (every page is rendered for a signed-in user), no mail, no draft.
 *   /_next/static/*        cache-first. Content-hashed build files, the same for every user.
 *   /brand-icon/*, manifest stale-while-revalidate. Public, the same for every user.
 *   navigations            network only. Offline, the worker answers with its own offline shell
 *                          (OFFLINE_HTML below: static, no account data), never a cached page.
 *   /api/*                 never intercepted, never cached (auth, queue, decide, push, cron).
 *   anything cross-origin  never intercepted.
 * Caches are versioned (VERSION); activate deletes every keel-* cache this version doesn't use,
 * including keel-data-v1, where versions up to keel-v1-3 kept a copy of the queue.
 *
 * Push: every push shows a notification (iOS requires it). The payload is counts only; a click opens
 * Keel at a same-origin path from an allowlist, never at a URL taken as-is from the payload.
 */

const VERSION = "keel-v2-1";
const SHELL = "keel-shell-" + VERSION;
// Not versioned: /_next/static files are content-hashed and immutable, so a worker update must not
// throw them away. Old hashes linger until sign-out clears every keel-* cache.
const STATIC = "keel-static";
const KEEP = [SHELL, STATIC];
const SHELL_URLS = [
  "/manifest.webmanifest",
  "/brand-icon/any-192.png",
  "/brand-icon/any-512.png",
  "/brand-icon/maskable-512.png",
  "/brand-icon/apple-180.png",
  "/brand-icon/badge-96.png",
  "/brand-icon/icon.svg",
];

/** Deep-link targets a notification may open. Anything else opens the queue. */
const DEEP_LINKS = ["/", "/?focus=nudge", "/receipt", "/connections", "/settings", "/profile"];

self.addEventListener("install", (event) => {
  event.waitUntil(
    (async () => {
      const cache = await caches.open(SHELL);
      // Tolerant: one missing file must not abort the install.
      await Promise.all(
        SHELL_URLS.map(async (u) => {
          try {
            const res = await fetch(u, { cache: "reload", credentials: "omit" });
            if (res.ok) await cache.put(u, res);
          } catch (e) {
            /* offline during install: the runtime handler fills it later */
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

/* The offline shell: static, branded, self-contained (no script, no fetch), and it holds nothing
 * about the account. Retry is a plain link, which works under any CSP. */
const OFFLINE_HTML =
  '<!doctype html><html lang="en"><head><meta charset="utf-8">' +
  '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">' +
  '<meta name="theme-color" content="#091d1f"><title>Keel</title><style>' +
  "html,body{margin:0;background:#091d1f;color:#e7f1ee;font:16px/1.5 -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,Roboto,sans-serif}" +
  "main{max-width:560px;margin:0 auto;padding:max(15vh,env(safe-area-inset-top)) 16px max(32px,env(safe-area-inset-bottom))}" +
  "h1{font-size:28px;line-height:1.2;font-weight:600;margin:28px 0 0}p{color:#b8ccc9;margin:12px 0 0;max-width:60ch}" +
  "a{display:inline-flex;align-items:center;justify-content:center;min-height:48px;min-width:48px;padding:0 20px;margin-top:28px;" +
  "border-radius:12px;background:#e4bb65;color:#091d1f;font-weight:600;text-decoration:none}" +
  "a:focus-visible{outline:2px solid #e4bb65;outline-offset:2px}</style></head><body><main>" +
  '<svg width="40" height="40" viewBox="0 0 32 32" aria-hidden="true"><rect x="2" y="4" width="28" height="2" fill="#e7f1ee"/>' +
  '<path d="M11 8H19L18 20.5H14Z" fill="#e7f1ee"/>' +
  '<path d="M5 23C5 21.3 6.6 20 8.5 20H19C22.6 20 25.8 21.4 28 23C25.8 24.6 22.6 26 19 26H8.5C6.6 26 5 24.7 5 23Z" fill="#e4bb65"/></svg>' +
  "<h1>Keel is offline.</h1><p>Keel doesn't keep your mail or your queue on this device, so there is nothing to show until it can " +
  "reach the network. Nothing was sent.</p><a href=\"\">Try again</a></main></body></html>";

/* 200, not 503: a 503 navigation makes the browser log "Failed to load resource" as a console error
 * on every offline launch (QA KP-09), and the shell is a complete page, not a failure. no-store keeps
 * any cache from mistaking it for the real page; X-Keel-Offline marks it for tests and devtools. */
function offlineShell() {
  return new Response(OFFLINE_HTML, {
    status: 200,
    headers: { "content-type": "text/html; charset=utf-8", "cache-control": "no-store", "x-keel-offline": "1" },
  });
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

async function navigation(req) {
  try {
    return await fetch(req);
  } catch (e) {
    return offlineShell();
  }
}

self.addEventListener("fetch", (event) => {
  const req = event.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return;
  if (url.pathname.startsWith("/api/")) return;
  if (url.pathname.startsWith("/_next/static/")) {
    event.respondWith(cacheFirst(req, STATIC));
    return;
  }
  if (req.mode === "navigate") {
    event.respondWith(navigation(req));
    return;
  }
  if (url.pathname.startsWith("/brand-icon/") || url.pathname === "/manifest.webmanifest") {
    event.respondWith(staleWhileRevalidate(req, SHELL));
  }
});

/** A payload path, kept only if it is one of DEEP_LINKS exactly. */
function deepLink(p) {
  return typeof p === "string" && DEEP_LINKS.includes(p) ? p : "/";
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
        url: deepLink(d.url),
      };
    }
  } catch (e) {
    /* malformed payload: show the default text */
  }
  event.waitUntil(
    self.registration.showNotification(data.title, {
      body: data.body,
      tag: data.tag,
      // A newer push of the same kind replaces the old one; renotify so it still buzzes.
      renotify: true,
      icon: "/brand-icon/any-192.png",
      badge: "/brand-icon/badge-96.png",
      data: { url: data.url },
    }),
  );
});

self.addEventListener("notificationclick", (event) => {
  event.notification.close();
  const target = new URL(deepLink(event.notification.data && event.notification.data.url), self.location.origin).href;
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

/* The worker registers AFTER the first page has loaded its chunks, so nothing from that first
 * visit passed through it. "keel:warm" hands it the /_next/static URLs the page already has (same
 * origin, /_next/static/ only, at most 200), so the next launch draws offline. Build files only. */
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
      const res = await fetch(url.href, { credentials: "omit" });
      if (res.ok) await cache.put(url.href, res);
    } catch (e) {
      /* offline: the runtime handler fills it later */
    }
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
