"use client";

import { useEffect, useState } from "react";
import type { MacroItem } from "@/config/markets";

/**
 * Thin econ-print ribbon under the header — the macro backdrop an S&T desk
 * reads first: CPI, Core PCE, payrolls, claims, GDP, Fed Funds, real yields.
 * FRED-sourced (see lib/markets.getMacro); polls every 10min. When no FRED key
 * is set every value is null and the ribbon shows a single quiet hint instead
 * of empty cells.
 */
export function MacroRibbon({ initial }: { initial: MacroItem[] }) {
  const [macro, setMacro] = useState<MacroItem[]>(initial);

  // EMPTY AND BLANK ARE DIFFERENT FAILURES, AND ONLY ONE USED TO RECOVER.
  // `getMacro()` has two ways to come back without numbers: it throws and
  // app/markets/page.tsx catches it to `[]` (length 0), or it returns
  // `blank()` — one cell per configured series, every `value` null — which is
  // what a server render with no FRED key in env produces. The mount-time
  // refetch was gated on `initial.length === 0`, so it fired for the first and
  // never for the second: a blank payload is nine items long. The board then
  // sat on "set FRED_API_KEY to light up the macro board" for a full 10-minute
  // interval tick even when the key was present and /api/markets/macro was
  // answering with live prints — which is exactly what "why is there no macro
  // data" looks like from the outside.
  //
  // Gate on whether the payload carries a usable VALUE, not on how many cells
  // it has. Both failures now refetch immediately.
  const initialHasData = initial.some((m) => m.value !== null);

  useEffect(() => {
    let cancelled = false;
    const pull = async () => {
      try {
        const r = await fetch("/api/markets/macro", { cache: "no-store" });
        const d = (await r.json()) as { macro?: MacroItem[] };
        if (!cancelled && d.macro) setMacro(d.macro);
      } catch {
        /* keep last good */
      }
    };
    if (!initialHasData) pull();
    const id = window.setInterval(pull, 10 * 60_000);
    return () => {
      cancelled = true;
      window.clearInterval(id);
    };
  }, [initialHasData]);

  const hasData = macro.some((m) => m.value !== null);

  return (
    <div
      className="flex items-stretch gap-0 overflow-x-auto border-b px-6 py-1.5"
      style={{ borderColor: "var(--accent-edge)" }}
    >
      <span className="mr-3 shrink-0 self-center text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">
        macro
      </span>
      {!hasData ? (
        <span className="self-center text-[11px] text-[var(--text-faint)]">
          set FRED_API_KEY to light up the macro board
        </span>
      ) : (
        macro.map((m) => <MacroCell key={m.key} m={m} />)
      )}
    </div>
  );
}

function MacroCell({ m }: { m: MacroItem }) {
  const val = m.value === null ? "—" : `${m.value.toFixed(m.decimals)}${m.unit}`;

  // Trend vs the prior observation, colored by which direction is risk-on.
  let arrow = "·";
  let tone = "text-[var(--text-faint)]";
  if (m.value !== null && m.prior !== null && m.value !== m.prior) {
    const rising = m.value > m.prior;
    arrow = rising ? "▲" : "▼";
    if (m.good) {
      const goodMove = (m.good === "up") === rising;
      tone = goodMove ? "text-emerald-400" : "text-red-400";
    } else {
      tone = "text-[var(--text-dim)]";
    }
  }

  return (
    <div
      className="flex shrink-0 flex-col border-l px-3 leading-tight"
      style={{ borderColor: "var(--accent-edge)" }}
      title={m.date ? `${m.label} · ${m.hint ?? ""} · as of ${m.date}` : m.label}
    >
      <span className="text-[9px] uppercase tracking-wide2 text-[var(--text-faint)]">{m.label}</span>
      <span className="flex items-baseline gap-1 tabular-nums">
        <span className="text-[12px] text-[var(--text)]">{val}</span>
        <span className={`text-[9px] ${tone}`}>{arrow}</span>
      </span>
    </div>
  );
}
