"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import type { IpoItem, LiveChannel, MacroItem, NewsItem, Quote } from "@/config/markets";
import { QuotesColumn } from "./QuotesColumn";
import { NewsColumn } from "./NewsColumn";
import { TvGrid } from "./TvGrid";
import { DealsPanel } from "./DealsPanel";
import { CommentaryPanel } from "./CommentaryPanel";
import { PodcastPanel } from "./PodcastPanel";
import { AskKenny } from "./AskKenny";
import { MacroRibbon } from "./MacroRibbon";
import { CurveBreadth } from "./CurveBreadth";
import { TickerDetail } from "./TickerDetail";
import { TickerSearch } from "./TickerSearch";
import { EarningsCalendar } from "./EarningsCalendar";

/**
 * Kenny's Bloomberg Intelligence terminal. Server seeds the first paint with
 * quotes + news; this client then polls each lane on its own cadence:
 *   quotes 15s · news 60s · IPOs 5min  (commentary polls inside its own panel).
 * The four lanes are independent so a slow feed never blocks the tape.
 */
export function MarketsTerminal({
  initialQuotes,
  initialNews,
  initialDeals,
  initialTv,
  initialMacro,
}: {
  initialQuotes: Quote[];
  initialNews: NewsItem[];
  initialDeals: NewsItem[];
  initialTv: LiveChannel[];
  initialMacro: MacroItem[];
}) {
  const [quotes, setQuotes] = useState(initialQuotes);
  const [news, setNews] = useState(initialNews);
  const [deals, setDeals] = useState(initialDeals);
  const [tv, setTv] = useState<LiveChannel[]>(initialTv);
  const [ipos, setIpos] = useState<IpoItem[]>([]);
  const [pricedIpos, setPricedIpos] = useState<IpoItem[]>([]);
  const [detail, setDetail] = useState<string | null>(null);

  useEffect(() => {
    let cancelled = false;

    const pullQuotes = async () => {
      try {
        const r = await fetch("/api/markets/quotes", { cache: "no-store" });
        const d = (await r.json()) as { quotes?: Quote[] };
        if (!cancelled && d.quotes) setQuotes(d.quotes);
      } catch {
        /* keep last good */
      }
    };
    const pullNews = async () => {
      try {
        const r = await fetch("/api/markets/news", { cache: "no-store" });
        const d = (await r.json()) as { items?: NewsItem[]; deals?: NewsItem[] };
        if (!cancelled) {
          if (d.items) setNews(d.items);
          if (d.deals) setDeals(d.deals);
        }
      } catch {
        /* keep last good */
      }
    };
    const pullIpos = async () => {
      try {
        const r = await fetch("/api/markets/ipos", { cache: "no-store" });
        const d = (await r.json()) as { ipos?: IpoItem[]; priced?: IpoItem[] };
        if (!cancelled) {
          if (d.ipos) setIpos(d.ipos);
          if (d.priced) setPricedIpos(d.priced);
        }
      } catch {
        /* keep last good */
      }
    };

    const pullTv = async () => {
      try {
        const r = await fetch("/api/markets/tv", { cache: "no-store" });
        const d = (await r.json()) as { channels?: LiveChannel[] };
        if (!cancelled && d.channels) setTv(d.channels);
      } catch {
        /* keep last good */
      }
    };

    pullIpos(); // not seeded server-side — pull once on mount
    const q = window.setInterval(pullQuotes, 15_000);
    const n = window.setInterval(pullNews, 60_000);
    const i = window.setInterval(pullIpos, 5 * 60_000);
    // Re-resolve live video ids every 5min to catch stream-session rotations.
    const t = window.setInterval(pullTv, 5 * 60_000);
    return () => {
      cancelled = true;
      window.clearInterval(q);
      window.clearInterval(n);
      window.clearInterval(i);
      window.clearInterval(t);
    };
  }, []);

  return (
    <main className="flex h-screen w-screen flex-col overflow-hidden">
      <header className="flex items-center justify-between border-b px-6 py-3" style={{ borderColor: "var(--accent-edge)" }}>
        <div className="flex items-baseline gap-3">
          <h1 className="text-accent text-[16px] font-medium uppercase tracking-wide2">Markets Intelligence</h1>
          <span className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">Kenny</span>
        </div>
        <div className="flex items-baseline gap-4">
          <TickerSearch onSelect={setDetail} />
          <Link href="/interview" className="text-[12px] uppercase tracking-wide2 text-[var(--text-dim)] hover:text-accent">
            interview ›
          </Link>
          <Link href="/dash" className="text-[12px] uppercase tracking-wide2 text-[var(--text-dim)] hover:text-accent">
            dashboards ›
          </Link>
          <Link href="/" className="text-[12px] uppercase tracking-wide2 text-[var(--text-dim)] hover:text-accent">
            orb ›
          </Link>
        </div>
      </header>

      {/* Macro print board — the econ backdrop, FRED-sourced. */}
      <MacroRibbon initial={initialMacro} />

      {/* THE MAIN ATTRACTION — live TV + radio video wall, full width. */}
      <section className="flex h-[58vh] shrink-0 flex-col px-6 pt-3 pb-2">
        <h2 className="mb-2 flex items-baseline gap-2 text-[11px] uppercase tracking-wide2 text-[var(--text-faint)]">
          live tv · radio
        </h2>
        <div className="min-h-0 flex-1">
          <TvGrid channels={tv} />
        </div>
      </section>

      {/* Supporting strip — the tape, news, Kenny's read + deals. */}
      <section
        className="grid flex-1 grid-cols-1 gap-px overflow-hidden border-t lg:grid-cols-[280px_1fr_340px]"
        style={{ borderColor: "var(--accent-edge)" }}
      >
        <div className="flex flex-col gap-4 overflow-y-auto border-r px-4 py-3" style={{ borderColor: "var(--accent-edge)" }}>
          <CurveBreadth quotes={quotes} />
          <QuotesColumn quotes={quotes} onSelect={setDetail} />
        </div>

        <div className="overflow-y-auto px-4 py-3">
          <h3 className="mb-1 text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">news tape</h3>
          <NewsColumn items={news} />
        </div>

        <div className="flex flex-col gap-4 overflow-y-auto border-l px-4 py-3" style={{ borderColor: "var(--accent-edge)" }}>
          <div className="shrink-0 border-b pb-4" style={{ borderColor: "var(--accent-edge)" }}>
            <AskKenny />
          </div>
          <div className="min-h-[28%] shrink-0">
            {/* quotes passed down, not re-fetched: the header rides this
                component's existing 15s poll for zero extra requests. */}
            <CommentaryPanel quotes={quotes} />
          </div>
          <div className="min-h-[24%] shrink-0 border-t pt-4" style={{ borderColor: "var(--accent-edge)" }}>
            <PodcastPanel />
          </div>
          <EarningsCalendar onSelect={setDetail} />
          <DealsPanel deals={deals} ipos={ipos} pricedIpos={pricedIpos} />
        </div>
      </section>

      <TickerDetail symbol={detail} onClose={() => setDetail(null)} />
    </main>
  );
}
