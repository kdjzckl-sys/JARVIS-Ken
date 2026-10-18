"use client";

import { useMemo, useState } from "react";
import type { ContactView, NetworkSnapshot } from "@/lib/network";
import { crmLabel as labelFor } from "./crm";
import { Badge, EmptyState, Icon } from "./ds";
import { laneMeta, laneRank, whenLabel } from "./lane";

/**
 * Contacts — the whole extro roster as one table, grouped by lane.
 *
 * This is the BROWSING surface, as distinct from the queue, which is the working
 * one. It answers "who is in this network and who is drifting", so it carries
 * every contact rather than only the actionable ones, and it is sorted inside
 * each lane by how close the contact is to their cadence ceiling.
 *
 * Lanes are groups, not colours. An earlier build gave each of the seven lanes
 * its own hue and the result was a rainbow in which nothing stood out — colour
 * on this route means state (ok / warn / danger / selected), and a lane is a
 * heading.
 */
export function ContactsView({
  snapshot,
  onOpen,
  also = [],
  crmLabel = "",
}: {
  /** Already scoped to ONE CRM by the shell. */
  snapshot: NetworkSnapshot;
  onOpen: (slug: string) => void;
  /** Contacts whose primary CRM is elsewhere but are tagged as relevant here.
   *  Listed below the roster for reference only — they are worked in their
   *  primary CRM's queue, never this one, so nobody gets touched twice. */
  also?: ContactView[];
  crmLabel?: string;
}) {
  const [query, setQuery] = useState("");

  const groups = useMemo(() => {
    const q = query.trim().toLowerCase();
    const rows = snapshot.contacts.filter(
      (c) =>
        !q ||
        c.name.toLowerCase().includes(q) ||
        c.firm.toLowerCase().includes(q) ||
        c.role.toLowerCase().includes(q),
    );
    const by = new Map<string, typeof rows>();
    for (const c of rows) {
      const lane = c.lane || "unassigned";
      const list = by.get(lane) ?? [];
      list.push(c);
      by.set(lane, list);
    }
    return [...by.entries()]
      .sort((a, b) => laneRank(a[0]) - laneRank(b[0]))
      .map(([lane, list]) => ({
        lane,
        // Career lanes have a clock, so the ones closest to it come first. A
        // contact with no date sorts last rather than sorting as "due now".
        list: list.sort((x, y) => (x.due.daysToTarget ?? 9999) - (y.due.daysToTarget ?? 9999)),
      }));
  }, [snapshot.contacts, query]);

  const shown = groups.reduce((n, g) => n + g.list.length, 0);
  const dated = snapshot.contacts.filter((c) => c.due.target).length;
  const referrals = snapshot.career.referrals;
  const named = snapshot.contacts.filter((c) => referrals[c.slug]?.length).length;

  return (
    <div className="flex h-full min-h-0 flex-col">
      <div
        className="flex shrink-0 flex-wrap items-center gap-3 px-6 py-3"
        style={{ borderBottom: "1px solid var(--nx-line)" }}
      >
        {/* No "Contacts" heading here — the shell header directly above already
            names the view, and repeating it spent the toolbar's first slot on a
            word the eye had just read. */}
        <span className="nx-meta nx-num">
          {shown === snapshot.contacts.length ? shown : `${shown} of ${snapshot.contacts.length}`}
        </span>
        <span className="nx-meta">
          {dated} carry a touch date · {named} named by hunter on a role · the ceiling is the rule,
          never touch faster than the lane allows
        </span>
        <div className="relative ml-auto min-w-0">
          <span
            className="pointer-events-none absolute left-2.5 top-1/2 -translate-y-1/2"
            style={{ color: "var(--nx-fg-3)" }}
          >
            <Icon name="search" className="!h-3.5 !w-3.5" />
          </span>
          <input
            type="search"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Search contacts"
            aria-label="Search contacts by name, firm or seat"
            className="nx-input w-56"
            style={{ paddingLeft: 30 }}
          />
        </div>
      </div>

      <div className="nx-scroll min-h-0 flex-1 overflow-y-auto">
        {snapshot.contacts.length === 0 ? (
          <EmptyState title={`No contacts in ${crmLabel || "this CRM"} yet`}>
            Nobody on file is assigned here. Assign contacts from Unclassified or from any contact
            file&apos;s CRM section; extro writes <code>crm:</code> on every new contact.
          </EmptyState>
        ) : shown === 0 ? (
          <EmptyState title="No matches">Nothing in the roster matches that search.</EmptyState>
        ) : (
          groups.map(({ lane, list }) => {
            const meta = laneMeta(lane);
            return (
              <section key={lane}>
                <div
                  className="flex items-baseline gap-2.5 px-6 py-2.5"
                  style={{ background: "var(--nx-raised)", borderBottom: "1px solid var(--nx-line)" }}
                >
                  <h3 className="nx-h3">{meta.label}</h3>
                  <span className="nx-meta nx-num">{list.length}</span>
                  <span className="nx-meta">{meta.game}</span>
                </div>

                <table className="nx-table">
                  {/* Widths live here rather than on the (screen-reader-only)
                      header cells: a `sr-only` th has no rendered box, so under
                      fixed layout it contributes no width. */}
                  <colgroup>
                    <col style={{ width: "26%" }} />
                    <col />
                    <col style={{ width: 118 }} />
                    <col style={{ width: 210 }} />
                  </colgroup>
                  <thead className="sr-only">
                    <tr>
                      <th scope="col">Contact</th>
                      <th scope="col">Seat</th>
                      <th scope="col">Next touch</th>
                      <th scope="col">State</th>
                    </tr>
                  </thead>
                  <tbody>
                    {list.map((c) => {
                      const days = c.due.target ? c.due.daysToTarget : null;
                      const late = days !== null && days < 0;
                      const undecided = c.undecidedDrafts.length;
                      const hits = referrals[c.slug] ?? [];
                      return (
                        <tr key={c.slug}>
                          <td>
                            <button
                              type="button"
                              onClick={() => onOpen(c.slug)}
                              className="block max-w-full truncate text-left hover:underline"
                              style={{ color: "var(--nx-fg)", fontWeight: 500 }}
                            >
                              {c.name}
                            </button>
                            <span className="nx-meta block truncate">
                              {c.firm || "no firm on file"}
                            </span>
                          </td>
                          <td>
                            <span className="block truncate" title={c.role || c.gate.seat}>
                              {c.role || c.gate.seat || "—"}
                            </span>
                          </td>
                          <td>
                            <span
                              className="nx-num block"
                              style={{ color: late ? "var(--nx-danger)" : "var(--nx-fg-2)" }}
                            >
                              {c.due.target ? whenLabel(days) : "—"}
                            </span>
                            {c.due.target && <span className="nx-mono block">{c.due.target}</span>}
                          </td>
                          <td>
                            <div className="flex flex-wrap gap-1.5">
                              {c.blockedBy && (
                                <Badge tone="danger" title={c.blockedBy}>
                                  Blocked
                                </Badge>
                              )}
                              {!c.gateComplete && <Badge tone="danger">Confirm identity</Badge>}
                              {c.due.quiet && <Badge tone="warn">Gone quiet</Badge>}
                              {undecided > 0 && <Badge tone="accent">{undecided} awaiting</Badge>}
                              {undecided === 0 && c.drafts.length > 0 && <Badge tone="ok">Decided</Badge>}
                              {c.drafts.length === 0 && <Badge>No message</Badge>}
                              {c.pirateOverlap && <Badge tone="warn">Fund overlap</Badge>}
                              {hits.length > 0 && (
                                <Badge title={hits.map((h) => h.employer).join(", ")}>
                                  Named on {hits.length} role{hits.length === 1 ? "" : "s"}
                                </Badge>
                              )}
                            </div>
                          </td>
                        </tr>
                      );
                    })}
                  </tbody>
                </table>
              </section>
            );
          })
        )}

        {also.length > 0 && (
          <section>
            <div
              className="flex items-baseline gap-2.5 px-6 py-2.5"
              style={{ background: "var(--nx-raised)", borderBottom: "1px solid var(--nx-line)" }}
            >
              <h3 className="nx-h3">Also tagged {crmLabel}</h3>
              <span className="nx-meta nx-num">{also.length}</span>
              <span className="nx-meta">
                primary CRM is elsewhere — worked in that CRM&apos;s queue, listed here for reference
              </span>
            </div>
            <table className="nx-table">
              <colgroup>
                <col style={{ width: "26%" }} />
                <col />
                <col style={{ width: 210 }} />
              </colgroup>
              <thead className="sr-only">
                <tr>
                  <th scope="col">Contact</th>
                  <th scope="col">Seat</th>
                  <th scope="col">Primary CRM</th>
                </tr>
              </thead>
              <tbody>
                {also.map((c) => (
                  <tr key={c.slug}>
                    <td>
                      <button
                        type="button"
                        onClick={() => onOpen(c.slug)}
                        className="block max-w-full truncate text-left hover:underline"
                        style={{ color: "var(--nx-fg)", fontWeight: 500 }}
                      >
                        {c.name}
                      </button>
                      <span className="nx-meta block truncate">{c.firm || "no firm on file"}</span>
                    </td>
                    <td>
                      <span className="block truncate" title={c.role}>
                        {c.role || "—"}
                      </span>
                    </td>
                    <td>
                      <Badge>primary: {labelFor(c.crm.primary)}</Badge>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </section>
        )}
      </div>
    </div>
  );
}
