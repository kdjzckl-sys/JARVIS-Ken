"use client";

import type { EventRoster } from "@/lib/network-parse.mjs";
import { Panel } from "./Primitives";

/**
 * THE PIRATE DESK'S BINDING CONSTRAINT, stated first and at full weight.
 *
 * Eight verified alumni with three already warm is a solved sourcing problem.
 * What is missing is a night to invite them to — and a first touch that says
 * "this fall, date TBD" converts materially worse than one that names a date.
 * So every other number on this desk is downstream of an empty roster, and the
 * roster gets the top of the desk rather than a dashed box buried in a table
 * panel.
 *
 * The asks are quoted from `events.md` in the file's own words. The file is the
 * authority on what it needs; paraphrasing them into a generic empty state loses
 * the specificity that makes them actionable.
 */
export function EventsPanel({ events }: { events: EventRoster }) {
  const empty = events.events.length === 0;

  if (!empty) {
    return (
      <Panel
        title="Fund events"
        count={String(events.events.length)}
        rule="the date is what every alumni touch is selling — name it in the first line"
      >
        <ul className="space-y-1.5">
          {events.events.map((e, i) => (
            <li key={i} className="flex items-baseline gap-3">
              <span
                className="shrink-0 font-mono text-[10.5px] tabular-nums"
                style={{ color: e.date ? "var(--accent)" : "var(--urgent)" }}
              >
                {e.date || "no date"}
              </span>
              <span className="text-[12px] text-[var(--text)]">{e.title}</span>
            </li>
          ))}
        </ul>
      </Panel>
    );
  }

  return (
    <section
      className="cmd-panel p-5"
      style={{ borderColor: "var(--urgent)", background: "rgba(212,105,74,0.05)" }}
    >
      <div className="flex flex-wrap items-baseline gap-3">
        <h2
          className="text-[11px] font-medium uppercase tracking-wide2"
          style={{ color: "var(--urgent)" }}
        >
          Blocked — no dated event
        </h2>
        <span className="text-[11px] text-[var(--text-faint)]">
          events.md · the whole pirate pipeline is downstream of this
        </span>
      </div>

      <p className="mt-2 max-w-[68ch] text-[13px] leading-relaxed text-[var(--text)]">
        The roster is empty, so every alumni touch below is selling{" "}
        <span style={{ color: "var(--urgent)" }}>&ldquo;this fall, date TBD&rdquo;</span>. Sourcing
        is not the constraint here and neither is the draft quality — set a night and the same
        pipeline converts on a materially better ask.
      </p>

      {events.needs.length > 0 && (
        <ol className="mt-4 space-y-2">
          {events.needs.map((n, i) => (
            <li key={i} className="flex gap-3">
              <span
                className="shrink-0 font-mono text-[10px] tabular-nums"
                style={{ color: "var(--urgent)" }}
              >
                {String(i + 1).padStart(2, "0")}
              </span>
              <span className="text-[11.5px] leading-snug text-[var(--text-dim)]">{n}</span>
            </li>
          ))}
        </ol>
      )}
    </section>
  );
}
