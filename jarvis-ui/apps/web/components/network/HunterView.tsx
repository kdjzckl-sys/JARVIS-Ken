"use client";

import type { NetworkSnapshot } from "@/lib/network";
import { Badge, Callout, EmptyState, ErrorBanner } from "./ds";
import { roleLaneLabel } from "./lane";

/**
 * Hunter — live roles with no way in.
 *
 * WHY A JOB LANE LIVES ON THE NETWORK BOARD: for five passes hunter grepped
 * every contact file against every employer it sourced and wrote the answer —
 * almost always "none in CRM" — into a role file nobody opens. Those are the
 * most qualified networking targets the system produces: each arrives with a fit
 * score and a deadline attached. Surfaced here as coverage gaps, they are a
 * sourcing brief for extro.
 *
 * THE LOAD-BEARING RULE: a referral verdict FAILS CLOSED. A contact named in a
 * role's referral section is BARRED unless the prose affirmatively describes a
 * way in. A pattern-list check read both live warnings on this board as open
 * paths — "he is not an Optiver referral and must not be used as one" among them
 * — because pattern lists lose that game and the default has to carry it. A path
 * shown as barred costs one file open; a bar shown as a path burns a
 * relationship hunter wrote three paragraphs to protect.
 */
export function HunterView({
  snapshot,
  onOpen,
}: {
  snapshot: NetworkSnapshot;
  onOpen: (slug: string) => void;
}) {
  const { career } = snapshot;
  const { queue, gaps, roles, live } = career;

  return (
    <div className="nx-scroll h-full overflow-y-auto px-6 py-5">
      {career.errors.length > 0 && (
        <div className="mb-5">
          <ErrorBanner errors={career.errors} />
        </div>
      )}

      <div className="flex flex-wrap items-baseline gap-3">
        <h2 className="nx-h1">Apply queue</h2>
        <span className="nx-meta nx-num">{queue.items.length}</span>
        <span className="nx-meta">
          capped at {queue.cap}
          {queue.updated ? ` · hunter rewrote it ${queue.updated}` : ""} · hunter never submits, the
          click is yours
        </span>
      </div>

      {queue.mismatch && (
        <div className="mt-3">
          <Callout tone="danger" title="Count disagrees">
            <p className="nx-body">
              Frontmatter claims {queue.reportedLiveItems} live items; {queue.items.length} numbered
              headings exist. The parsed number is authoritative.
            </p>
          </Callout>
        </div>
      )}
      {queue.overCap && (
        <div className="mt-3">
          <Callout tone="warn" title="Over its own cap">
            <p className="nx-body">
              {queue.items.length} items against a self-imposed cap of {queue.cap}.
            </p>
          </Callout>
        </div>
      )}

      <div className="mt-3 overflow-hidden" style={{ border: "1px solid var(--nx-line)", borderRadius: "var(--nx-r-lg)" }}>
        {queue.items.length === 0 ? (
          <EmptyState title="Nothing queued">
            No numbered items in the apply queue. hunter writes them on its pass.
          </EmptyState>
        ) : (
          <table className="nx-table">
            <thead>
              <tr>
                <th scope="col" style={{ width: 44 }}>
                  #
                </th>
                <th scope="col" style={{ width: "26%" }}>
                  Employer
                </th>
                <th scope="col">Role</th>
                <th scope="col" style={{ width: 150 }}>
                  Clock
                </th>
              </tr>
            </thead>
            <tbody>
              {queue.items.map((q) => (
                <tr key={q.n}>
                  <td className="nx-mono">{q.n}</td>
                  <td className="nx-td-strong">{q.employer}</td>
                  <td>{q.role}</td>
                  <td>
                    <span className="nx-num block">{q.clock || "no date stated"}</span>
                    {q.closesDate && <span className="nx-mono block">{q.closesDate}</span>}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
      </div>

      {/* ── the product: doors that don't exist yet ─────────────────────── */}
      <div className="mt-7 flex flex-wrap items-baseline gap-3">
        <h2 className="nx-h1">No door</h2>
        <span className="nx-meta nx-num">{gaps.length}</span>
        <span className="nx-meta">
          live, packet-eligible roles with nobody in the CRM to ask — the most qualified networking
          targets the system produces · sorted by clock
        </span>
      </div>

      {gaps.length === 0 ? (
        <div className="mt-3">
          <EmptyState title={live.length === 0 ? "No live roles" : "Every live role has a door"}>
            {live.length === 0
              ? "Nothing live on the board, so nothing to need a door into."
              : "Every live role names somebody in the CRM. Check the referral prose before treating one as a path."}
          </EmptyState>
        </div>
      ) : (
        <div className="mt-3 flex flex-col gap-2">
          {gaps.map((gap) => (
            <article
              key={gap.slug}
              className="px-4 py-3.5"
              style={{ border: "1px solid var(--nx-line)", borderRadius: "var(--nx-r-lg)", background: "var(--nx-surface)" }}
            >
              <div className="flex flex-wrap items-baseline justify-between gap-x-4 gap-y-1.5">
                <div className="min-w-0">
                  <h3 className="nx-h3">{gap.employer}</h3>
                  <p className="nx-meta">{gap.role}</p>
                </div>
                <div className="flex flex-wrap items-center gap-1.5">
                  <Badge>{roleLaneLabel(gap.lane)}</Badge>
                  {gap.score !== null && <Badge tone="accent">fit {gap.score}</Badge>}
                  <Badge tone={gap.daysToClose !== null && gap.daysToClose <= 14 ? "warn" : "neutral"}>
                    {gap.rolling
                      ? "rolling"
                      : gap.daysToClose !== null
                        ? `in ${gap.daysToClose}d · ${gap.closes}`
                        : "no close date"}
                  </Badge>
                </div>
              </div>

              {/* No paragraph in the no-mentions case: "nobody in the CRM
                  mentions them" is the DEFINITION of this section and the
                  heading already says it. Printed per row it said nothing new
                  nine times and cost about 40% of the view's height. */}
              {gap.mentions.length > 0 && (
                <p className="nx-body mt-2">
                  <span className="nx-label mr-2">Mentions</span>
                  {gap.mentions.map((m, i) => (
                    <span key={m.slug}>
                      {i > 0 && ", "}
                      <button
                        type="button"
                        onClick={() => onOpen(m.slug)}
                        className="hover:underline"
                        style={{ color: "var(--nx-accent)" }}
                      >
                        {m.name}
                      </button>
                    </span>
                  ))}
                  <span className="nx-meta"> · substring match, not hunter&apos;s verdict — open the file before acting on it.</span>
                </p>
              )}

              {gap.barred.length > 0 && (
                <ul className="mt-2 space-y-1.5">
                  {gap.barred.map((b) => (
                    <li key={b.slug} className="nx-body" style={{ color: "var(--nx-danger)" }}>
                      <span className="nx-label mr-2" style={{ color: "var(--nx-danger)" }}>
                        Barred
                      </span>
                      <button
                        type="button"
                        onClick={() => onOpen(b.slug)}
                        className="hover:underline"
                        style={{ color: "var(--nx-danger)" }}
                      >
                        {b.slug}
                      </button>
                      {b.note ? ` — ${b.note}` : ""}
                    </li>
                  ))}
                </ul>
              )}
            </article>
          ))}
        </div>
      )}

      <div className="mt-7 flex flex-wrap items-baseline gap-3">
        <h2 className="nx-h1">Board</h2>
        <span className="nx-meta nx-num">{roles.length}</span>
        <span className="nx-meta">
          {live.length} live of {roles.length} on the board
        </span>
      </div>
      <div className="mt-3 flex flex-wrap gap-2">
        {Object.entries(career.split).map(([status, n]) => (
          <Badge key={status} tone={status === "open" ? "ok" : "neutral"}>
            {status} <span className="nx-num">{n}</span>
          </Badge>
        ))}
      </div>
    </div>
  );
}
