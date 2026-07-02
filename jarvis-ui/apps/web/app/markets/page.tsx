import { MarketsTerminal } from "@/components/markets/MarketsTerminal";
import { getLiveTv, getMacro, getNews, getQuotes } from "@/lib/markets";
import { swr } from "@/lib/cache";

export const dynamic = "force-dynamic";

/**
 * /markets — Kenny's Bloomberg Intelligence terminal. Server-renders a first
 * snapshot of the tape + news + resolved live-TV ids + macro board (all cached
 * in the data layer), then the client polls each lane live. IPOs and Kenny's
 * commentary load client-side on mount.
 */
export default async function MarketsPage() {
  // stale-while-revalidate per lane: only the first ever load waits on the
  // (6-8s) upstreams; every later paint serves the cached snapshot instantly
  // and refreshes in the background. TTLs mirror the client poll cadence.
  const [quotes, news, tv, macro] = await Promise.all([
    swr("mkt:quotes", 15_000, getQuotes).catch(() => []),
    swr("mkt:news", 60_000, getNews).catch(() => ({ items: [], deals: [] })),
    swr("mkt:tv", 300_000, getLiveTv).catch(() => []),
    swr("mkt:macro", 60_000, getMacro).catch(() => []),
  ]);

  return (
    <MarketsTerminal
      initialQuotes={quotes}
      initialNews={news.items}
      initialDeals={news.deals}
      initialTv={tv}
      initialMacro={macro}
    />
  );
}
