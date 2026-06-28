import { MarketsTerminal } from "@/components/markets/MarketsTerminal";
import { getLiveTv, getMacro, getNews, getQuotes } from "@/lib/markets";

export const dynamic = "force-dynamic";

/**
 * /markets — Kenny's Bloomberg Intelligence terminal. Server-renders a first
 * snapshot of the tape + news + resolved live-TV ids + macro board (all cached
 * in the data layer), then the client polls each lane live. IPOs and Kenny's
 * commentary load client-side on mount.
 */
export default async function MarketsPage() {
  const [quotes, news, tv, macro] = await Promise.all([
    getQuotes().catch(() => []),
    getNews().catch(() => ({ items: [], deals: [] })),
    getLiveTv().catch(() => []),
    getMacro().catch(() => []),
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
