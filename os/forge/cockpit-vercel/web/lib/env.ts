// Auth/config environment. FAIL CLOSED: any missing or malformed value means
// the app serves no data at all (lesson: Alt. Ego ADMIN_TOKEN absent-means-off).
// Runs in both the Edge middleware and Node routes, so no Node-only imports.

export type Passkey = { id: string; publicKey: string; counter: number; transports: string[] };

export type AuthEnv = {
  sessionSecret: string;
  rpId: string;
  origin: string;
  passkey: Passkey | null;        // null = not enrolled yet
  enrollToken: string | null;     // only honoured while passkey is null
};

const B64URL = /^[A-Za-z0-9_-]+$/;
const TRANSPORTS = new Set(["usb", "nfc", "ble", "internal", "hybrid", "smart-card", "cable"]);

function parsePasskey(raw: string | undefined): Passkey | null | "invalid" {
  if (raw === undefined || raw.trim() === "") return null;
  try {
    const v = JSON.parse(raw) as Record<string, unknown>;
    const id = v.id;
    const pk = v.publicKey;
    const counter = v.counter ?? 0;
    const transports = v.transports ?? [];
    if (typeof id !== "string" || !B64URL.test(id) || id.length > 1024) return "invalid";
    if (typeof pk !== "string" || !B64URL.test(pk) || pk.length > 2048) return "invalid";
    if (typeof counter !== "number" || !Number.isInteger(counter) || counter < 0) return "invalid";
    if (!Array.isArray(transports) || !transports.every((t) => typeof t === "string" && TRANSPORTS.has(t))) return "invalid";
    return { id, publicKey: pk, counter, transports: transports as string[] };
  } catch {
    return "invalid";
  }
}

/** null = misconfigured: callers must refuse to serve anything. */
export function authEnv(): AuthEnv | null {
  const sessionSecret = process.env.COCKPIT_SESSION_SECRET ?? "";
  const rpId = process.env.COCKPIT_RP_ID ?? "";
  const origin = process.env.COCKPIT_ORIGIN ?? "";
  if (sessionSecret.length < 32) return null;
  if (!/^[a-z0-9.-]+$/.test(rpId)) return null;
  let o: URL;
  try {
    o = new URL(origin);
  } catch {
    return null;
  }
  if (o.origin !== origin) return null;
  if (o.hostname !== rpId && !o.hostname.endsWith("." + rpId)) return null;
  if (o.protocol !== "https:" && !(o.protocol === "http:" && o.hostname === "localhost")) return null;
  const passkey = parsePasskey(process.env.COCKPIT_PASSKEY);
  if (passkey === "invalid") return null;
  const tok = process.env.COCKPIT_ENROLL_TOKEN ?? "";
  const enrollToken = passkey === null && tok.length >= 32 ? tok : null;
  return { sessionSecret, rpId, origin, passkey, enrollToken };
}
