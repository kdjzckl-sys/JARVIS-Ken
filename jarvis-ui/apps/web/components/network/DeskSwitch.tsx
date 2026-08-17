"use client";

import { useCallback, useRef } from "react";
import type { Desk } from "./desk";

/**
 * The desk switch. An underline and a number — that is the whole control.
 *
 * extro and pirate are different shapes of problem: extro runs many small clocks
 * (one per relationship, each with its own lane ceiling), pirate runs a single
 * institutional ask blocked on one missing date. Interleaving them in one scroll
 * means neither reads. So: three tabs, and NOW holds the work that is in front of
 * Kenneth regardless of which desk produced it.
 *
 * The count is load, not a notification. A tab that hides its number makes you
 * click to find out whether clicking was worth it.
 */

export interface DeskDef {
  id: Desk;
  label: string;
  count: number;
  /** Unit for the count, so a bare number is never ambiguous. */
  unit: string;
}

export function DeskSwitch({
  desks,
  active,
  onSelect,
}: {
  desks: DeskDef[];
  active: Desk;
  onSelect: (d: Desk) => void;
}) {
  const refs = useRef<Record<string, HTMLButtonElement | null>>({});

  const onKeyDown = useCallback(
    (e: React.KeyboardEvent) => {
      const i = desks.findIndex((d) => d.id === active);
      let next = -1;
      if (e.key === "ArrowRight") next = (i + 1) % desks.length;
      else if (e.key === "ArrowLeft") next = (i - 1 + desks.length) % desks.length;
      else if (e.key === "Home") next = 0;
      else if (e.key === "End") next = desks.length - 1;
      if (next < 0) return;
      e.preventDefault();
      const id = desks[next].id;
      onSelect(id);
      refs.current[id]?.focus();
    },
    [desks, active, onSelect],
  );

  return (
    <div role="tablist" aria-label="Network desk" onKeyDown={onKeyDown} className="flex gap-7">
      {desks.map((d) => {
        const on = d.id === active;
        return (
          <button
            key={d.id}
            ref={(el) => {
              refs.current[d.id] = el;
            }}
            id={`desk-tab-${d.id}`}
            role="tab"
            type="button"
            aria-selected={on}
            aria-controls={`desk-panel-${d.id}`}
            tabIndex={on ? 0 : -1}
            onClick={() => onSelect(d.id)}
            className="nw-tab flex shrink-0 items-baseline gap-2"
          >
            <span className="nw-label" style={{ color: "inherit" }}>
              {d.label}
            </span>
            <span className="nw-meta" style={{ color: "inherit" }}>
              {d.count}
            </span>
            <span className="nw-label" style={{ color: "var(--nw-mute)" }}>
              {d.unit}
            </span>
          </button>
        );
      })}
    </div>
  );
}
