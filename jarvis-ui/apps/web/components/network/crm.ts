/**
 * The multi-CRM vocabulary for the /network board — deliberately a PLAIN module,
 * no "use client", for the same reason as `desk.ts`: `app/network/page.tsx`
 * validates `?crm=` on the server before it renders, and a function exported
 * from a client module throws when called from a server component.
 *
 * The four CRMs are SCOPES over one snapshot, not four stores. The server reads
 * the markdown once and tags every contact with its CRM (lib/network-crm.mjs);
 * this module narrows that snapshot to one CRM so every existing desk — queue,
 * contacts, drafts — works inside the selected CRM unchanged.
 */
import type { ContactView, NetworkSnapshot } from "@/lib/network";
import { CRM_IDS, CRM_META, isCrmId, type CrmId } from "@/lib/network-crm.mjs";

export { CRM_IDS, CRM_META, isCrmId };
export type { CrmId };

/** No `?crm=` -> S&T: the largest CRM, and the one the fund and hunter desks live in,
 *  so every pre-multi-CRM deep link (`?desk=pirate`) still lands where it did. */
export const DEFAULT_CRM: CrmId = "st";

export function crmLabel(id: CrmId | null): string {
  return id ? CRM_META[id].label : "Unclassified";
}

/** One CRM's view of the snapshot. Primary membership only — a contact is worked
 *  in exactly one CRM, so it can never be touched twice from two worklists. */
export function scopeSnapshot(s: NetworkSnapshot, crm: CrmId): NetworkSnapshot {
  const inCrm = (c: ContactView) => c.crm.primary === crm;
  return {
    ...s,
    contacts: s.contacts.filter(inCrm),
    // Fund invitees are the Hall Street Fund ask — S&T by definition.
    fundTargets: crm === "st" ? s.fundTargets : [],
    dueNow: s.dueNow.filter(inCrm),
    awaiting: s.awaiting.filter((a) => inCrm(a.contact)),
    lanes: s.lanes
      .map((l) => ({ ...l, contacts: l.contacts.filter(inCrm) }))
      .filter((l) => l.contacts.length > 0),
  };
}

/** Contacts whose primary CRM is elsewhere but who carry this one as a secondary tag. */
export function secondaryIn(s: NetworkSnapshot, crm: CrmId): ContactView[] {
  return s.contacts.filter((c) => c.crm.primary !== crm && c.crm.secondary.includes(crm));
}

export function unclassified(s: NetworkSnapshot): ContactView[] {
  return s.contacts.filter((c) => c.crm.primary === null);
}

export interface CrmFunnel {
  people: number;
  identityConfirmed: number;
  withMessage: number;
  drafts: number;
  sendable: number;
  decided: number;
  approved: number;
  sent: number;
  replied: number;
  booked: number;
}

/**
 * The funnel, over CONTACT FILES in the scoped snapshot. Every stage is counted
 * from what is on disk; nothing is projected. Retired drafts are excluded from
 * "drafts" — they are kept in the file for the diff, never to be sent.
 * `sent` / `replied` / `booked` come from decisions.json KPI stamps only (no
 * open-tracking exists, and a fabricated one is worse than none).
 */
export function crmFunnel(s: NetworkSnapshot): CrmFunnel {
  const f: CrmFunnel = {
    people: s.contacts.length,
    identityConfirmed: 0,
    withMessage: 0,
    drafts: 0,
    sendable: 0,
    decided: 0,
    approved: 0,
    sent: 0,
    replied: 0,
    booked: 0,
  };
  for (const c of s.contacts) {
    if (c.gateComplete) f.identityConfirmed++;
    const live = c.drafts.filter((d) => !d.retired);
    if (live.length) f.withMessage++;
    f.drafts += live.length;
    for (const d of live) {
      if (d.quality.ok && c.canApprove) f.sendable++;
      const v = c.decisions[d.index];
      if (!v) continue;
      f.decided++;
      if (v.decision === "yes") f.approved++;
      if (v.kpi.sent_at) f.sent++;
      if (v.kpi.replied_at) f.replied++;
      if (v.kpi.call_booked_at) f.booked++;
    }
  }
  return f;
}
