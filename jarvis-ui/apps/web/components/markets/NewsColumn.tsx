"use client";

import type { NewsItem } from "@/config/markets";
import { ago } from "./format";

/**
 * Center column — the merged news tape. Titles are plain strings (HTML stripped
 * server-side); links open in a new tab with noopener. Deal/IPO headlines carry
 * a small tag so they read at a glance.
 */
export function NewsColumn({ items }: { items: NewsItem[] }) {
  if (!items.length) {
    return <div className="text-[12px] text-[var(--text-faint)]">no headlines yet — feeds loading…</div>;
  }
  return (
    <div className="flex flex-col">
      {items.map((it, i) => {
        const Row = (
          <div className="flex items-baseline gap-2 py-1.5">
            <span className="w-12 shrink-0 text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">
              {ago(it.ts)}
            </span>
            <span className="flex-1 text-[13px] leading-snug text-[var(--text)]">
              {it.deal ? (
                <span className="mr-1 rounded bg-amber-500/15 px-1 text-[9px] uppercase tracking-wide2 text-amber-300">
                  deal
                </span>
              ) : null}
              {it.title}
            </span>
            <span className="w-20 shrink-0 text-right text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">
              {it.source}
            </span>
          </div>
        );
        return (
          <div
            key={`${it.source}-${i}-${it.ts}`}
            className="border-b"
            style={{ borderColor: "var(--accent-edge)" }}
          >
            {it.link ? (
              <a href={it.link} target="_blank" rel="noopener noreferrer" className="block hover:text-accent">
                {Row}
              </a>
            ) : (
              Row
            )}
          </div>
        );
      })}
    </div>
  );
}
