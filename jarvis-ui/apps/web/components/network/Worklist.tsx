"use client";

import { useEffect, useRef } from "react";
import { Empty, Head } from "./ui";
import { laneMeta, whenLabel } from "./lane";
import type { WorkItem } from "./work";

/**
 * The left rail: the ordered queue of work, one row per thing to do.
 *
 * A real listbox, not a stack of clickable cards — Kenneth works this board from
 * the keyboard while reading a draft, so arrow keys move the selection, Home and
 * End jump the ends, and the roving tabindex means one Tab stop for the whole
 * list rather than one per contact.
 *
 * Each row states four things and no more: who, what the action is, how late it
 * is, and whether the draft can go out at all. Everything else is one keystroke
 * away in the pane beside it.
 */
export function Worklist({
  items,
  selectedId,
  onSelect,
  lateCount,
}: {
  items: WorkItem[];
  selectedId: string | null;
  onSelect: (id: string) => void;
  lateCount: number;
}) {
  const listRef = useRef<HTMLDivElement | null>(null);
  const refs = useRef<Record<string, HTMLButtonElement | null>>({});

  // Keep the selected row in view when selection moves by keyboard.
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

  return (
    // `h-full` is load-bearing, not cosmetic. Without it this root is
    // height:auto, so `flex-1` on the listbox below has no bounded parent to
    // take its share OF — the list lays all its rows out at full height and
    // never scrolls. At 135 items that measured 7444px inside a 1000px
    // viewport, clipped by `overflow-hidden` on the page shell: the first ~14
    // rows were reachable and the other 121 could not be reached at all, by
    // scroll or by arrow key (scrollIntoView does nothing in a container that
    // does not scroll). The sibling panes already carry `h-full`; this one was
    // the only one that did not.
    <div className="flex h-full min-h-0 flex-col">
      <div className="shrink-0 px-3 pt-1">
        <Head
          label="worklist"
          count={items.length}
          rule={
            items.length === 0
              ? undefined
              : lateCount > 0
                ? `${lateCount} past its touch date`
                : "nothing is late"
          }
        />
      </div>

      {items.length === 0 ? (
        <div className="px-3">
          <Empty>
            Nothing is due and every parsed draft has a verdict. Work the extro desk for who is
            drifting toward a ceiling, or the fund desk for what is blocking the pipeline.
          </Empty>
        </div>
      ) : (
        <div
          ref={listRef}
          role="listbox"
          aria-label="Work queue"
          tabIndex={-1}
          onKeyDown={onKeyDown}
          className="rail-scroll min-h-0 flex-1 overflow-y-auto"
        >
          {items.map((item) => {
            const on = item.id === selectedId;
            const late = item.days !== null && item.days < 0;
            const meta = laneMeta(item.contact.lane);
            const blocked = item.draft !== null && !item.draft.quality.ok;
            const gated = !item.contact.canApprove;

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
                data-flag={late || gated ? "true" : "false"}
                onClick={() => onSelect(item.id)}
                onFocus={() => onSelect(item.id)}
                className="nw-row"
              >
                <div className="flex items-baseline justify-between gap-3">
                  <span className="nw-name truncate">{item.contact.name}</span>
                  <span
                    className="nw-meta shrink-0"
                    style={{ color: late ? "var(--nw-flag)" : "var(--nw-mute)" }}
                  >
                    {item.late && item.days === null ? "past ceiling" : whenLabel(item.days)}
                  </span>
                </div>

                <div className="mt-0.5 flex items-baseline justify-between gap-3">
                  <span className="nw-meta truncate" style={{ color: "var(--nw-mute)" }}>
                    {meta.label} · {item.contact.firm || item.contact.role || "no firm on file"}
                  </span>
                  <span
                    className="nw-label shrink-0"
                    style={{
                      color: gated || blocked ? "var(--nw-flag)" : "var(--nw-mute)",
                    }}
                  >
                    {gated
                      ? "gated"
                      : blocked
                        ? "unresearched"
                        : item.kind === "draft"
                          ? "verdict"
                          : "no draft"}
                  </span>
                </div>

                {item.collision && (
                  <div className="nw-label mt-1" style={{ color: "var(--nw-flag)" }}>
                    fund ask also armed — {item.collision.status}
                  </div>
                )}
              </button>
            );
          })}
        </div>
      )}
    </div>
  );
}
