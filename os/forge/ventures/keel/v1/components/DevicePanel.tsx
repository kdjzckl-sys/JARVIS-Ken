"use client";

import { useCallback, useEffect, useState } from "react";
import { Icon } from "./Icons";

// Install + Web Push opt-in for THIS device, and the service worker that makes both work.
//   iPhone / iPad: Safari > Share > Add to Home Screen, then open Keel from the Home Screen. Web
//   Push exists only there (iOS 16.4+), and the permission prompt must come from a tap.
//   Android / desktop Chrome and Edge: the browser's install prompt, offered as a button.
// The service worker registers in production builds only (a dev server's chunks change on every
// save, and caching them would serve stale code).

interface BeforeInstallPromptEvent extends Event {
  prompt(): Promise<void>;
  userChoice: Promise<{ outcome: "accepted" | "dismissed" }>;
}

type PushState = "checking" | "unsupported" | "ios-install" | "unconfigured" | "default" | "denied" | "on" | "dev";

function b64urlToBytes(b64url: string): Uint8Array<ArrayBuffer> {
  const pad = "=".repeat((4 - (b64url.length % 4)) % 4);
  const raw = atob((b64url + pad).replace(/-/g, "+").replace(/_/g, "/"));
  const out = new Uint8Array(new ArrayBuffer(raw.length));
  for (let i = 0; i < raw.length; i++) out[i] = raw.charCodeAt(i);
  return out;
}

function isIos(): boolean {
  return /iPad|iPhone|iPod/.test(navigator.userAgent) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);
}

function isStandalone(): boolean {
  return window.matchMedia("(display-mode: standalone)").matches || (navigator as Navigator & { standalone?: boolean }).standalone === true;
}

const PROD = process.env.NODE_ENV === "production";

export function DevicePanel({
  vapidPublicKey,
  devTools,
  onRunPass,
}: {
  vapidPublicKey: string | null;
  devTools: boolean;
  onRunPass: () => Promise<void>;
}) {
  const [push, setPush] = useState<PushState>("checking");
  const [installEvent, setInstallEvent] = useState<BeforeInstallPromptEvent | null>(null);
  const [installed, setInstalled] = useState(false);
  const [note, setNote] = useState<string>("");
  const [busy, setBusy] = useState(false);

  const refresh = useCallback(async () => {
    setInstalled(isStandalone());
    if (!PROD) return setPush("dev");
    const supported = "serviceWorker" in navigator && "PushManager" in window && "Notification" in window;
    if (!supported) return setPush(isIos() && !isStandalone() ? "ios-install" : "unsupported");
    if (!vapidPublicKey) return setPush("unconfigured");
    if (Notification.permission === "denied") return setPush("denied");
    const reg = await navigator.serviceWorker.ready;
    const sub = await reg.pushManager.getSubscription();
    setPush(sub ? "on" : "default");
  }, [vapidPublicKey]);

  useEffect(() => {
    // Hand the worker what this page already loaded, so the next launch works offline. Sent when
    // the worker first becomes ready AND whenever a new worker takes control (an update), because
    // a message to the outgoing worker is lost with it.
    const warm = (target: ServiceWorker | null | undefined) => {
      if (!target) return;
      const urls = new Set<string>();
      for (const e of performance.getEntriesByType("resource")) if (e.name.includes("/_next/static/")) urls.add(e.name);
      document.querySelectorAll<HTMLScriptElement>("script[src]").forEach((s) => {
        if (s.src.includes("/_next/static/")) urls.add(s.src);
      });
      document.querySelectorAll<HTMLLinkElement>('link[rel="stylesheet"][href]').forEach((l) => {
        if (l.href.includes("/_next/static/")) urls.add(l.href);
      });
      target.postMessage({ type: "keel:warm", urls: [...urls] });
    };
    const onControllerChange = () => warm(navigator.serviceWorker.controller);
    if (PROD && "serviceWorker" in navigator) {
      navigator.serviceWorker.addEventListener("controllerchange", onControllerChange);
      navigator.serviceWorker
        .register("/sw.js", { scope: "/" })
        .then(async () => warm((await navigator.serviceWorker.ready).active))
        .catch(() => setNote("This browser refused the service worker, so offline and push are off here."));
    }
    const onPrompt = (e: Event) => {
      e.preventDefault();
      setInstallEvent(e as BeforeInstallPromptEvent);
    };
    const onInstalled = () => {
      setInstallEvent(null);
      setInstalled(true);
    };
    window.addEventListener("beforeinstallprompt", onPrompt);
    window.addEventListener("appinstalled", onInstalled);
    void refresh();
    return () => {
      window.removeEventListener("beforeinstallprompt", onPrompt);
      window.removeEventListener("appinstalled", onInstalled);
      if ("serviceWorker" in navigator) navigator.serviceWorker.removeEventListener("controllerchange", onControllerChange);
    };
  }, [refresh]);

  async function turnOn() {
    if (!vapidPublicKey) return;
    setBusy(true);
    setNote("");
    try {
      const permission = await Notification.requestPermission();
      if (permission !== "granted") {
        setPush(permission === "denied" ? "denied" : "default");
        return;
      }
      const reg = await navigator.serviceWorker.ready;
      const sub = await reg.pushManager.subscribe({ userVisibleOnly: true, applicationServerKey: b64urlToBytes(vapidPublicKey) });
      const res = await fetch("/api/push/subscribe", {
        method: "POST",
        headers: { "content-type": "application/json" },
        body: JSON.stringify(sub.toJSON()),
      });
      if (!res.ok) {
        await sub.unsubscribe();
        setNote("The server didn't accept this device's push subscription.");
        return;
      }
      setPush("on");
      setNote("Pushes are on for this device.");
    } catch {
      setNote("Couldn't turn pushes on in this browser.");
    } finally {
      setBusy(false);
    }
  }

  async function turnOff() {
    setBusy(true);
    try {
      const reg = await navigator.serviceWorker.ready;
      const sub = await reg.pushManager.getSubscription();
      if (sub) {
        await fetch("/api/push/subscribe", {
          method: "DELETE",
          headers: { "content-type": "application/json" },
          body: JSON.stringify({ endpoint: sub.endpoint }),
        });
        await sub.unsubscribe();
      }
      setPush("default");
      setNote("Pushes are off for this device.");
    } finally {
      setBusy(false);
    }
  }

  async function testPush() {
    setBusy(true);
    try {
      const res = await fetch("/api/push/test", { method: "POST", headers: { "content-type": "application/json" }, body: "{}" });
      const body = (await res.json()) as { message?: string };
      setNote(body.message ?? "Sent.");
    } finally {
      setBusy(false);
    }
  }

  async function install() {
    if (!installEvent) return;
    await installEvent.prompt();
    await installEvent.userChoice;
    setInstallEvent(null);
  }

  async function runPass() {
    setBusy(true);
    try {
      await onRunPass();
    } finally {
      setBusy(false);
    }
  }

  let line: string;
  switch (push) {
    case "checking":
      line = "Checking this device.";
      break;
    case "dev":
      line = "Offline use and pushes need the production build (npm run build, then npm start). This is the dev server.";
      break;
    case "ios-install":
      line = "On iPhone or iPad: tap Share, then Add to Home Screen, then open Keel from the Home Screen. Pushes only reach the installed app (iOS 16.4 or later).";
      break;
    case "unsupported":
      line = "This browser can't receive Keel's pushes. Open Keel in Safari on iOS 16.4+, or in Chrome or Edge.";
      break;
    case "unconfigured":
      line = "Pushes aren't configured on this server yet (no VAPID key).";
      break;
    case "denied":
      line = "Notifications are blocked for Keel in this browser's settings. Allow them there to get the push.";
      break;
    case "on":
      line = "This device gets the push when Keel drafts something. A push never contains your mail, only the count.";
      break;
    default:
      line = "Get a push on this device when Keel drafts something. It says how many decisions are waiting, never what's in them.";
  }

  return (
    <section className="device" aria-labelledby="device-title">
      <h2 id="device-title">This device</h2>
      <p>{line}</p>
      {installed ? <p>Keel is installed here.</p> : null}
      <div className="device-actions">
        {push === "default" && (
          <button type="button" className="btn btn-quiet" onClick={turnOn} disabled={busy}>
            <Icon name="bell" size={18} />
            Turn on pushes
          </button>
        )}
        {push === "on" && (
          <>
            <button type="button" className="btn btn-quiet" onClick={testPush} disabled={busy}>
              <Icon name="bell" size={18} />
              Send a test push
            </button>
            <button type="button" className="btn btn-quiet" onClick={turnOff} disabled={busy}>
              Turn off pushes
            </button>
          </>
        )}
        {installEvent && !installed && (
          <button type="button" className="btn btn-quiet" onClick={install}>
            <Icon name="download" size={18} />
            Install Keel
          </button>
        )}
        {devTools && (
          <button type="button" className="btn btn-quiet" onClick={runPass} disabled={busy}>
            <Icon name="play" size={18} />
            Run a worker pass now
          </button>
        )}
      </div>
      <p aria-live="polite">{note}</p>
    </section>
  );
}
