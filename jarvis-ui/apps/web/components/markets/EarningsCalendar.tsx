"use client";

import { useEffect, useState } from "react";
import type { EarningsEvent } from "@/config/markets";

const WEEKDAYS = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];
const MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];

/** "2026-06-30" → "Mon Jun 30" (or "Today" / "Tomorrow"). */
function labelDate(iso: string): string {
  const [y, m, d] = iso.split("-").map(Number);
  if (!y || !m || !d) return iso;
  const dt = new Date(y, m - 1, d);
  const today = new Date();
  const t0 = new Date(today.getFullYear(), today.getMonth(), today.getDate());
  const diff = Math.round((dt.getTime() - t0.getTime()) / 86_400_000);
  if (diff === 0) return "Today";
  if (diff === 1) return "Tomorrow";
  return `${WEEKDAYS[dt.getDay()]} ${MONTHS[dt.getMonth()]} ${d}`;
}

const SESSION: Record<EarningsEvent["time"], { label: string; cls: string }> = {
  bmo: { label: "BMO", cls: "text-sky-400" },
  amc: { label: "AMC", cls: "text-amber-400" },
  "": { label: "", cls: "" },
};

/**
 * Right-rail earnings calendar — the next ~10 trading days of large-cap +
 * watchlist reports (Nasdaq, no key). Grouped by day; watchlist names are
 * starred and float to the top of their day. Clicking a row opens the ticker
 * research drawer. Self-fetching, refreshes hourly.
 */
export function EarningsCalendar({ onSelect }: { onSelect?: (symbol: string) => void }) {
  const [events, setEvents] = useState<EarningsEvent[]>([]);
  const [loaded, setLoaded] = useState(false);

  useEffect(() => {
    let cancelled = false;
    const pull = async () => {
      try {
        const r = await fetch("/api/markets/earnings", { cache: "no-store" });
        const d = (await r.json()) as { events?: EarningsEvent[] };
        if (!cancelled) {
          if (d.events) setEvents(d.events);
          setLoaded(true);
        }
      } catch {
        if (!cancelled) setLoaded(true);
      }
    };
    pull();
    const id = window.setInterval(pull, 60 * 60_000);
    return () => {
      cancelled = true;
      window.clearInterval(id);
    };
  }, []);

  // Group into [date, rows][] preserving the server's sort order.
  const groups: Array<[string, EarningsEvent[]]> = [];
  for (const e of events) {
    const last = groups[groups.length - 1];
    if (last && last[0] === e.date) last[1].push(e);
    else groups.push([e.date, [e]]);
  }

  return (
    <div>
      <h3 className="mb-1 text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">earnings · next 10 sessions</h3>
      {!events.length ? (
        <span className="text-[11px] text-[var(--text-faint)]">
          {loaded ? "no large-cap earnings scheduled" : "loading…"}
        </span>
      ) : (
        <div className="flex flex-col gap-2">
          {groups.map(([date, rows]) => (
            <div key={date}>
              <div className="sticky top-0 mb-0.5 text-[10px] uppercase tracking-wide2 text-accent">{labelDate(date)}</div>
              {rows.map((e) => {
                const s = SESSION[e.time];
                const clickable = onSelect && /^[A-Z]{1,5}$/.test(e.symbol);
                return (
                  <div
                    key={`${date}-${e.symbol}`}
                    onClick={clickable ? () => onSelect!(e.symbol) : undefined}
                    className={`flex items-baseline justify-between border-b py-1 text-[12px] ${
                      clickable ? "cursor-pointer hover:bg-white/5" : ""
                    }`}
                    style={{ borderColor: "var(--accent-edge)" }}
                    title={e.name}
                  >
                    <span className="flex min-w-0 items-baseline gap-1.5">
                      {e.watch && <span className="text-accent">★</span>}
                      <span className="text-[var(--text)]">{e.symbol}</span>
                      <span className="truncate text-[var(--text-faint)]">{e.name}</span>
                    </span>
                    <span className="flex shrink-0 items-baseline gap-2 tabular-nums">
                      {e.epsForecast && <span className="text-[10px] text-[var(--text-dim)]">est {e.epsForecast}</span>}
                      {s.label && <span className={`w-8 text-right text-[9px] ${s.cls}`}>{s.label}</span>}
                    </span>
                  </div>
                );
              })}
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
