// Server flags, read at call time (never at module load) so a flip takes effect without a
// rebuild and tests can set them per case.

/** The global monthly model budget, all users together. */
export const DEFAULT_MONTHLY_BUDGET_USD = 25;
/** The per-user monthly model budget (musk's falsifier: <= $10/user/mo). */
export const DEFAULT_USER_MONTHLY_BUDGET_USD = 5;

/** The send flag. Anything other than the exact string "true" means OFF. */
export function sendEnabled(env: NodeJS.ProcessEnv = process.env): boolean {
  return env.KEEL_SEND_ENABLED === "true";
}

function budget(raw: string | undefined, fallback: number): number {
  if (raw === undefined || raw.trim() === "") return fallback;
  const n = Number(raw);
  return Number.isFinite(n) && n >= 0 ? n : fallback;
}

/**
 * The GLOBAL monthly model budget (KEEL_MONTHLY_BUDGET_USD, all users together). A malformed value
 * falls back to the default, never to "unlimited".
 */
export function monthlyBudgetUsd(env: NodeJS.ProcessEnv = process.env): number {
  return budget(env.KEEL_MONTHLY_BUDGET_USD, DEFAULT_MONTHLY_BUDGET_USD);
}

/** The per-user monthly model budget, for a user row with no override (KEEL_USER_MONTHLY_BUDGET_USD). */
export function userMonthlyBudgetUsd(env: NodeJS.ProcessEnv = process.env): number {
  return budget(env.KEEL_USER_MONTHLY_BUDGET_USD, DEFAULT_USER_MONTHLY_BUDGET_USD);
}

const LOOPBACK_APP_HOSTS = new Set(["127.0.0.1", "localhost", "[::1]", "::1"]);

/**
 * Dev sign-in and the "run a pass now" button. It only ever signs in the fixture user
 * (rae@example.com), who has only fixture data. The gate has to PROVE it is local rather than
 * trust one variable: off unless KEEL_DEV_LOGIN is exactly "true", off on any sign of a real
 * deployment (any Vercel system variable, Google sign-in configured), and on only with positive
 * proof of locality: KEEL_APP_URL set AND loopback (ultron N-1). Unset or unparseable = off.
 */
export function devToolsEnabled(env: NodeJS.ProcessEnv = process.env): boolean {
  if (env.KEEL_DEV_LOGIN !== "true") return false;
  if (env.VERCEL || env.VERCEL_ENV || env.VERCEL_URL) return false;
  if (googleOAuthEnabled(env)) return false;
  if (!env.KEEL_APP_URL) return false;
  return isLoopbackOrigin(env.KEEL_APP_URL);
}

function isLoopbackOrigin(raw: string): boolean {
  let host: string;
  try {
    host = new URL(raw).hostname;
  } catch {
    return false;
  }
  return LOOPBACK_APP_HOSTS.has(host);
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

/**
 * Is the Google OAuth client in Testing mode? Then every refresh token dies 7 days after consent,
 * and Keel nudges a re-consent on days 5-6. Testing until KEEL_GOOGLE_OAUTH_TESTING is exactly
 * "false" (set only once Google has verified the app): over-warning is cheap, a silent day-7 stop isn't.
 */
export function googleTestingMode(env: NodeJS.ProcessEnv = process.env): boolean {
  return env.KEEL_GOOGLE_OAUTH_TESTING !== "false";
}

export function isProduction(env: NodeJS.ProcessEnv = process.env): boolean {
  return env.NODE_ENV === "production";
}
