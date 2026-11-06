import { z } from "zod";

// The server POSTs to a subscription's endpoint, so an unchecked endpoint is an SSRF primitive.
// Only the browser push services are accepted: Chrome/Android (FCM), Firefox (Mozilla autopush),
// Safari on iOS 16.4+ and macOS (Apple), Edge (Windows Push Notification Services).

const PUSH_HOST_RES = [
  /^fcm\.googleapis\.com$/,
  /^updates\.push\.services\.mozilla\.com$/,
  /^web\.push\.apple\.com$/,
  /^[a-z0-9-]+\.notify\.windows\.com$/,
];

export function isAllowedPushEndpoint(endpoint: string): boolean {
  let url: URL;
  try {
    url = new URL(endpoint);
  } catch {
    return false;
  }
  return (
    url.protocol === "https:" &&
    !url.username &&
    !url.password &&
    (url.port === "" || url.port === "443") &&
    PUSH_HOST_RES.some((re) => re.test(url.hostname))
  );
}

const B64URL = /^[A-Za-z0-9_-]+={0,2}$/;

export const PushSubscriptionInput = z.strictObject({
  endpoint: z.string().max(2048).refine(isAllowedPushEndpoint, "endpoint is not a known push service"),
  expirationTime: z.number().nullable().optional(),
  keys: z.strictObject({
    // P-256 public key, 65 bytes -> 87 base64url chars (88 with padding).
    p256dh: z.string().min(80).max(100).regex(B64URL),
    // 16-byte auth secret -> 22 base64url chars.
    auth: z.string().min(16).max(32).regex(B64URL),
  }),
});
export type PushSubscriptionInput = z.infer<typeof PushSubscriptionInput>;

/** The subscription's own expiry, when the browser gives one (ms since epoch), bounded to a sane range. */
export function subscriptionExpiry(expirationTime: number | null | undefined, now: Date): Date | null {
  if (typeof expirationTime !== "number" || !Number.isFinite(expirationTime)) return null;
  const tenYears = 10 * 365 * 86_400_000;
  if (expirationTime <= now.getTime() || expirationTime > now.getTime() + tenYears) return null;
  return new Date(expirationTime);
}

export const PushUnsubscribeInput = z.strictObject({ endpoint: z.string().max(2048) });
