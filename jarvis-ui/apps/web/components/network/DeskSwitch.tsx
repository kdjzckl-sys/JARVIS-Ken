"use client";

import { useCallback, useRef } from "react";
import type { Desk } from "./desk";

/**
 * THE DESK SWITCH — how this board is organized.
 *
 * extro and pirate are not two halves of one list. extro runs many small clocks
 * (one per relationship, each with its own lane ceiling); pirate runs a single
 * institutional ask that is currently blocked on one missing date. Those are
 * different shapes of problem, and interleaving them in one scroll — which is
 * what this route did — means neither reads. So: two desks, and one shared NOW
 * surface for the work that is in front of Kenneth regardless of which desk it
 * came from.
 *
 * The active desk's colour is the desk's own identity, drawn from the same
 * cadence-temperature ramp the lanes already use: amber for extro, cold steel
 * for pirate, plain text for the cross-cutting NOW. Colour never means two
 * things on this board.
 *
 * The count on each desk is its load, not a notification: NOW counts what is
 * actionable today, the desks count who they hold. A desk switch that hides its
 * number makes you click to find out whether clicking was worth it.
 */

export interface DeskDef {
  id: Desk;
  label: string;
  /** What this desk is for, in one line. */
  job: string;
  count: number;
  /** Unit for the count, so "10" is never ambiguous. */
  unit: string;
  color: string;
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

  // Arrow keys move between desks, as a tablist should — Kenneth works this
  // board from the keyboard while reading a draft.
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
    <div
      role="tablist"
      aria-label="Network desk"
      onKeyDown={onKeyDown}
      className="flex items-stretch gap-6 overflow-x-auto"
    >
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
            className="group shrink-0 pb-2 text-left transition-opacity"
            style={{
              borderBottom: `2px solid ${on ? d.color : "transparent"}`,
              opacity: on ? 1 : 0.5,
            }}
          >
            <div className="flex items-baseline gap-2">
              <span
                className="text-[12px] font-medium uppercase tracking-wide2"
                style={{ color: on ? d.color : "var(--text-dim)" }}
              >
                {d.label}
              </span>
              <span
                className="text-[13px] font-semibold tabular-nums"
                style={{ color: on ? "var(--text)" : "var(--text-dim)" }}
              >
                {d.count}
              </span>
              <span className="text-[9.5px] uppercase tracking-wide2 text-[var(--text-faint)]">
                {d.unit}
              </span>
            </div>
            <div className="mt-0.5 text-[10px] whitespace-nowrap text-[var(--text-faint)]">
              {d.job}
            </div>
          </button>
        );
      })}
    </div>
  );
}
