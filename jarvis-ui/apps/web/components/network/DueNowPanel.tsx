"use client";

import type { ContactView } from "@/lib/network";
import { CadenceMeter, Chip, EmptyState, Panel } from "./Primitives";
import { laneMeta } from "./lane";

/**
 * PANEL 1 — Due now. The top panel and the reason to open the page.
 *
 * Two independent triggers, both from CRM-SPEC: a contact whose next_touch (or
 * planned_first_touch) has arrived, and a contact with no touch ever logged that
 * has sat past its lane's cadence ceiling. A contact hard-blocked by its own
 * file never lands here — surfacing "act on this" next to a rule saying don't is
 * how the rule gets broken.
 */
export function DueNowPanel({
  contacts,
  today,
  onOpen,
}: {
  contacts: ContactView[];
  today: string;
  onOpen: (slug: string) => void;
}) {
  return (
    <Panel
      title="Due now"
      count={String(contacts.length)}
      rule={`touch date reached, or past the lane ceiling with nothing logged · as of ${today}`}
    >
      {contacts.length === 0 ? (
        <EmptyState headline="Nothing is due today. Every contact is inside its lane's cadence ceiling." />
      ) : (
        <div className="grid gap-2 md:grid-cols-2 xl:grid-cols-3">
          {contacts.map((c) => {
            const meta = laneMeta(c.lane);
            const overdue = c.due.overdueDays > 0;
            return (
              <button
                key={c.slug}
                type="button"
                onClick={() => onOpen(c.slug)}
                className="rounded p-3 text-left transition-colors hover:bg-[rgba(232,179,74,0.05)]"
                style={{
                  background: "var(--bg-raised)",
                  borderLeft: `2px solid ${meta.color}`,
                }}
              >
                <div className="flex items-start justify-between gap-2">
                  <div className="min-w-0">
                    <div className="truncate text-[13px] font-medium text-[var(--text)]">{c.name}</div>
                    <div className="truncate text-[11px] text-[var(--text-dim)]">{c.role || c.firm}</div>
                  </div>
                  <div className="flex shrink-0 flex-col items-end gap-1">
                    <Chip tone={overdue ? "urgent" : "accent"}>
                      {overdue ? `${c.due.overdueDays}d overdue` : "today"}
                    </Chip>
                    <span className="text-[9.5px] uppercase tracking-wide2" style={{ color: meta.color }}>
                      {meta.label}
                    </span>
                  </div>
                </div>

                <div className="mt-2 flex flex-wrap items-center gap-1.5">
                  {c.due.quiet && <Chip tone="urgent">gone quiet</Chip>}
                  {c.drafts.length > 0 ? (
                    <Chip tone={c.undecidedDrafts.length ? "accent" : "ok"}>
                      {c.undecidedDrafts.length
                        ? `${c.undecidedDrafts.length} draft awaiting`
                        : "decided"}
                    </Chip>
                  ) : (
                    <Chip>no draft written</Chip>
                  )}
                  {c.pirateOverlap && <Chip tone="steel">pirate overlap</Chip>}
                </div>

                {c.gate.whyThem && (
                  <p className="mt-2 line-clamp-3 text-[11px] leading-snug text-[var(--text-dim)]">
                    {c.gate.whyThem}
                  </p>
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
      )}
    </Panel>
  );
}
