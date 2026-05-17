"use client";

import { Panel } from "../Panel";
import { useMode } from "../ModeProvider";
import type { TodayBlock } from "@/lib/vault/types";

const STATUS_LABEL: Record<TodayBlock["status"], string> = {
  planned: "PLANNED",
  "in-progress": "OPEN",
  hit: "HIT",
  partial: "PARTIAL",
  missed: "MISSED",
  skipped: "SKIPPED",
};

const STATUS_TONE: Record<TodayBlock["status"], string> = {
  planned: "text-[color:var(--fg-faint)] border-[color:var(--line)]",
  "in-progress": "text-[color:var(--accent)] border-[color:var(--accent-edge)]",
  hit: "text-[color:var(--ok)] border-[color:var(--ok)]/40",
  partial: "text-[color:var(--warn)] border-[color:var(--warn)]/40",
  missed: "text-[color:var(--bad)] border-[color:var(--bad)]/40",
  skipped: "text-[color:var(--fg-dim)] border-[color:var(--line)]",
};

export function BlocksPanel({ blocks }: { blocks: TodayBlock[] }) {
  const { mode } = useMode();
  const decorate = mode === "theater";

  return (
    <Panel
      label="Blocks today"
      badge={blocks.length > 0 ? `${blocks.length}` : undefined}
      decorate={decorate}
    >
      {blocks.length === 0 ? (
        <div className="flex h-full flex-col justify-center">
          <p className="text-[13px] text-[color:var(--fg-muted)]">
            No cadence yet.
          </p>
          <p className="mt-1 font-mono text-[11px] text-[color:var(--fg-faint)]">
            Fill in <span className="text-[color:var(--fg)]">areas/cadence.md</span>{" "}
            so blocks have a backbone.
          </p>
        </div>
      ) : (
        <ol className="flex flex-col gap-1.5">
          {blocks.map((b) => (
            <li
              key={b.name}
              className="grid grid-cols-[auto_1fr_auto] items-baseline gap-3 rounded-sm bg-[color:var(--bg-2)] px-2.5 py-1.5"
            >
              <span className="font-mono text-[10.5px] uppercase tracking-[0.18em] text-[color:var(--fg-faint)]">
                {b.when || "—"}
              </span>
              <div className="min-w-0">
                <p className="truncate text-[12.5px] font-medium text-[color:var(--fg)]">
                  {b.name}
                </p>
                {b.outcome ? (
                  <p className="truncate text-[11px] text-[color:var(--fg-muted)]">
                    {b.outcome}
                  </p>
                ) : null}
              </div>
              <span
                className={`inline-flex items-center rounded-sm border px-1.5 py-0.5 font-mono text-[9.5px] tracking-[0.18em] ${STATUS_TONE[b.status]}`}
              >
                {STATUS_LABEL[b.status]}
              </span>
            </li>
          ))}
        </ol>
      )}
    </Panel>
  );
}
