"use client";

import type { LaneView } from "@/lib/network";
import type { AlumniRow } from "@/lib/network-parse.mjs";
import { CadenceMeter, Chip, Panel } from "./Primitives";
import { laneMeta, nameKey, priorityColor } from "./lane";

/**
 * Pipeline by lane, with each lane's cadence ceiling shown as the governing
 * rule it is.
 *
 * The `pirate_overlap` contacts are the reason this panel exists in this shape
 * (CRM-SPEC hard constraint 6): several people sit in both CRMs, and the split
 * is by ASK, not by person — extro owns the 1:1 career relationship, pirate owns
 * the institutional Hall Street Fund invitation. Each overlapping card therefore
 * states BOTH asks and their dates, so Kenneth can see at a glance that firing
 * one would land inside the other's four-week radius.
 */
export function LanesPanel({
  lanes,
  alumni,
  onOpen,
}: {
  lanes: LaneView[];
  alumni: AlumniRow[];
  onOpen: (slug: string) => void;
}) {
  const alumniByName = new Map(alumni.map((a) => [nameKey(a.name), a]));
  const total = lanes.reduce((n, l) => n + l.contacts.length, 0);

  return (
    <Panel
      title="Pipeline by lane"
      count={String(total)}
      rule="the ceiling is the rule — never touch faster than the lane allows"
    >
      <div className="grid gap-3 md:grid-cols-2 xl:grid-cols-4">
        {lanes
          .filter((l) => l.contacts.length > 0)
          .map((lane) => {
            const meta = laneMeta(lane.lane);
            return (
              <div key={lane.lane} className="min-w-0">
                <div
                  className="mb-2 flex items-baseline justify-between border-b pb-1.5"
                  style={{ borderColor: meta.color }}
                >
                  <span
                    className="text-[11px] font-medium uppercase tracking-wide2"
                    style={{ color: meta.color }}
                  >
                    {meta.label}
                  </span>
                  <span className="text-[11px] tabular-nums text-[var(--text-dim)]">
                    {lane.contacts.length}
                  </span>
                </div>
                <div className="mb-2 text-[10px] leading-snug text-[var(--text-faint)]">
                  <div>ceiling {lane.cadence.label}</div>
                  <div className="italic">{lane.cadence.game}</div>
                </div>

                <div className="space-y-1.5">
                  {lane.contacts.map((c) => {
                    const pirateRow = c.pirateOverlap ? alumniByName.get(nameKey(c.name)) : undefined;
                    return (
                      <button
                        key={c.slug}
                        type="button"
                        onClick={() => onOpen(c.slug)}
                        className="w-full rounded p-2 text-left transition-colors hover:bg-[rgba(232,179,74,0.05)]"
                        style={{ background: "var(--bg-raised)" }}
                      >
                        <div className="flex items-start justify-between gap-2">
                          <span className="min-w-0 truncate text-[12px] text-[var(--text)]">
                            {c.name}
                          </span>
                          <span
                            className="mt-1 h-1.5 w-1.5 shrink-0 rounded-full"
                            style={{ background: priorityColor(c.priority) }}
                            title={`${c.priority} priority`}
                          />
                        </div>
                        <div className="truncate text-[10px] text-[var(--text-faint)]">{c.firm}</div>

                        <div className="mt-1.5 flex flex-wrap gap-1">
                          {!c.gateComplete && <Chip tone="urgent">confirm identity</Chip>}
                          {c.blockedBy && <Chip tone="urgent">blocked</Chip>}
                          {c.drafts.length > 0 && (
                            <Chip tone={c.undecidedDrafts.length ? "accent" : "ok"}>
                              {c.drafts.length} draft{c.drafts.length > 1 ? "s" : ""}
                            </Chip>
                          )}
                          {/* Decisions are per draft, so a contact can be
                              partly decided — show the fraction, not a single
                              verdict that would misrepresent the other draft. */}
                          {Object.keys(c.decisions).length > 0 && (
                            <Chip tone={c.undecidedDrafts.length ? "steel" : "ok"}>
                              {Object.keys(c.decisions).length}/{c.drafts.length} decided
                            </Chip>
                          )}
                        </div>

                        {/* Both asks, side by side — the no-double-touch rule. */}
                        {c.pirateOverlap && (
                          <div
                            className="mt-1.5 rounded px-1.5 py-1 text-[9.5px] leading-snug"
                            style={{
                              border: "1px solid var(--accent-2)",
                              color: "var(--text-dim)",
                            }}
                          >
                            <div className="uppercase tracking-wide2" style={{ color: "var(--accent-2)" }}>
                              both lanes live
                            </div>
                            <div>extro 1:1 — {c.nextTouch || c.plannedFirstTouch || "unscheduled"}</div>
                            <div>
                              pirate fund —{" "}
                              {pirateRow
                                ? `${pirateRow.status}${pirateRow.nextTouch ? ` · ${pirateRow.nextTouch}` : ""}`
                                : "not in the fund pipeline"}
                            </div>
                          </div>
                        )}

                        {c.blockedBy && (
                          <div className="mt-1 text-[9.5px]" style={{ color: "var(--urgent)" }}>
                            behind {c.blockedBy}
                          </div>
                        )}

                        <CadenceMeter
                          ageDays={c.due.ageDays}
                          ceiling={c.due.ceiling}
                          untouched={c.due.untouched}
                        />
                      </button>
                    );
                  })}
                </div>
              </div>
            );
          })}
      </div>
    </Panel>
  );
}
