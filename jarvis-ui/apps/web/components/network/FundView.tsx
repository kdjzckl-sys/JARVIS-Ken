"use client";

import type { NetworkSnapshot } from "@/lib/network";
import { Badge, Callout, EmptyState } from "./ds";

/**
 * Hall Street Fund — pirate's institutional alumni lane.
 *
 * A DIFFERENT SHAPE OF PROBLEM from the extro roster, and the reason it is its
 * own view rather than another lane in Contacts. extro schedules relationships
 * on a calendar, so a time rail works. pirate advances ONE institutional ask
 * through dependency gates, and its `next touch` column holds CONDITIONS, not
 * dates — "after Glory/Reddy reply", "fall first touch", "route via Stillman,
 * not cold". Zero parseable dates across the pipeline, and that is correct
 * rather than missing data.
 *
 * So there is no countdown here and no "days until" anywhere. The funnel is the
 * story: what is sourced, drafted, sent, replied and confirmed — which is how
 * you see that the whole lane is dammed at the manual send, not at sourcing.
 */
export function FundView({ snapshot }: { snapshot: NetworkSnapshot }) {
  const { alumni, unverified, events } = snapshot;

  const stage = (s: string) => alumni.filter((r) => r.status === s).length;
  const sourced = stage("sourced");
  const drafted = stage("drafted");
  const sent = stage("sent");
  const replied = stage("replied");
  const confirmed = stage("confirmed");
  const upstream = alumni.length - sent - replied - confirmed;

  /**
   * Rows whose status is not one of the five stages.
   *
   * pirate writes statuses the legend does not cover — there is a `reserved` row
   * it owns and deliberately keeps out of the funnel. Rendering only the five
   * known stages made those rows vanish from the display while still counting
   * toward the total, so the cards summed to 63 against a pipeline of 64 and
   * nothing on screen explained the missing one. A status this board has no card
   * for gets its own card rather than being dropped.
   */
  const KNOWN = new Set(["sourced", "drafted", "sent", "replied", "confirmed"]);
  const other = alumni.filter((r) => !KNOWN.has(r.status));
  const otherLabels = [...new Set(other.map((r) => r.status || "no status"))];

  return (
    <div className="nx-scroll h-full overflow-y-auto px-6 py-5">
      {/* The events file gates the entire pipeline: with no date, every row
          below is an invitation to nothing. Stated first, as a constraint, not
          filed away as an empty section. */}
      {events.events.length === 0 ? (
        <Callout tone="danger" title="No Hall Street Fund date exists">
          <p className="nx-body nx-measure">
            Until one does, every row in the pipeline is an invitation to nothing. This is the
            constraint, not a gap in the display.
          </p>
          {events.needs.length > 0 && (
            <ul className="mt-2 space-y-1">
              {events.needs.map((n, i) => (
                <li key={i} className="nx-body nx-measure">
                  <span className="nx-label mr-2">Needs</span>
                  {n}
                </li>
              ))}
            </ul>
          )}
        </Callout>
      ) : (
        <Callout tone="ok" title={`${events.events.length} date on the books`}>
          <ul className="mt-1 space-y-1">
            {events.events.map((e, i) => (
              <li key={i} className="nx-body">
                <span className="nx-mono mr-2">{e.date}</span>
                {e.title}
              </li>
            ))}
          </ul>
        </Callout>
      )}

      <div className="mt-6 flex flex-wrap items-baseline gap-3">
        <h2 className="nx-h1">Pipeline</h2>
        <span className="nx-meta nx-num">{alumni.length}</span>
        <span className="nx-meta">every next step is a condition, not a date</span>
        {sent === 0 && upstream > 0 && (
          <span className="ml-auto">
            <Badge tone="danger">Dammed at sent · {upstream} waiting</Badge>
          </span>
        )}
      </div>

      <div className="mt-3 flex flex-wrap gap-2">
        <Stage n={sourced} label="Sourced" />
        <Stage n={drafted} label="Drafted" />
        <Stage n={sent} label="Sent" tone={sent === 0 ? "danger" : "ok"} />
        <Stage n={replied} label="Replied" tone={replied === 0 ? "danger" : "ok"} />
        <Stage n={confirmed} label="Confirmed" tone={confirmed === 0 ? "danger" : "ok"} />
        {other.length > 0 && <Stage n={other.length} label={otherLabels.join(" · ")} />}
      </div>

      {upstream > 0 && sent === 0 && (
        <p className="nx-body nx-measure mt-3">
          {upstream} rows sit upstream of <b style={{ color: "var(--nx-fg)" }}>sent</b>. Nothing on
          this board can move them — sending is manual, by design. Clearing the dam is Kenneth&apos;s
          send, not an agent pass.
        </p>
      )}

      <div className="mt-4 overflow-hidden" style={{ border: "1px solid var(--nx-line)", borderRadius: "var(--nx-r-lg)" }}>
        <table className="nx-table">
          <thead>
            <tr>
              <th scope="col" style={{ width: "24%" }}>
                Alumnus
              </th>
              <th scope="col">Seat</th>
              <th scope="col" style={{ width: 110 }}>
                Stage
              </th>
              <th scope="col" style={{ width: "30%" }}>
                Waiting on — as written in the file
              </th>
            </tr>
          </thead>
          <tbody>
            {alumni.map((r, i) => (
              <tr key={`${r.name}-${i}`}>
                <td className="nx-td-strong">
                  <span className="block truncate">{r.name}</span>
                  <span className="nx-meta block truncate">
                    {r.firm || "no firm on file"}
                    {r.shuTie ? ` · ${r.shuTie}` : ""}
                  </span>
                </td>
                <td>
                  <span className="block truncate" title={r.seat}>
                    {r.seat || "—"}
                  </span>
                </td>
                <td>
                  <Badge tone={r.status === "sent" || r.status === "replied" || r.status === "confirmed" ? "ok" : "neutral"}>
                    {r.status || "—"}
                  </Badge>
                  {!r.verified && (
                    <div className="mt-1">
                      <Badge tone="warn">Unverified</Badge>
                    </div>
                  )}
                </td>
                <td className="nx-mono">{r.nextTouch || "—"}</td>
              </tr>
            ))}
          </tbody>
        </table>
        {alumni.length === 0 && <EmptyState title="Pipeline is empty">pirate writes these rows on its pass.</EmptyState>}
      </div>

      {unverified.length > 0 && (
        <>
          <div className="mt-7 flex flex-wrap items-baseline gap-3">
            <h2 className="nx-h1">Unverified</h2>
            <span className="nx-meta nx-num">{unverified.length}</span>
            <span className="nx-meta">
              named but not yet cleared — what is known, and what is still missing
            </span>
          </div>
          <div className="mt-3 overflow-hidden" style={{ border: "1px solid var(--nx-line)", borderRadius: "var(--nx-r-lg)" }}>
            <table className="nx-table">
              <thead>
                <tr>
                  <th scope="col" style={{ width: "24%" }}>
                    Name
                  </th>
                  <th scope="col">What is known</th>
                  <th scope="col" style={{ width: "30%" }}>
                    Still missing
                  </th>
                </tr>
              </thead>
              <tbody>
                {unverified.map((r, i) => (
                  <tr key={`${r.name}-${i}`}>
                    <td className="nx-td-strong">{r.name}</td>
                    <td>{r.known || "—"}</td>
                    <td style={{ color: "var(--nx-warn)" }}>{r.missing || "—"}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </>
      )}
    </div>
  );
}

function Stage({ n, label, tone = "neutral" }: { n: number; label: string; tone?: "neutral" | "ok" | "danger" }) {
  return (
    <div
      className="px-4 py-2.5"
      style={{
        border: "1px solid var(--nx-line)",
        borderRadius: "var(--nx-r)",
        background: "var(--nx-surface)",
        minWidth: 108,
      }}
    >
      <div
        className="nx-num"
        style={{
          fontSize: 22,
          fontWeight: 600,
          lineHeight: 1.1,
          color: tone === "danger" ? "var(--nx-danger)" : tone === "ok" ? "var(--nx-ok)" : "var(--nx-fg)",
        }}
      >
        {n}
      </div>
      <div className="nx-label mt-1">{label}</div>
    </div>
  );
}
