/**
 * Type surface for `day.mjs` — the cockpit's ET day clock.
 *
 * Every value here is a `YYYY-MM-DD` calendar day on the America/New_York wall
 * clock, never an instant. See `day.mjs` for why the distinction is the whole
 * point of the module.
 */

/** The IANA zone every "day" in this app is reckoned in. */
export const DAY_ZONE: string;

/** `YYYY-MM-DD` for the given instant on the ET wall clock (default: now). */
export function etDay(at?: Date): string;

/** `YYYY-MM-DD` for today, ET. */
export function etToday(): string;

/** `YYYY-MM-DD` for `days` before today, ET. Calendar arithmetic, not millis. */
export function etDaysAgo(days: number): string;

/** `YYYY-MM-DD`, `days` from an existing `YYYY-MM-DD`. Non-dates pass through. */
export function shiftDay(iso: string, days: number): string;
