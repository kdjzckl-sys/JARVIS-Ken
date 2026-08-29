"use client";

import { useEffect, useRef } from "react";
import { Badge, Button, EmptyState, Icon } from "./ds";
import { laneMeta, whenLabel } from "./lane";
import type { WorkItem } from "./work";

/**
 * The work queue — the ordered list of things to act on, and the left half of
 * the working area.
 *
 * A real listbox rather than a stack of clickable cards: this board is worked
 * from the keyboard while reading the message beside it, so arrow keys move the
 * selection, Home and End jump the ends, and a roving tabindex makes the whole
 * list one Tab stop instead of one per contact.
 *
 * A row answers four questions and no more — who, how late, whether it is
 * actionable, and (only when a contact owns several rows) which of their
 * messages this is. Everything else is one keystroke away in the panel beside
 * it.
 */
export function QueueList({
  items,
  total,
  selectedId,
  onSelect,
  lateCount,
  query,
  onQuery,
  readyOnly,
  onReadyOnly,
}: {
  /** Already filtered. `total` is the unfiltered count, for the "x of y" head. */
  items: WorkItem[];
  total: number;
  selectedId: string | null;
  onSelect: (id: string) => void;
  lateCount: number;
  query: string;
  onQuery: (v: string) => void;
  readyOnly: boolean;
  onReadyOnly: (v: boolean) => void;
}) {
  const refs = useRef<Record<string, HTMLButtonElement | null>>({});

  // Keep the selected row in view when the selection moves by keyboard.
  useEffect(() => {
    if (!selectedId) return;
    refs.current[selectedId]?.scrollIntoView({ block: "nearest" });
  }, [selectedId]);

  const move = (delta: number) => {
    if (!items.length) return;
    const i = items.findIndex((x) => x.id === selectedId);
    const next = i === -1 ? 0 : Math.max(0, Math.min(items.length - 1, i + delta));
    const id = items[next].id;
    onSelect(id);
    refs.current[id]?.focus();
  };

  const onKeyDown = (e: React.KeyboardEvent) => {
    let handled = true;
    if (e.key === "ArrowDown" || e.key === "j") move(1);
    else if (e.key === "ArrowUp" || e.key === "k") move(-1);
    else if (e.key === "Home") move(-items.length);
    else if (e.key === "End") move(items.length);
    else handled = false;
    if (handled) e.preventDefault();
  };

  /** Slugs owning more than one row in the CURRENT list. */
  const dupSlugs = (() => {
    const seen = new Map<string, number>();
    for (const i of items) seen.set(i.contact.slug, (seen.get(i.contact.slug) ?? 0) + 1);
    return new Set([...seen].filter(([, n]) => n > 1).map(([slug]) => slug));
  })();

  return (
    // `h-full` is load-bearing. Without it this root is height:auto, so the
    // `flex-1` scroller below has no bounded parent to take a share OF and the
    // list renders every row at full height without ever scrolling. At 135 items
    // that measured 7444px inside a 1000px viewport, clipped by the shell: 14
    // rows reachable, 121 unreachable by scroll AND by arrow key, since
    // scrollIntoView does nothing inside a container that does not scroll.
    <div className="flex h-full min-h-0 flex-col">
      <div
        className="shrink-0 px-3 py-3"
        style={{ borderBottom: "1px solid var(--nx-line)" }}
      >
        <div className="mb-2.5 flex items-baseline gap-2">
          <h2 className="nx-h3">Queue</h2>
          <span className="nx-meta nx-num">
            {items.length === total ? total : `${items.length} of ${total}`}
          </span>
          {lateCount > 0 && (
            <span className="ml-auto">
              <Badge tone="danger">{lateCount} late</Badge>
            </span>
          )}
        </div>

        {/* A SEARCH BOX AND ONE TOGGLE.
            134 rows with no way to narrow them meant the only route to a person
            was to scroll for them, and the only way to find work that could
            actually go out today was to read every row's status. Deliberately
            two controls and not a filter panel: every other axis (lane,
            priority, channel) is already a column on the Contacts view, which is
            the surface for browsing. This one is for working. */}
        <div className="flex items-center gap-2">
          <div className="relative min-w-0 flex-1">
            <span
              className="pointer-events-none absolute left-2.5 top-1/2 -translate-y-1/2"
              style={{ color: "var(--nx-fg-3)" }}
            >
              <Icon name="search" className="!h-3.5 !w-3.5" />
            </span>
            <input
              type="search"
              value={query}
              onChange={(e) => onQuery(e.target.value)}
              placeholder="Search name or firm"
              aria-label="Search the queue by name or firm"
              className="nx-input w-full"
              style={{ paddingLeft: 30 }}
            />
          </div>
          <Button
            size="sm"
            variant="secondary"
            aria-pressed={readyOnly}
            onClick={() => onReadyOnly(!readyOnly)}
            title="Only messages that are finished and allowed to go out"
          >
            Ready
          </Button>
        </div>
      </div>

      {items.length === 0 ? (
        <EmptyState title={total > 0 ? "No matches" : "Queue is clear"}>
          {total > 0
            ? "Clear the search, or switch Ready off to see work that is not sendable yet."
            : "Nothing is due and every message has a verdict. Check Contacts for who is drifting toward a cadence ceiling."}
        </EmptyState>
      ) : (
        <div
          role="listbox"
          aria-label="Work queue"
          tabIndex={-1}
          onKeyDown={onKeyDown}
          className="nx-scroll min-h-0 flex-1 overflow-y-auto"
        >
          {items.map((item) => {
            const on = item.id === selectedId;
            const late = item.days !== null && item.days < 0;
            const meta = laneMeta(item.contact.lane);
            const blocked = item.draft !== null && !item.draft.quality.ok;
            const gated = !item.contact.canApprove;
            const sibling = dupSlugs.has(item.contact.slug);

            return (
              <button
                key={item.id}
                ref={(el) => {
                  refs.current[item.id] = el;
                }}
                type="button"
                role="option"
                aria-selected={on}
                tabIndex={on ? 0 : -1}
                onClick={() => onSelect(item.id)}
                onFocus={() => onSelect(item.id)}
                className="nx-row"
              >
                <div className="flex items-baseline justify-between gap-3">
                  <span
                    className="truncate"
                    style={{ fontSize: 13.5, fontWeight: 500, color: "var(--nx-fg)" }}
                  >
                    {item.contact.name}
                  </span>
                  <span
                    className="nx-meta nx-num shrink-0"
                    style={{ color: late ? "var(--nx-danger)" : "var(--nx-fg-3)" }}
                  >
                    {item.late && item.days === null ? "past ceiling" : whenLabel(item.days)}
                  </span>
                </div>

                <div className="mt-0.5 flex min-w-0 items-baseline gap-1">
                  <span className="nx-meta truncate">
                    {meta.label} · {item.contact.firm || item.contact.role || "no firm on file"}
                  </span>
                  {/* Outside the truncating span on purpose: when a contact owns
                      several rows this is the only thing separating them, so it
                      is the last thing that may be clipped. */}
                  {sibling && (
                    <span className="nx-meta shrink-0" style={{ color: "var(--nx-fg-2)" }}>
                      · {item.draft?.sendDate || `draft ${item.draftIndex + 1}`}
                    </span>
                  )}
                </div>

                <div className="mt-1.5 flex flex-wrap items-center gap-1.5">
                  {/* PLAIN WORDS. These read as the board's own jargon — "gated",
                      "unresearched", "verdict" — and each named a mechanism
                      rather than telling Kenneth what to do about it. What he
                      needs from a row is whether he can act on it. */}
                  {gated ? (
                    <Badge tone="danger">
                      <Icon name="lock" className="!h-3 !w-3" />
                      Locked
                    </Badge>
                  ) : blocked ? (
                    <Badge tone="warn">Not ready</Badge>
                  ) : item.kind === "draft" ? (
                    <Badge tone="accent">Your call</Badge>
                  ) : (
                    <Badge>No message</Badge>
                  )}
                  {item.collision && (
                    <Badge tone="warn" title={`Fund ask is ${item.collision.status}`}>
                      Fund ask armed
                    </Badge>
                  )}
                </div>
              </button>
            );
          })}
        </div>
      )}
    </div>
  );
}
