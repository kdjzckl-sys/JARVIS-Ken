"use client";

import type { IpoItem, NewsItem } from "@/config/markets";
import { ago } from "./format";

/** One IPO row — ticker + name on the left, date + price on the right. */
function IpoRow({ ipo, i }: { ipo: IpoItem; i: number }) {
  return (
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
  );
}

/**
 * Right-rail bottom panel — M&A headlines from the last ~30 days (deals-filtered
 * tape), the upcoming IPO calendar, and IPOs priced in the last 30 days (Nasdaq
 * public API, no key).
 */
export function DealsPanel({
  deals,
  ipos,
  pricedIpos,
}: {
  deals: NewsItem[];
  ipos: IpoItem[];
  pricedIpos: IpoItem[];
}) {
  return (
    <div className="flex flex-col gap-4">
      <div>
        <h3 className="mb-1 text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">M&amp;A / deals · 30d</h3>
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
          <span className="text-[11px] text-[var(--text-faint)]">no deal headlines in the last 30 days</span>
        )}
      </div>

      <div>
        <h3 className="mb-1 text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">upcoming IPOs</h3>
        {ipos.length ? (
          <div className="flex flex-col">
            {ipos.map((ipo, i) => (
              <IpoRow key={`${ipo.symbol}-${ipo.date}-${i}`} ipo={ipo} i={i} />
            ))}
          </div>
        ) : (
          <span className="text-[11px] text-[var(--text-faint)]">no IPOs scheduled in the next 30 days</span>
        )}
      </div>

      <div>
        <h3 className="mb-1 text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">priced IPOs · 30d</h3>
        {pricedIpos.length ? (
          <div className="flex flex-col">
            {pricedIpos.map((ipo, i) => (
              <IpoRow key={`${ipo.symbol}-${ipo.date}-${i}`} ipo={ipo} i={i} />
            ))}
          </div>
        ) : (
          <span className="text-[11px] text-[var(--text-faint)]">no IPOs priced in the last 30 days</span>
        )}
      </div>
    </div>
  );
}
