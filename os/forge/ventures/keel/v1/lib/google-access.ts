// The 7-day life of a Google refresh token while the OAuth client is in Testing mode (DEPLOY-PLAN
// step 4: "Testing refresh tokens die after 7 days: plan the re-consent on days 5-6"). One place, read
// by the console banner, the Connections screen and the scheduled re-consent push.

export const TESTING_TOKEN_LIFE_MS = 7 * 86_400_000;
/** Day 5 starts once 4 full days have passed since consent. */
export const RECONSENT_NUDGE_FROM_MS = 4 * 86_400_000;
/** Day 6 ends once 6 full days have passed: the push stops; the banner stays until the grant ends. */
export const RECONSENT_NUDGE_TO_MS = 6 * 86_400_000;

export interface AccessClock {
  /** When Google ends the grant. */
  endsAt: Date;
  /** Days 5-6: the once-a-day push is due. */
  pushDue: boolean;
  /** Day 5 until the grant ends: the banner shows. */
  bannerDue: boolean;
}

/** Null when nothing ends: not Testing mode, no connection, or the connection isn't active. */
export function accessClock(
  connection: { status: string; consentedAt: Date } | null,
  testingMode: boolean,
  now: Date,
): AccessClock | null {
  if (!testingMode || !connection || connection.status !== "active") return null;
  const elapsed = now.getTime() - connection.consentedAt.getTime();
  const endsAt = new Date(connection.consentedAt.getTime() + TESTING_TOKEN_LIFE_MS);
  return {
    endsAt,
    pushDue: elapsed >= RECONSENT_NUDGE_FROM_MS && elapsed < RECONSENT_NUDGE_TO_MS,
    bannerDue: elapsed >= RECONSENT_NUDGE_FROM_MS && now.getTime() < endsAt.getTime(),
  };
}
