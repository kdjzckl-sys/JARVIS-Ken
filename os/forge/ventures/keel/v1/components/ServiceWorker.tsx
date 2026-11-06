"use client";

import { useEffect } from "react";

// Registers /sw.js on every page (production builds only: a dev server's chunks change on every
// save, and caching them would serve stale code). Then hands the worker the /_next/static URLs this
// page already loaded, so the next launch can draw the app shell offline. Static build files only:
// the worker never caches an API response or a page that carries account data (public/sw.js).

function staticUrls(): string[] {
  const urls = new Set<string>();
  for (const e of performance.getEntriesByType("resource")) if (e.name.includes("/_next/static/")) urls.add(e.name);
  document.querySelectorAll<HTMLScriptElement>("script[src]").forEach((s) => {
    if (s.src.includes("/_next/static/")) urls.add(s.src);
  });
  document.querySelectorAll<HTMLLinkElement>('link[rel="stylesheet"][href]').forEach((l) => {
    if (l.href.includes("/_next/static/")) urls.add(l.href);
  });
  return [...urls];
}

export function ServiceWorkerRegistrar() {
  useEffect(() => {
    if (process.env.NODE_ENV !== "production" || !("serviceWorker" in navigator)) return;
    // A message to an outgoing worker is lost with it, so warm again when a new one takes control.
    const warm = (target: ServiceWorker | null | undefined) => target?.postMessage({ type: "keel:warm", urls: staticUrls() });
    const onControllerChange = () => warm(navigator.serviceWorker.controller);
    navigator.serviceWorker.addEventListener("controllerchange", onControllerChange);
    navigator.serviceWorker
      .register("/sw.js", { scope: "/", updateViaCache: "none" })
      .then(async () => warm((await navigator.serviceWorker.ready).active))
      .catch(() => undefined);
    return () => navigator.serviceWorker.removeEventListener("controllerchange", onControllerChange);
  }, []);
  return null;
}
