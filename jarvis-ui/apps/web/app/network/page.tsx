import { NetworkClient } from "@/components/network/NetworkClient";
import { DEFAULT_CRM, isCrmId } from "@/components/network/crm";
import { deskFor } from "@/components/network/desk";
import { readNetwork } from "@/lib/network";
import { isSafeSlug } from "@/lib/network-parse.mjs";
import { readWorkbookMeta } from "@/lib/st-workbook";

export const dynamic = "force-dynamic";

/**
 * The network CRM cockpit — four relationship CRMs (Entrepreneurship, S&T,
 * Auctus, Alt. Ego) derived from the markdown in `areas/network/`.
 *
 * Server-renders the parsed snapshot so the board paints instantly; NetworkClient
 * then polls and persists decisions through the /api/network routes. The
 * markdown stays the source of truth and this route never writes to it — only
 * `decisions.json`, the append-only `draft-queue.jsonl`, and the CRM override
 * sidecar `crm-overrides.json` are written, and a queued draft is still sent by
 * hand.
 *
 * `?crm=st|auctus|altego|entrepreneurship` and `?desk=` are validated ON THE
 * SERVER, so a deep link paints the right board on first byte. Both params come
 * from a URL and are not trusted: an unknown CRM falls back to S&T, and a desk
 * that does not exist inside the chosen CRM (e.g. the Hall Street Fund desk under
 * Auctus) falls back to the queue. `?contact=<slug>` opens that contact's drawer
 * (validated with isSafeSlug; see below).
 */
export default async function NetworkPage({
  searchParams,
}: {
  searchParams: Promise<Record<string, string | string[] | undefined>>;
}) {
  const params = await searchParams;
  const first = (v: string | string[] | undefined) => (Array.isArray(v) ? v[0] : v);
  const [snapshot, workbook] = await Promise.all([readNetwork(), readWorkbookMeta().catch(() => null)]);

  // `?contact=<slug>` opens that person's drawer on first paint (the S&T
  // workbook's "Open in /network" cell links here). The slug is untrusted URL
  // input: isSafeSlug gates it before it is compared to anything, and an unsafe
  // one is dropped as if absent. A safe slug that matches no contact is still
  // passed through, so the client can SAY it was not found instead of silently
  // showing the queue.
  const rawContact = first(params.contact);
  const contact = rawContact && isSafeSlug(rawContact) ? rawContact : null;
  const found = contact ? snapshot.contacts.find((c) => c.slug === contact) : undefined;

  // An explicit, valid ?crm= wins. With no ?crm=, a deep-linked contact lands
  // in its own primary CRM rather than defaulting to S&T.
  const rawCrm = first(params.crm);
  const crm = isCrmId(rawCrm) ? rawCrm : (found?.crm.primary ?? DEFAULT_CRM);
  const desk = deskFor(first(params.desk), crm);
  return (
    <NetworkClient
      initial={snapshot}
      initialCrm={crm}
      initialDesk={desk}
      initialContact={contact}
      initialWorkbook={workbook}
    />
  );
}
