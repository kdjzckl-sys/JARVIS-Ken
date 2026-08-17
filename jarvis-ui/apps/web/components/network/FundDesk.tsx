"use client";

import type { NetworkSnapshot } from "@/lib/network";
import { Empty, Head, State } from "./ui";

/**
 * THE FUND DESK — pirate's one institutional ask, and what it is stuck behind.
 *
 * Three panels became one page. The old build gave the event roster, the stage
 * funnel and the alumni table a full panel each, which meant the single most
 * important fact on this desk — there is no event date, so every invitation
 * below is an invitation to nothing — was one card among three of equal weight.
 * It leads now, as a sentence, and the funnel is compressed from five tiles with
 * bars into one line of counts, because five numbers do not need five cards.
 *
 * The roster keeps its table, and the per-stage "waiting on" lists are folded
 * into it as a column: the blocking condition belongs on the row it blocks, not
 * in a second list of the same names further down.
 *
 * There is deliberately no time axis here. Every `next touch` cell in
 * `pipeline.md` is a CONDITION — "after Glory/Reddy reply", "fall first touch",
 * "route via Stillman, not cold" — not a date. Plotting them on a calendar would
 * render an empty chart, or invite someone to invent dates so it looked full.
 */

/** The status legend from `pipeline.md`, in the order the ask moves through. */
const FLOW = ["sourced", "drafted", "sent", "replied", "confirmed"] as const;
const TERMINAL = ["declined", "quiet"] as const;

export function FundDesk({ snapshot }: { snapshot: NetworkSnapshot }) {
  const { alumni, unverified, events } = snapshot;

  const byStage = new Map<string, number>();
  for (const a of alumni) byStage.set(a.status || "unset", (byStage.get(a.status || "unset") ?? 0) + 1);

  const inFlow = FLOW.map((s) => ({ stage: s, n: byStage.get(s) ?? 0 }));
  // The dam: the earliest empty stage that still has people pooled behind it. An
  // empty stage with nothing upstream is a pipeline that hasn't reached there
  // yet, which is not a blockage and isn't called one.
  let damIndex = -1;
  for (let i = 0; i < inFlow.length; i++) {
    if (inFlow[i].n > 0) continue;
    if (inFlow.slice(0, i).reduce((n, s) => n + s.n, 0) > 0) {
      damIndex = i;
      break;
    }
  }
  const pooled = damIndex >= 0 ? inFlow.slice(0, damIndex).reduce((n, s) => n + s.n, 0) : 0;
  const terminal = TERMINAL.map((s) => ({ stage: s, n: byStage.get(s) ?? 0 })).filter((s) => s.n > 0);
  const unknown = [...byStage.keys()].filter(
    (s) =>
      !(FLOW as readonly string[]).includes(s) && !(TERMINAL as readonly string[]).includes(s),
  );

  return (
    <div className="px-5 pt-1 pb-8">
      {/* ── the binding constraint, stated first and plainly ────────────── */}
      <section>
        <Head
          label="events"
          count={events.events.length}
          rule="alumni/events.md · the date every invitation below is an invitation to"
        />
        {events.events.length === 0 ? (
          <Empty needs={events.needs}>
            No Hall Street Fund date exists. Until one does, every row in the pipeline is an
            invitation to nothing — this is the constraint, not a gap in the display.
          </Empty>
        ) : (
          <ul className="space-y-1">
            {events.events.map((e, i) => (
              <li key={i} className="nw-body" style={{ color: "var(--nw-ink)" }}>
                <span className="nw-meta mr-3">{e.date || "undated"}</span>
                {e.title}
              </li>
            ))}
          </ul>
        )}
      </section>

      {/* ── where the ask is stuck ──────────────────────────────────────── */}
      <section className="mt-7">
        <Head
          label="pipeline"
          count={alumni.length}
          rule="every next step is a condition, not a date"
          right={
            damIndex >= 0 ? (
              <State tone="flag">
                dammed at {inFlow[damIndex].stage} — {pooled} waiting
              </State>
            ) : null
          }
        />
        <div className="flex flex-wrap items-baseline gap-x-6 gap-y-1">
          {inFlow.map((s, i) => (
            <span key={s.stage} className="flex items-baseline gap-1.5">
              <span
                className="nw-meta"
                style={{ fontSize: 15, color: s.n ? "var(--nw-ink)" : "var(--nw-mute)" }}
              >
                {s.n}
              </span>
              <span
                className="nw-label"
                style={{ color: i === damIndex ? "var(--nw-flag)" : "var(--nw-mute)" }}
              >
                {s.stage}
              </span>
            </span>
          ))}
          {terminal.map((s) => (
            <span key={s.stage} className="flex items-baseline gap-1.5">
              <span className="nw-meta" style={{ fontSize: 15 }}>
                {s.n}
              </span>
              <span className="nw-label">{s.stage}</span>
            </span>
          ))}
          {/* A status the legend doesn't define is surfaced, never dropped — a
              typo'd stage must not make a person vanish from the funnel. */}
          {unknown.map((s) => (
            <span key={s} className="flex items-baseline gap-1.5" title="not a status pipeline.md defines">
              <span className="nw-meta" style={{ fontSize: 15, color: "var(--nw-flag)" }}>
                {byStage.get(s)}
              </span>
              <State tone="flag">{s} — not in the legend</State>
            </span>
          ))}
        </div>
        {damIndex >= 0 && (
          <p className="nw-body mt-2 max-w-[76ch]">
            {pooled} {pooled === 1 ? "row is" : "rows are"} sitting upstream of{" "}
            <b style={{ color: "var(--nw-flag)" }}>{inFlow[damIndex].stage}</b>. Nothing on this
            board can move them — sending is manual, by design. Clearing the dam is Kenneth&apos;s
            send, not an agent pass.
          </p>
        )}
      </section>

      {/* ── the roster ──────────────────────────────────────────────────── */}
      <section className="mt-6">
        {alumni.length === 0 ? (
          <Empty>No rows in alumni/pipeline.md.</Empty>
        ) : (
          <table className="nw-table">
            <thead>
              <tr>
                <th scope="col" style={{ width: "26%" }}>
                  alumnus
                </th>
                <th scope="col">seat</th>
                <th scope="col" style={{ width: 92 }}>
                  stage
                </th>
                <th scope="col" style={{ width: "30%" }}>
                  waiting on — as written in the file
                </th>
              </tr>
            </thead>
            <tbody>
              {alumni.map((a) => (
                <tr key={`${a.name}-${a.firm}`}>
                  <td>
                    <span className="nw-name">{a.name}</span>
                    <div className="nw-meta" style={{ color: "var(--nw-mute)" }}>
                      {a.firm} · {a.shuTie}
                    </div>
                  </td>
                  <td className="max-w-0">
                    <span className="block truncate" title={a.seat}>
                      {a.seat || "—"}
                    </span>
                  </td>
                  <td>
                    <State tone={a.status === "declined" || a.status === "quiet" ? "flag" : "neutral"}>
                      {a.status || "unset"}
                    </State>
                  </td>
                  <td className="nw-meta" style={{ color: "var(--nw-mute)" }}>
                    {a.nextTouch || "no next step recorded"}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
      </section>

      {/* ── blocked rows, visually demoted per CRM-SPEC constraint 5 ────── */}
      {unverified.length > 0 && (
        <section className="mt-7">
          <Head
            label="unverified"
            count={unverified.length}
            rule="failed the five-field gate · read-only, no approve action exists for these"
          />
          <table className="nw-table">
            <thead>
              <tr>
                <th scope="col" style={{ width: "26%" }}>
                  name
                </th>
                <th scope="col">what is known</th>
                <th scope="col" style={{ width: "30%" }}>
                  what is missing
                </th>
              </tr>
            </thead>
            <tbody>
              {unverified.map((u, i) => (
                <tr key={`${u.name}-${i}`}>
                  <td style={{ color: "var(--nw-mute)" }}>{u.name}</td>
                  <td style={{ color: "var(--nw-mute)" }}>{u.known}</td>
                  <td className="nw-meta" style={{ color: "var(--nw-flag)" }}>
                    {u.missing}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </section>
      )}
    </div>
  );
}
