// Server flags, read at call time (never at module load) so a flip takes effect without a
// rebuild and tests can set them per case.

export const DEFAULT_MONTHLY_BUDGET_USD = 25;

/** The send flag. Anything other than the exact string "true" means OFF. */
export function sendEnabled(env: NodeJS.ProcessEnv = process.env): boolean {
  return env.KEEL_SEND_ENABLED === "true";
}

/** Per-user monthly model budget. A malformed override falls back to the default, never to "unlimited". */
export function monthlyBudgetUsd(env: NodeJS.ProcessEnv = process.env): number {
  const raw = env.KEEL_MONTHLY_BUDGET_USD;
  if (raw === undefined || raw.trim() === "") return DEFAULT_MONTHLY_BUDGET_USD;
  const n = Number(raw);
  return Number.isFinite(n) && n >= 0 ? n : DEFAULT_MONTHLY_BUDGET_USD;
}

const LOOPBACK_APP_HOSTS = new Set(["127.0.0.1", "localhost", "[::1]", "::1"]);

/**
 * Dev sign-in and the "run a pass now" button. It only ever signs in the fixture user
 * (rae@example.com), who has only fixture data. The gate has to PROVE it is local rather than
 * trust one variable: off unless KEEL_DEV_LOGIN is exactly "true", and off on any sign of a real
 * deployment (any Vercel system variable, Google sign-in configured, or a non-loopback
 * KEEL_APP_URL). A real-account deployment never has dev tools. Unparseable KEEL_APP_URL = off.
 */
export function devToolsEnabled(env: NodeJS.ProcessEnv = process.env): boolean {
  if (env.KEEL_DEV_LOGIN !== "true") return false;
  if (env.VERCEL || env.VERCEL_ENV || env.VERCEL_URL) return false;
  if (googleOAuthEnabled(env)) return false;
  if (env.KEEL_APP_URL) {
    let host: string;
    try {
      host = new URL(env.KEEL_APP_URL).hostname;
    } catch {
      return false;
    }
    if (!LOOPBACK_APP_HOSTS.has(host)) return false;
  }
  return true;
}

/** Google sign-in + connect. Off unless configured AND switched on. */
export function googleOAuthEnabled(env: NodeJS.ProcessEnv = process.env): boolean {
  return (
    env.KEEL_GOOGLE_OAUTH_ENABLED === "true" &&
    !!env.GOOGLE_CLIENT_ID &&
    !!env.GOOGLE_CLIENT_SECRET &&
    !!env.KEEL_APP_URL &&
    !!env.KEEL_TOKEN_KEYS &&
    !!env.KEEL_COOKIE_SECRET
  );
}

export function isProduction(env: NodeJS.ProcessEnv = process.env): boolean {
  return env.NODE_ENV === "production";
}
