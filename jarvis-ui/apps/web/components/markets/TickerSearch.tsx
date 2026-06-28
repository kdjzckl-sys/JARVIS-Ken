"use client";

import { useState } from "react";

/**
 * Header ticker lookup — type any symbol, hit enter, open its research card.
 * Extends the click-a-watchlist-row path to the whole market, so Kenny's desk
 * isn't limited to the configured tape.
 */
export function TickerSearch({ onSelect }: { onSelect: (symbol: string) => void }) {
  const [value, setValue] = useState("");

  const submit = () => {
    const sym = value.toUpperCase().replace(/[^A-Z0-9.\-]/g, "").slice(0, 12);
    if (sym) onSelect(sym);
    setValue("");
  };

  return (
    <input
      value={value}
      onChange={(e) => setValue(e.target.value)}
      onKeyDown={(e) => {
        if (e.key === "Enter") submit();
      }}
      placeholder="lookup ticker…"
      spellCheck={false}
      autoComplete="off"
      className="w-32 border-b bg-transparent px-1 py-0.5 text-[12px] uppercase tracking-wide2 text-[var(--text)] placeholder:normal-case placeholder:tracking-normal placeholder:text-[var(--text-faint)] focus:outline-none"
      style={{ borderColor: "var(--accent-edge)" }}
    />
  );
}
