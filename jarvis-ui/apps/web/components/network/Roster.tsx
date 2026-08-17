"use client";

import { useMemo } from "react";
import type { ContactView, NetworkSnapshot } from "@/lib/network";
import { Empty, Head, State } from "./ui";
import { laneMeta, laneRank, priorityRank, whenLabel } from "./lane";

/**
 * THE EXTRO DESK — every relationship, as one table, grouped by lane.
 *
 * This replaces the cadence rail. The rail plotted contacts on a 105-day time
 * axis with a today line, one track per lane, and it was the previous build's
 * self-declared signature element — 300 lines of chart to display, at present
 * volume, about ten dates. Every fact it encoded (how late, how far out, which
 * lane, blocked or not) is one right-aligned column here, readable to the day
 * instead of to the pixel, and it stops competing with the worklist for the
 * role of "the thing you look at first". A chart earns its place when the shape
 * of the data is the insight; ten dates in seven lanes have no shape.
 *
 * What the rail was RIGHT about is kept: the governing rule of this desk is
 * spacing, so each lane header states its ceiling, and the day-count column is
 * the one thing aligned across every row so bunching is still visible by
 * scanning it.
 */
export function Roster({
  snapshot,
  onOpen,
}: {
  snapshot: NetworkSnapshot;
  onOpen: (slug: string) => void;
}) {
  const lanes = useMemo(() => {
    const groups = new Map<string, ContactView[]>();
    for (const c of snapshot.contacts) {
      const lane = c.lane || "unassigned";
      const list = groups.get(lane);
      if (list) list.push(c);
      else groups.set(lane, [c]);
    }
    return [...groups.entries()]
      .sort((a, b) => laneRank(a[0]) - laneRank(b[0]))
      .map(([lane, contacts]) => ({
        lane,
        meta: laneMeta(lane),
        ceiling: contacts[0]?.cadence?.maxDays ?? null,
        contacts: contacts.slice().sort((a, b) => {
          // Late first, then soonest, then priority, then name. Same ordering
          // logic as the worklist so the two never contradict each other.
          const ad = a.due.target ? (a.due.daysToTarget ?? 9999) : 9999;
          const bd = b.due.target ? (b.due.daysToTarget ?? 9999) : 9999;
          if (ad !== bd) return ad - bd;
          const p = priorityRank(a.priority) - priorityRank(b.priority);
          return p !== 0 ? p : a.name.localeCompare(b.name);
        }),
      }));
  }, [snapshot.contacts]);

  const dated = snapshot.contacts.filter((c) => c.due.target).length;

  /**
   * hunter's read of these same people, keyed by slug.
   *
   * The roster is where Kenneth decides who to spend a touch on, so it is the
   * only place a bar can do its job. `joseph-sellitto` carries a hard rule —
   * fire no earlier than 2026-10-13, and explicitly *"not a resume, an
   * internship request, or a referral ask"* — that hunter wrote into two role
   * files precisely so a future pass would not burn him on an application. That
   * warning lived only in `areas/career/roles/`, which this board never opened.
   */
  const referrals = snapshot.career.referrals;
  const named = snapshot.contacts.filter((c) => referrals[c.slug]?.length).length;

  return (
    <div className="px-5 pt-1 pb-8">
      <Head
        label="roster"
        count={snapshot.contacts.length}
        rule={
          `${dated} carry a touch date · the ceiling is the rule, never touch faster than the lane allows` +
          (named ? ` · ${named} named by hunter on a role` : "")
        }
      />

      {lanes.length === 0 ? (
        <Empty>
          No contact files in areas/network/contacts/. extro writes them on its daily pass.
        </Empty>
      ) : (
        <div className="space-y-6">
          {lanes.map(({ lane, meta, ceiling, contacts }) => (
            <section key={lane}>
              <div className="flex flex-wrap items-baseline gap-x-3 gap-y-1 pb-1.5">
                <h3 className="nw-label" style={{ color: "var(--nw-ink)" }}>
                  {meta.label}
                </h3>
                <span className="nw-meta" style={{ color: "var(--nw-mute)" }}>
                  {contacts.length}
                </span>
                <span className="nw-body" style={{ color: "var(--nw-mute)" }}>
                  {/* A standing lane has no elapsed-time cadence at all. Printing
                      a ceiling there would invent a rule the README says does
                      not exist. */}
                  {ceiling === null ? "no cadence — surfaced, never scheduled" : `ceiling ${ceiling}d`}
                  {" · "}
                  {meta.game}
                </span>
              </div>

              <table className="nw-table">
                <thead>
                  <tr>
                    <th scope="col" style={{ width: "34%" }}>
                      contact
                    </th>
                    <th scope="col">seat</th>
                    <th scope="col" style={{ width: 92 }}>
                      next
                    </th>
                    <th scope="col" style={{ width: 130 }}>
                      state
                    </th>
                  </tr>
                </thead>
                <tbody>
                  {contacts.map((c) => {
                    const days = c.due.target ? c.due.daysToTarget : null;
                    const late = days !== null && days < 0;
                    const undecided = c.undecidedDrafts.length;
                    const hits = referrals[c.slug] ?? [];
                    // A single unbarred hit makes this person a live door. Every
                    // hit barred makes the whole entry a warning — and the
                    // warning wins the colour, because acting on a barred
                    // contact is the expensive mistake, not missing a path.
                    const hunterLive = hits.filter((h) => !h.barred);
                    const hunterBarred = hits.filter((h) => h.barred);
                    return (
                      <tr key={c.slug}>
                        <td>
                          <button
                            type="button"
                            onClick={() => onOpen(c.slug)}
                            className="nw-name text-left hover:underline"
                          >
                            {c.name}
                          </button>
                          <div className="nw-meta" style={{ color: "var(--nw-mute)" }}>
                            {c.firm || "no firm on file"}
                          </div>
                        </td>
                        <td className="max-w-0">
                          <span className="block truncate" title={c.role || c.gate.seat}>
                            {c.role || c.gate.seat || "—"}
                          </span>
                        </td>
                        <td>
                          <span
                            className="nw-meta"
                            style={{ color: late ? "var(--nw-flag)" : "var(--nw-dim)" }}
                          >
                            {c.due.target ? whenLabel(days) : "—"}
                          </span>
                          {c.due.target && (
                            <div className="nw-meta" style={{ color: "var(--nw-mute)" }}>
                              {c.due.target}
                            </div>
                          )}
                        </td>
                        <td>
                          <div className="flex flex-wrap gap-x-3 gap-y-0.5">
                            {c.blockedBy && <State tone="flag" title={c.blockedBy}>blocked</State>}
                            {!c.gateComplete && <State tone="flag">confirm identity</State>}
                            {c.due.quiet && <State tone="flag">gone quiet</State>}
                            {undecided > 0 && (
                              <State tone="sel">
                                {undecided} awaiting
                              </State>
                            )}
                            {undecided === 0 && c.drafts.length > 0 && (
                              <State tone="ok">decided</State>
                            )}
                            {c.drafts.length === 0 && <State>no draft</State>}
                            {c.pirateOverlap && <State>fund overlap</State>}
                            {hunterLive.length > 0 && (
                              <State
                                tone="ok"
                                title={`hunter referral path: ${hunterLive
                                  .map((h) => h.employer)
                                  .join(", ")}`}
                              >
                                hunter path
                              </State>
                            )}
                            {hunterBarred.length > 0 && (
                              <State
                                tone="flag"
                                title={`hunter barred this contact as a referral: ${hunterBarred
                                  .map((h) => `${h.employer} — ${h.note}`)
                                  .join(" · ")}`}
                              >
                                hunter barred
                              </State>
                            )}
                          </div>
                        </td>
                      </tr>
                    );
                  })}
                </tbody>
              </table>
            </section>
          ))}
        </div>
      )}
    </div>
  );
}
