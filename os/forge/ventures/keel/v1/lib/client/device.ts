// Browser-side facts about THIS device: is Keel installed, is it iOS, can it take Web Push, and the
// Android/desktop install prompt. Client code only (every function touches window or navigator).

export interface BeforeInstallPromptEvent extends Event {
  prompt(): Promise<void>;
  userChoice: Promise<{ outcome: "accepted" | "dismissed" }>;
}

export function isIos(): boolean {
  // iPadOS 13+ reports a Mac user agent; touch points give it away.
  return /iPad|iPhone|iPod/.test(navigator.userAgent) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);
}

/** Launched from the home screen / as an installed app. */
export function isStandalone(): boolean {
  return (
    window.matchMedia("(display-mode: standalone)").matches ||
    window.matchMedia("(display-mode: minimal-ui)").matches ||
    (navigator as Navigator & { standalone?: boolean }).standalone === true
  );
}

/** iOS / iPadOS major.minor from the user agent, or null if it can't tell. */
export function iosVersion(ua: string = navigator.userAgent): [number, number] | null {
  const os = /OS (\d+)[_.](\d+)/.exec(ua);
  if (os && /iPhone|iPad|iPod/.test(ua)) return [Number(os[1]), Number(os[2])];
  const safari = /Version\/(\d+)\.(\d+).*Safari/.exec(ua);
  return safari ? [Number(safari[1]), Number(safari[2])] : null;
}

/** Web Push on iOS: 16.4 or later, and only inside the home-screen app. */
export function iosSupportsPush(v: [number, number] | null): boolean {
  return v === null ? true : v[0] > 16 || (v[0] === 16 && v[1] >= 4);
}

export type PushSupport =
  | "supported"
  /** iOS in a Safari tab: push exists only once Keel is on the home screen. */
  | "ios-needs-install"
  /** iOS older than 16.4: no Web Push at all. */
  | "ios-too-old"
  | "unsupported";

export function pushSupport(): PushSupport {
  const ios = isIos();
  if (ios && !iosSupportsPush(iosVersion())) return "ios-too-old";
  const has = "serviceWorker" in navigator && "PushManager" in window && "Notification" in window;
  if (has) return "supported";
  if (ios && !isStandalone()) return "ios-needs-install";
  return "unsupported";
}

// The install prompt fires once per page load, often before React mounts. Captured here at module
// load so any component (the one-time prompt, the settings screen) can offer it.
let deferred: BeforeInstallPromptEvent | null = null;
const listeners = new Set<() => void>();
if (typeof window !== "undefined") {
  window.addEventListener("beforeinstallprompt", (e) => {
    e.preventDefault();
    deferred = e as BeforeInstallPromptEvent;
    listeners.forEach((l) => l());
  });
  window.addEventListener("appinstalled", () => {
    deferred = null;
    listeners.forEach((l) => l());
  });
}

export function installEvent(): BeforeInstallPromptEvent | null {
  return deferred;
}

export function onInstallChange(fn: () => void): () => void {
  listeners.add(fn);
  return () => listeners.delete(fn);
}

/** Shows the browser's install dialog. True if the user accepted. */
export async function promptInstall(): Promise<boolean> {
  const e = deferred;
  if (!e) return false;
  await e.prompt();
  const choice = await e.userChoice;
  deferred = null;
  listeners.forEach((l) => l());
  return choice.outcome === "accepted";
}

export interface HandoffSignals {
  /** matchMedia("(pointer: coarse)"): the primary pointer is a finger. */
  coarse: boolean;
  /** matchMedia("(hover: hover)"): the primary pointer can hover (a mouse or trackpad). */
  hover: boolean;
  /** navigator.userAgentData.platform where the browser has it (Chromium), else null. */
  platform: string | null;
  ua: string;
}

/**
 * Which hand-off Approve uses on this device (v1/PHONE.md trap 2). Feature detection decides
 * phone or computer: a touch-first device with no hover is a phone. Only then does the platform
 * pick the app: Android Chrome takes an intent: to the Gmail app (with the web compose as Chrome's
 * own fallback), anything else touch-first takes mailto: (the device's mail app). A wrong guess
 * still works: the hand-off panel always offers mailto:, the web compose and Copy draft as well.
 */
export function handoffPath(s: HandoffSignals): "gmail-web" | "gmail-app" | "mail-app" {
  if (!s.coarse || s.hover) return "gmail-web";
  const android = s.platform !== null ? /^android$/i.test(s.platform) : /\bAndroid\b/.test(s.ua);
  return android ? "gmail-app" : "mail-app";
}

export function deviceHandoffPath(): "gmail-web" | "gmail-app" | "mail-app" {
  const mm = (q: string) => typeof window.matchMedia === "function" && window.matchMedia(q).matches;
  const uad = (navigator as Navigator & { userAgentData?: { platform?: string } }).userAgentData;
  return handoffPath({
    coarse: mm("(pointer: coarse)"),
    hover: mm("(hover: hover)"),
    platform: typeof uad?.platform === "string" && uad.platform ? uad.platform : null,
    ua: navigator.userAgent,
  });
}

/** localStorage that never throws (private mode, blocked storage): a per-device convenience only. */
export const deviceFlag = {
  get(key: string): string | null {
    try {
      return window.localStorage.getItem(key);
    } catch {
      return null;
    }
  },
  set(key: string, value: string): void {
    try {
      window.localStorage.setItem(key, value);
    } catch {
      /* not stored: the worst case is seeing the prompt again */
    }
  },
};

/**
 * Was this browser subscription made with the server's current VAPID public key (ultron D-3)? After
 * a key change the push service refuses every send (403) while the device still reads "on".
 * "unknown" when the browser does not expose the key it used: then nothing is assumed.
 */
export function subscriptionKeyMatches(subKey: ArrayBuffer | null | undefined, vapidPublicKey: string): "match" | "mismatch" | "unknown" {
  if (!subKey) return "unknown";
  const a = new Uint8Array(subKey);
  let b: Uint8Array;
  try {
    b = b64urlToBytes(vapidPublicKey);
  } catch {
    return "mismatch";
  }
  if (a.length !== b.length) return "mismatch";
  for (let i = 0; i < a.length; i++) if (a[i] !== b[i]) return "mismatch";
  return "match";
}

export function b64urlToBytes(b64url: string): Uint8Array<ArrayBuffer> {
  const pad = "=".repeat((4 - (b64url.length % 4)) % 4);
  const raw = atob((b64url + pad).replace(/-/g, "+").replace(/_/g, "/"));
  const out = new Uint8Array(new ArrayBuffer(raw.length));
  for (let i = 0; i < raw.length; i++) out[i] = raw.charCodeAt(i);
  return out;
}
