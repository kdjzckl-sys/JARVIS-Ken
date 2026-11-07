// The console's cross-device poll, as plain logic the tests can run (components/Console.tsx wires it).
//
// G3: a visible console sees another device's decision within 35 s, so it asks GET /api/queue/version
// every POLL_MS. ultron 2026-11-07 P3-1: a tab left visible on a second monitor would then keep Neon's
// compute awake for good (Neon Free caps monthly compute). So the 30 s interval check runs only while
// someone has used this device in the last IDLE_AFTER_MS. Focus and a return to the tab still check at
// once, whatever the clock says, and they count as use: someone is there.

/** How often a visible, in-use console asks whether the queue changed on another device (G3: within 35 s). */
export const POLL_MS = 30_000;
/** No input for this long and the interval check stops until the next input, focus or return to the tab. */
export const IDLE_AFTER_MS = 10 * 60_000;
/** The inputs that count as someone using this device. */
export const ACTIVITY_EVENTS = ["pointerdown", "keydown", "touchstart"] as const;

/** True while the last use is less than IDLE_AFTER_MS ago. */
export function inUse(lastUseAt: number, now: number): boolean {
  return now - lastUseAt < IDLE_AFTER_MS;
}

export interface ActivityClock {
  /** Someone used the device (an input, focus, a return to the tab). True when that ends an idle stretch. */
  touch(now: number): boolean;
  /** Whether the 30 s interval check should run now. */
  shouldPoll(now: number): boolean;
}

export function activityClock(start: number): ActivityClock {
  let last = start;
  return {
    touch(now) {
      const wasIdle = !inUse(last, now);
      last = now;
      return wasIdle;
    },
    shouldPoll(now) {
      return inUse(last, now);
    },
  };
}
