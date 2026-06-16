"use client";

import type { IpoItem, NewsItem } from "@/config/markets";
import { ago } from "./format";

/**
 * Right-rail bottom panel — M&A headlines (from the deals-filtered tape) and the
 * upcoming IPO calendar (Finnhub). IPOs only populate with a FINNHUB_API_KEY; we
 * say so explicitly rather than show a blank list.
 */
export function DealsPanel({ deals, ipos, hasKey }: { deals: NewsItem[]; ipos: IpoItem[]; hasKey: boolean }) {
  return (
    <div className="flex flex-col gap-4">
      <div>
        <h3 className="mb-1 text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">M&amp;A / deals</h3>
        {deals.length ? (
          <div className="flex flex-col">
            {deals.map((it, i) => (
              <a
                key={`${it.ts}-${i}`}
                href={it.link || undefined}
                target="_blank"
                rel="noopener noreferrer"
                className="flex items-baseline gap-2 border-b py-1 hover:text-accent"
                style={{ borderColor: "var(--accent-edge)" }}
              >
                <span className="w-10 shrink-0 text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">
                  {ago(it.ts)}
                </span>
                <span className="flex-1 text-[12px] leading-snug text-[var(--text)]">{it.title}</span>
              </a>
            ))}
          </div>
        ) : (
          <span className="text-[11px] text-[var(--text-faint)]">no deal headlines in the last 48h</span>
        )}
      </div>

      <div>
        <h3 className="mb-1 text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">upcoming IPOs</h3>
        {!hasKey ? (
          <span className="text-[11px] text-[var(--text-faint)]">
            set <code className="rounded bg-white/5 px-1">FINNHUB_API_KEY</code> to load the IPO calendar
          </span>
        ) : ipos.length ? (
          <div className="flex flex-col">
            {ipos.map((ipo, i) => (
              <div
                key={`${ipo.symbol}-${ipo.date}-${i}`}
                className="flex items-baseline justify-between border-b py-1 text-[12px]"
                style={{ borderColor: "var(--accent-edge)" }}
              >
                <span className="flex-1 truncate pr-2">
                  <span className="text-accent">{ipo.symbol || "—"}</span>
                  <span className="ml-2 text-[var(--text-dim)]">{ipo.name}</span>
                </span>
                <span className="shrink-0 text-right text-[10px] text-[var(--text-faint)]">
                  {ipo.date} · {ipo.priceRange}
                </span>
              </div>
            ))}
          </div>
        ) : (
          <span className="text-[11px] text-[var(--text-faint)]">no IPOs scheduled in the next 30 days</span>
        )}
      </div>
    </div>
  );
}
