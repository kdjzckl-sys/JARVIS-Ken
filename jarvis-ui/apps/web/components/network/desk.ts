/**
 * The board's desk vocabulary — deliberately a PLAIN module, no "use client".
 *
 * `app/network/page.tsx` is a server component and has to validate the `?desk=`
 * param before it renders, so this cannot live in `DeskSwitch.tsx`: that file is
 * a client module, and calling into one from the server throws at request time
 * ("Attempted to call isDesk() from the server but isDesk is on the client").
 * TypeScript does not catch it — only running the route does.
 *
 * Desks live INSIDE a CRM (`?crm=`, see crm.ts). `pirate` (Hall Street Fund) and
 * `hunter` (the career board) are S&T-only: both are S&T by definition, and
 * showing them under Auctus would put a fund invitation on the wrong board.
 * `sort` (Unclassified) is CRM-independent — it is where contacts that belong to
 * no CRM yet get assigned to one.
 */
import type { CrmId } from "@/lib/network-crm.mjs";

export type Desk = "now" | "extro" | "drafts" | "pirate" | "hunter" | "sort";

export const DESKS: readonly Desk[] = ["now", "extro", "drafts", "pirate", "hunter", "sort"] as const;

/** Narrow an untrusted `?desk=` value. Anything else falls back to NOW. */
export function isDesk(v: unknown): v is Desk {
  return typeof v === "string" && (DESKS as readonly string[]).includes(v);
}

/** Desks that exist inside one CRM, in rail order. */
export function desksFor(crm: CrmId): readonly Desk[] {
  return crm === "st"
    ? ["now", "extro", "drafts", "pirate", "hunter"]
    : ["now", "extro", "drafts"];
}

/** A desk that does not exist in this CRM falls back to the queue. */
export function deskFor(raw: unknown, crm: CrmId): Desk {
  if (!isDesk(raw)) return "now";
  if (raw === "sort") return "sort";
  return desksFor(crm).includes(raw) ? raw : "now";
}
