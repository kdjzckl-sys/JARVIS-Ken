"use client";

import { Panel } from "../Panel";
import { useMode } from "../ModeProvider";
import type { DriftSignals } from "@/lib/vault/types";

export function DriftPanel({ drift }: { drift: DriftSignals }) {
  const { mode } = useMode();
  const decorate = mode === "theater";

  const signals = [
    {
      label: "Days w/o compass work",
      value: drift.daysWithoutCompassWork,
      max: drift.windowDays || 1,
    },
    {
      label: "Intent / output gaps",
      value: drift.intentOutputDivergence,
      // not bounded by window — show against a small scale
      max: Math.max(drift.intentOutputDivergence + 2, 5),
    },
    {
      label: "Non-negotiable violations",
      value: drift.nonNegotiableViolations,
      max: drift.windowDays || 1,
    },
  ];

  return (
    <Panel
      label="Drift watch"
      badge={drift.windowDays ? `${drift.windowDays}d` : undefined}
      meta={
        drift.windowDays === 0 ? "no daily notes yet" : "honest mirror"
      }
      decorate={decorate}
      bodyClassName="!py-2.5"
    >
      <div className="grid grid-cols-1 gap-3 md:grid-cols-3">
        {signals.map((s) => {
          const ratio = Math.min(1, s.value / s.max);
          const tone =
            s.value === 0
              ? "bg-[color:var(--fg-dim)]"
              : ratio > 0.66
                ? "bg-[color:var(--bad)]"
                : ratio > 0.33
                  ? "bg-[color:var(--warn)]"
                  : "bg-[color:var(--ok)]";
          return (
            <div key={s.label} className="flex items-center gap-3">
              <div className="flex-1">
                <p className="font-mono text-[10.5px] uppercase tracking-[0.18em] text-[color:var(--fg-faint)]">
                  {s.label}
                </p>
                <div className="mt-1 h-[3px] w-full overflow-hidden rounded-full bg-[color:var(--bg-3)]">
                  <div
                    className={`h-full transition-all ${tone}`}
                    style={{ width: `${ratio * 100}%` }}
                  />
                </div>
              </div>
              <span className="font-mono text-[16px] font-semibold tabular-nums text-[color:var(--fg)]">
                {s.value}
              </span>
            </div>
          );
        })}
      </div>
    </Panel>
  );
}
