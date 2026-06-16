/**
 * Markets terminal config — Kenny's Bloomberg Intelligence cockpit.
 *
 * Single source of truth for the watchlist, news feeds, and live-TV channels.
 * Plain data only (no fs, no secrets) so it is safe to import from both the
 * server data layer (`lib/markets.ts`) and client components.
 *
 * Provider model (see lib/markets.ts):
 *   - Yahoo v8 chart endpoint is the no-key baseline — covers indices, metals,
 *     energy, FX, the Treasury-yield indices, credit ETFs, and every equity.
 *   - Finnhub (optional FINNHUB_API_KEY) overrides US single-stock quotes with
 *     fresher prints and powers the IPO calendar.
 *   - FRED (optional FRED_API_KEY) supplies the things Yahoo can't: the 2Y
 *     point and IG/HY credit spreads (OAS). Without it those rows read "—".
 * The terminal is fully functional on Yahoo alone; keys are upgrades.
 */

/** How a value is formatted + how its change is expressed. */
export type Kind =
  | "price" // equities, ETFs, indices, futures — 2dp, change in pts + %
  | "yield" // Treasury yields — %, change in bps
  | "fx" // currency pairs — 4dp, change in %
  | "spread"; // credit OAS — bps, change in bps

export interface Instrument {
  /** Stable key (used as React key + cache key). */
  key: string;
  /** Display label, e.g. "S&P 500", "10Y", "EUR/USD". */
  label: string;
  kind: Kind;
  /** Yahoo v8 chart symbol (the no-key baseline source). */
  yahoo?: string;
  /** Finnhub /quote symbol — US equities/ETFs only. Overrides Yahoo when keyed. */
  finnhub?: string;
  /** FRED series id — used when there is no Yahoo symbol (2Y, credit spreads). */
  fred?: string;
}

export interface QuoteGroup {
  title: string;
  items: Instrument[];
}

/** Helper: a US equity/ETF resolvable by both Yahoo and Finnhub off one ticker. */
const eq = (key: string, label: string): Instrument => ({
  key,
  label,
  kind: "price",
  yahoo: key,
  finnhub: key,
});

/**
 * The watchlist, in display order. Each group renders as a labelled block in
 * the left market column.
 */
export const QUOTE_GROUPS: QuoteGroup[] = [
  {
    title: "Indices",
    items: [
      { key: "SPX", label: "S&P 500", kind: "price", yahoo: "^GSPC" },
      { key: "NDX", label: "Nasdaq Comp", kind: "price", yahoo: "^IXIC" },
      { key: "DJI", label: "Dow Jones", kind: "price", yahoo: "^DJI" },
      { key: "RUT", label: "Russell 2000", kind: "price", yahoo: "^RUT" },
      { key: "VIX", label: "VIX", kind: "price", yahoo: "^VIX" },
    ],
  },
  {
    title: "Rates",
    items: [
      { key: "UST3M", label: "UST 3M", kind: "yield", yahoo: "^IRX" },
      { key: "UST2Y", label: "UST 2Y", kind: "yield", fred: "DGS2" },
      { key: "UST5Y", label: "UST 5Y", kind: "yield", yahoo: "^FVX" },
      { key: "UST10Y", label: "UST 10Y", kind: "yield", yahoo: "^TNX" },
      { key: "UST30Y", label: "UST 30Y", kind: "yield", yahoo: "^TYX" },
    ],
  },
  {
    title: "Credit",
    items: [
      { key: "IG_OAS", label: "IG OAS", kind: "spread", fred: "BAMLC0A0CM" },
      { key: "HY_OAS", label: "HY OAS", kind: "spread", fred: "BAMLH0A0HYM2" },
      eq("LQD", "LQD · IG"),
      eq("HYG", "HYG · HY"),
      eq("JNK", "JNK · HY"),
      eq("TLT", "TLT · 20Y+"),
      eq("AGG", "AGG · Agg"),
    ],
  },
  {
    title: "FX",
    items: [
      { key: "DXY", label: "DXY", kind: "price", yahoo: "DX-Y.NYB" },
      { key: "EURUSD", label: "EUR/USD", kind: "fx", yahoo: "EURUSD=X" },
      { key: "USDJPY", label: "USD/JPY", kind: "fx", yahoo: "JPY=X" },
      { key: "GBPUSD", label: "GBP/USD", kind: "fx", yahoo: "GBPUSD=X" },
      { key: "USDCHF", label: "USD/CHF", kind: "fx", yahoo: "CHF=X" },
      { key: "USDCAD", label: "USD/CAD", kind: "fx", yahoo: "CAD=X" },
      { key: "AUDUSD", label: "AUD/USD", kind: "fx", yahoo: "AUDUSD=X" },
      { key: "NZDUSD", label: "NZD/USD", kind: "fx", yahoo: "NZDUSD=X" },
    ],
  },
  {
    title: "Metals",
    items: [
      { key: "GOLD", label: "Gold", kind: "price", yahoo: "GC=F" },
      { key: "SILVER", label: "Silver", kind: "price", yahoo: "SI=F" },
      { key: "COPPER", label: "Copper", kind: "price", yahoo: "HG=F" },
      { key: "PLAT", label: "Platinum", kind: "price", yahoo: "PL=F" },
    ],
  },
  {
    title: "Energy",
    items: [
      { key: "WTI", label: "WTI Crude", kind: "price", yahoo: "CL=F" },
      { key: "BRENT", label: "Brent", kind: "price", yahoo: "BZ=F" },
      { key: "NATGAS", label: "Nat Gas", kind: "price", yahoo: "NG=F" },
    ],
  },
  {
    title: "Watchlist",
    items: [eq("GEV", "GE Vernova"), eq("BLK", "BlackRock"), eq("MRK", "Merck"), eq("LLY", "Eli Lilly")],
  },
  {
    // The picks-and-shovels of the AI capex wave: power, silicon, interconnect,
    // the physical data center. Extends the GEV thesis.
    title: "AI Infrastructure",
    items: [
      eq("VST", "Vistra"),
      eq("CEG", "Constellation"),
      eq("TLN", "Talen"),
      eq("ETN", "Eaton"),
      eq("PWR", "Quanta"),
      eq("NVDA", "Nvidia"),
      eq("AVGO", "Broadcom"),
      eq("AMD", "AMD"),
      eq("TSM", "TSMC"),
      eq("MU", "Micron"),
      eq("ANET", "Arista"),
      eq("VRT", "Vertiv"),
      eq("CRDO", "Credo"),
      eq("COHR", "Coherent"),
      eq("DLR", "Digital Realty"),
      eq("EQIX", "Equinix"),
      eq("MSFT", "Microsoft"),
      eq("GOOGL", "Alphabet"),
      eq("AMZN", "Amazon"),
      eq("META", "Meta"),
    ],
  },
];

/** Flattened instrument list — what the quotes route iterates. */
export const ALL_INSTRUMENTS: Instrument[] = QUOTE_GROUPS.flatMap((g) => g.items);

/**
 * News RSS feeds. Server-fetched, parsed, merged, deduped, sorted newest-first.
 * Any feed that fails or returns junk is silently dropped — add/remove freely.
 * (CNBC + Google News confirmed live; publisher feeds rotate, so the merge is
 * resilient by design.)
 */
export const NEWS_FEEDS: { source: string; url: string }[] = [
  { source: "CNBC", url: "https://www.cnbc.com/id/100003114/device/rss/rss.html" },
  { source: "CNBC Markets", url: "https://www.cnbc.com/id/20910258/device/rss/rss.html" },
  { source: "CNBC Economy", url: "https://www.cnbc.com/id/20910258/device/rss/rss.html" },
  {
    source: "Google News",
    url: "https://news.google.com/rss/search?q=stock+market+OR+treasury+OR+fed+when:1d&hl=en-US&gl=US&ceid=US:en",
  },
  { source: "Yahoo Finance", url: "https://finance.yahoo.com/news/rssindex" },
  { source: "MarketWatch", url: "https://feeds.content.dowjones.io/public/rss/mw_topstories" },
];

/**
 * A dedicated M&A / deals query for the Deals strip. Headlines from here are
 * tagged "deal" and surfaced separately from the general tape.
 */
export const DEALS_FEED = {
  source: "Deals",
  url: "https://news.google.com/rss/search?q=(merger+OR+acquisition+OR+takeover+OR+buyout+OR+%22agreed+to+acquire%22)+when:2d&hl=en-US&gl=US&ceid=US:en",
};

/** Keyword filter used to flag deal/IPO items inside the general tape too. */
export const DEAL_KEYWORDS = /\b(merger|acqui|takeover|buyout|to acquire|ipo|public offering|spin-?off|stake)\b/i;

export interface TvChannel {
  name: string;
  /** youtube = embedded live channel; iframe = external embed (e.g. TuneIn radio). */
  kind: "youtube" | "iframe";
  /** YouTube channel id (kind=youtube) or full embed URL (kind=iframe). */
  src: string;
  /** External watch URL — shown as a fallback link if the embed is blocked. */
  watch?: string;
  note?: string;
}

/**
 * Live-TV / radio boxes. YouTube channels use the `embed/live_stream?channel=`
 * form, which auto-resolves the channel's CURRENT live broadcast (no need to
 * hard-code a rotating video id). Channel ids are real and current; if a network
 * disables embedding, the box surfaces a "watch on YouTube/site" link instead.
 *
 * CNBC's main TV feed is frequently members-only / geo-gated on YouTube — its
 * box is best-effort with a link-out to cnbc.com/live-tv. Bloomberg TV and
 * Yahoo Finance run free 24/7 live streams that embed reliably.
 */
export const TV_CHANNELS: TvChannel[] = [
  {
    name: "Bloomberg TV",
    kind: "youtube",
    src: "UCIALMKvObZNtJ6AmdCLP7Lg",
    watch: "https://www.youtube.com/@markets/live",
  },
  {
    name: "Yahoo Finance",
    kind: "youtube",
    src: "UCEAZeUIeJs0IjQiqTCdVSIg",
    watch: "https://finance.yahoo.com/live/",
  },
  {
    name: "CNBC",
    kind: "youtube",
    src: "UCvJJ_dzjViJCoLf5uKUTwoA",
    watch: "https://www.cnbc.com/live-tv/",
    note: "CNBC live is often members-only on YouTube — use the watch link if the box is blank.",
  },
  {
    name: "Bloomberg Radio",
    kind: "iframe",
    src: "https://tunein.com/embed/player/s47900/",
    watch: "https://www.bloomberg.com/audio",
  },
];

// ── Shared client/server data shapes ──────────────────────────────────────

export interface Quote {
  key: string;
  label: string;
  group: string;
  kind: Kind;
  /** Last value (price / yield% / fx / spread-bps). null when unresolved. */
  value: number | null;
  /** Absolute change vs prior close, in the value's native unit. */
  change: number | null;
  /** Percent change (for price/fx). null for yields/spreads where bps is used. */
  changePct: number | null;
  /** Where the value came from this tick. */
  source: "yahoo" | "finnhub" | "fred" | null;
}

export interface NewsItem {
  title: string;
  link: string;
  source: string;
  /** Epoch ms for sorting. */
  ts: number;
  /** Whether the headline matched the deal/IPO keyword filter. */
  deal: boolean;
}

export interface IpoItem {
  date: string;
  symbol: string;
  name: string;
  exchange: string;
  priceRange: string;
  shares: string;
  status: string;
}
