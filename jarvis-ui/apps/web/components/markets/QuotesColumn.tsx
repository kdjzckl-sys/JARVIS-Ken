"use client";

import { QUOTE_GROUPS, type Quote } from "@/config/markets";
import { display, TONE_CLASS } from "./format";

/**
 * Left rail — the live tape. Renders the watchlist banded by config group, in
 * config order. Each row: label · value · change, colored by move direction.
 */
export function QuotesColumn({ quotes }: { quotes: Quote[] }) {
  const byKey = new Map(quotes.map((q) => [q.key, q]));

  return (
    <div className="flex flex-col gap-4">
      {QUOTE_GROUPS.map((g) => (
        <div key={g.title}>
          <h3 className="mb-1 text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">{g.title}</h3>
          <div className="flex flex-col">
            {g.items.map((inst) => {
              const q = byKey.get(inst.key);
              const d = q ? display(q) : { value: "—", change: "", tone: "flat" as const };
              return (
                <div
                  key={inst.key}
                  className="flex items-baseline justify-between border-b py-1 text-[12px]"
                  style={{ borderColor: "var(--accent-edge)" }}
                >
                  <span className="truncate pr-2 text-[var(--text-dim)]">{inst.label}</span>
                  <span className="flex shrink-0 items-baseline gap-2 tabular-nums">
                    <span className="text-[var(--text)]">{d.value}</span>
                    <span className={`w-28 text-right ${TONE_CLASS[d.tone]}`}>{d.change || "·"}</span>
                  </span>
                </div>
              );
            })}
          </div>
        </div>
      ))}
    </div>
  );
}
