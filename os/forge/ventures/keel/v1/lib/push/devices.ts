import { createHash } from "node:crypto";
import { type Db, isUuid, withUser } from "../db/client";

// Settings > Devices: every device this account pushes to (one keel.push_subscriptions row each).
// Read and removed as keel_user under RLS (push_subscriptions_own_all), and every query names the
// user too, so a user only ever sees and removes their own rows.
//
// What a row shows: a label (browser and OS family, from the User-Agent stored at subscribe time),
// when it was added and when a push last reached it. Never the endpoint: the page gets a short hash
// of it, which the device compares with the hash of its own subscription to say "this device".

export interface DeviceView {
  id: string;
  label: string;
  addedAt: string;
  lastUsedAt: string | null;
  /** sha256(endpoint), base64url, first 16 characters. Matches endpointTag() on the device. */
  tag: string;
}

/** The same 16-character tag lib/client (Web Crypto) computes from the device's own endpoint. */
export function endpointTag(endpoint: string): string {
  return createHash("sha256").update(endpoint, "utf8").digest("base64url").slice(0, 16);
}

function osFamily(ua: string): string | null {
  if (/\biPad\b/.test(ua)) return "iPad";
  if (/\biPhone\b|\biPod\b/.test(ua)) return "iPhone";
  if (/\bAndroid\b/.test(ua)) return "Android";
  if (/\bCrOS\b/.test(ua)) return "ChromeOS";
  if (/\bWindows\b/.test(ua)) return "Windows";
  if (/\bMac OS X\b|\bMacintosh\b/.test(ua)) return "Mac";
  if (/\bLinux\b/.test(ua)) return "Linux";
  return null;
}

function browserFamily(ua: string, os: string | null): string | null {
  // Order matters: Edge, Samsung, Opera and the iOS wrappers all also say Chrome or Safari.
  if (/\bEdg(e|A|iOS)?\//.test(ua)) return "Edge";
  if (/\bSamsungBrowser\//.test(ua)) return "Samsung Internet";
  if (/\bOPR\/|\bOPT\//.test(ua)) return "Opera";
  if (/\bFxiOS\/|\bFirefox\//.test(ua)) return "Firefox";
  if (/\bCriOS\//.test(ua)) return "Chrome";
  if (/\bChrome\//.test(ua)) return "Chrome";
  // An iPhone home-screen app reports no "Safari/" token; it is still WebKit, so Safari.
  if (/\bSafari\//.test(ua) || os === "iPhone" || os === "iPad") return "Safari";
  return null;
}

/** "Safari on iPhone", "Chrome on Android", "Edge on Windows"; "Unknown device" when the UA says too little. */
export function deviceLabel(ua: string | null | undefined): string {
  const s = (ua ?? "").slice(0, 512);
  const os = osFamily(s);
  const browser = browserFamily(s, os);
  if (browser && os) return `${browser} on ${os}`;
  if (os) return `A browser on ${os}`;
  if (browser) return browser;
  return "Unknown device";
}

export async function listDevices(db: Db, userId: string): Promise<DeviceView[]> {
  return withUser(db, userId, async (tx) => {
    const r = await tx.query<{ id: string; user_agent: string | null; endpoint: string; created_at: Date | string; last_success_at: Date | string | null }>(
      `select id, user_agent, endpoint, created_at, last_success_at
         from keel.push_subscriptions where user_id = $1 order by created_at, id`,
      [userId],
    );
    return r.rows.map((x) => ({
      id: x.id,
      label: deviceLabel(x.user_agent),
      addedAt: new Date(x.created_at).toISOString(),
      lastUsedAt: x.last_success_at ? new Date(x.last_success_at).toISOString() : null,
      tag: endpointTag(x.endpoint),
    }));
  });
}

/** Stop pushing to one of the user's devices. False when the id is not one of theirs (or is gone). */
export async function removeDevice(db: Db, userId: string, deviceId: unknown): Promise<boolean> {
  if (!isUuid(deviceId)) return false;
  return withUser(db, userId, async (tx) => {
    const r = await tx.query("delete from keel.push_subscriptions where id = $1 and user_id = $2 returning id", [deviceId, userId]);
    return r.rows.length === 1;
  });
}
