"use client";

import { useState } from "react";
import type { NetworkSnapshot } from "@/lib/network";
import { RunHealthPanel } from "./RunHealthPanel";

/**
 * THE RUN STRIP — pinned to the bottom of the board, never scrolled away.
 *
 * "Did the lane actually run today" is ambient state, not a panel. It used to
 * sit at the bottom of a long scroll, which meant the one fact that invalidates
 * everything above it — a lane that has not run since the 29th is showing you a
 * stale board — was the fact you had to scroll furthest to find. So it lives in
 * the chrome now, at a glance-sized weight, and expands to the full artifact
 * accounting when a number looks wrong.
 *
 * Every count here is parsed from files, never taken from an agent's self-report
 * (the 2026-07-29 extro pass claimed 12 drafts against 7 real ones). A lane whose
 * parsed count disagrees with its run log shows coral in the collapsed strip too,
 * so the disagreement can't hide behind a closed disclosure.
 */
export function RunStrip({ snapshot }: { snapshot: NetworkSnapshot }) {
  const [open, setOpen] = useState(false);
  const { runs, gate, today } = snapshot;

  return (
    <div
      className="shrink-0"
      style={{ borderTop: "1px solid var(--accent-edge)", background: "var(--bg-raised)" }}
    >
      {open && (
        <div className="rail-scroll max-h-[42vh] overflow-y-auto px-6 pt-3">
          <RunHealthPanel snapshot={snapshot} />
        </div>
      )}

      <button
        type="button"
        onClick={() => setOpen((v) => !v)}
        aria-expanded={open}
        className="flex w-full flex-wrap items-center gap-x-5 gap-y-1 px-6 py-2 text-left"
      >
        <span className="text-[9.5px] uppercase tracking-wide2 text-[var(--text-faint)]">
          {open ? "▾ run health" : "▸ run health"}
        </span>

        <LaneTick
          name="extro"
          lastDate={runs.extro.lastRun?.date || runs.extro.lastEntryDate || ""}
          today={today}
          detail={`${runs.extro.parsedDrafts} drafts parsed · ${runs.extro.draftsToday} today`}
          alarm={runs.extro.mismatch}
        />
        <LaneTick
          name="pirate"
          lastDate={runs.pirate.lastRun?.date || runs.pirate.lastEntryDate || ""}
          today={today}
          detail={`${runs.pirate.draftsToday} drafts today · none countable in CRM files`}
          alarm={false}
        />

        <span className="ml-auto flex items-center gap-3">
          <span className="text-[10px] text-[var(--text-faint)]">
            people{" "}
            <span
              className="tabular-nums"
              style={{ color: gate.peopleOk ? "var(--ok)" : "var(--urgent)" }}
            >
              {gate.people}/{gate.minPeople}
            </span>
            {"  "}drafts{" "}
            <span
              className="tabular-nums"
              style={{ color: gate.draftsOk ? "var(--ok)" : "var(--urgent)" }}
            >
              {gate.draftsToday}/{gate.minDrafts}
            </span>
          </span>
          <span
            className="rounded px-2 py-0.5 text-[9.5px] uppercase tracking-wide2"
            style={{
              color: gate.pass ? "var(--ok)" : "var(--urgent)",
              border: `1px solid ${gate.pass ? "var(--ok)" : "var(--urgent)"}`,
            }}
          >
            gate {gate.pass ? "green" : "short"}
          </span>
        </span>
      </button>
    </div>
  );
}

function LaneTick({
  name,
  lastDate,
  today,
  detail,
  alarm,
}: {
  name: string;
  lastDate: string;
  today: string;
  detail: string;
  alarm: boolean;
}) {
  const ranToday = lastDate === today;
  const color = alarm ? "var(--urgent)" : ranToday ? "var(--ok)" : "var(--urgent)";
  return (
    <span className="flex items-baseline gap-1.5" title={detail}>
      <span
        className="inline-block h-1.5 w-1.5 shrink-0 translate-y-[-1px] rounded-full"
        style={{ background: color, boxShadow: `0 0 6px ${color}` }}
      />
      <span className="text-[10px] uppercase tracking-wide2 text-[var(--text-dim)]">{name}</span>
      <span className="text-[10px] tabular-nums" style={{ color }}>
        {lastDate ? (ranToday ? "ran today" : `last ${lastDate}`) : "never run"}
      </span>
      {alarm && (
        <span className="text-[9.5px]" style={{ color: "var(--urgent)" }}>
          count disagrees
        </span>
      )}
    </span>
  );
}
