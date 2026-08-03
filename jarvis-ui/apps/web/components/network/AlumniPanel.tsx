"use client";

import type { AlumniRow, UnverifiedRow } from "@/lib/network-parse.mjs";
import { Chip, Panel } from "./Primitives";

/** pipeline.md status legend: sourced → drafted → sent → replied → confirmed | declined | quiet. */
const STATUS_TONE: Record<string, "dim" | "accent" | "ok" | "urgent" | "steel"> = {
  sourced: "dim",
  drafted: "accent",
  sent: "steel",
  replied: "ok",
  confirmed: "ok",
  declined: "urgent",
  quiet: "urgent",
};

/**
 * The alumni roster — pirate's institutional lane.
 *
 * The event blocker that governs this whole pipeline is its own panel above
 * (`EventsPanel`), because it is the constraint rather than a caveat on the
 * roster. What is left here is the roster itself: who is verified, where they
 * sit, and when they are next due.
 *
 * The unverified rows are rendered demoted and ACTIONLESS. They failed the
 * five-field gate, so they carry a CONFIRM-IDENTITY badge and no control that
 * could put them in front of a person (CRM-SPEC hard constraint 5).
 */
export function AlumniPanel({
  alumni,
  unverified,
}: {
  alumni: AlumniRow[];
  unverified: UnverifiedRow[];
}) {
  return (
    <Panel
      title="Alumni roster"
      count={`${alumni.length} verified`}
      rule="pirate's institutional lane · drafts only, Kenneth sends every touch"
    >
      <div className="overflow-x-auto rail-scroll">
        <table className="w-full min-w-[720px] border-collapse text-[11px]">
          <thead>
            <tr className="text-left text-[9.5px] uppercase tracking-wide2 text-[var(--text-faint)]">
              <th className="pb-1.5 pr-3 font-medium">Name</th>
              <th className="pb-1.5 pr-3 font-medium">Firm</th>
              <th className="pb-1.5 pr-3 font-medium">Seat</th>
              <th className="pb-1.5 pr-3 font-medium">SHU tie</th>
              <th className="pb-1.5 pr-3 font-medium">Status</th>
              <th className="pb-1.5 font-medium">Next touch</th>
            </tr>
          </thead>
          <tbody>
            {alumni.map((a) => (
              <tr key={a.name} style={{ borderTop: "1px solid var(--accent-edge)" }}>
                <td className="py-1.5 pr-3 text-[var(--text)]">{a.name}</td>
                <td className="py-1.5 pr-3 text-[var(--text-dim)]">{a.firm}</td>
                <td className="max-w-[280px] py-1.5 pr-3 text-[var(--text-faint)]">
                  <span className="line-clamp-2">{a.seat}</span>
                </td>
                <td className="py-1.5 pr-3 whitespace-nowrap text-[var(--text-dim)]">{a.shuTie}</td>
                <td className="py-1.5 pr-3">
                  <Chip tone={STATUS_TONE[a.status] ?? "dim"}>{a.status}</Chip>
                </td>
                <td className="py-1.5 text-[var(--text-faint)]">{a.nextTouch || "—"}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      <div className="mt-4">
        <div className="mb-2 flex items-baseline gap-3">
          <span className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">
            Blocked — failed the five-field gate
          </span>
          <span className="text-[11px] tabular-nums text-[var(--text-dim)]">{unverified.length}</span>
        </div>
        <div className="grid gap-1.5 md:grid-cols-2">
          {unverified.map((u) => (
            <div
              key={u.name}
              className="rounded p-2 opacity-70"
              style={{ background: "var(--bg-raised)", borderLeft: "2px solid var(--text-faint)" }}
            >
              <div className="flex items-start justify-between gap-2">
                <span className="text-[11.5px] text-[var(--text-dim)]">{u.name}</span>
                <Chip tone="urgent">confirm identity</Chip>
              </div>
              <div className="mt-1 text-[10px] text-[var(--text-faint)]">
                <span style={{ color: "var(--urgent)" }}>missing: </span>
                {u.missing}
              </div>
            </div>
          ))}
        </div>
        <p className="mt-2 text-[10px] leading-snug text-[var(--text-faint)]">
          These are read-only. No draft goes out from this list and no gap is closed by guessing —
          an inferred class year or a pattern-guessed email ends the thread and reflects on the fund.
        </p>
      </div>
    </Panel>
  );
}
