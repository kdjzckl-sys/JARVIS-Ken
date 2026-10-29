import { safeEqual } from "../crypto/tokens";

// Vercel Cron sends `Authorization: Bearer ${CRON_SECRET}` when CRON_SECRET is set on the project.
// No secret configured (or a short one) means the route refuses to run at all: fail closed.

export const MIN_CRON_SECRET_LENGTH = 32;

export type CronAuth = "ok" | "not_configured" | "unauthorized";

export function checkCronAuth(authorization: string | null, secret: string | undefined): CronAuth {
  if (!secret || secret.length < MIN_CRON_SECRET_LENGTH) return "not_configured";
  if (!authorization || !authorization.startsWith("Bearer ")) return "unauthorized";
  return safeEqual(authorization.slice("Bearer ".length), secret) ? "ok" : "unauthorized";
}
