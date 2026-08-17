/**
 * The board's desk vocabulary — deliberately a PLAIN module, no "use client".
 *
 * `app/network/page.tsx` is a server component and has to validate the `?desk=`
 * param before it renders, so this cannot live in `DeskSwitch.tsx`: that file is
 * a client module, and calling into one from the server throws at request time
 * ("Attempted to call isDesk() from the server but isDesk is on the client").
 * TypeScript does not catch it — only running the route does.
 */

export type Desk = "now" | "extro" | "pirate" | "hunter";

export const DESKS: readonly Desk[] = ["now", "extro", "pirate", "hunter"] as const;

/** Narrow an untrusted `?desk=` value. Anything else falls back to NOW. */
export function isDesk(v: unknown): v is Desk {
  return typeof v === "string" && (DESKS as readonly string[]).includes(v);
}
