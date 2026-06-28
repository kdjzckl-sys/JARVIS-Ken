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
 *   - Alpha Vantage (optional ALPHAVANTAGE_API_KEY) fills the UST 2Y, which Yahoo
 *     has no clean index for. Used surgically + cached 12h: AV's free tier is
 *     25 req/day, so it never touches the live 15s poll for anything else.
 *   - FRED (FRED_API_KEY) is a fallback for the 2Y and the source for the IG/HY
 *     credit-spread OAS rows (ICE BofA series — no Yahoo/AV equivalent).
 *   - Nasdaq's public IPO calendar powers the Deals panel — no key.
 * The terminal works with NO keys; AV adds the 2Y, FRED adds the OAS spreads.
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
  /** Alpha Vantage TREASURY_YIELD maturity (e.g. "2year") — preferred for the 2Y. */
  av?: string;
  /** FRED series id — fallback for the 2Y / source for credit OAS. */
  fred?: string;
}

export interface QuoteGroup {
  title: string;
  items: Instrument[];
}

/** Helper: a US equity/ETF resolvable by its ticker on Yahoo. */
const eq = (key: string, label: string): Instrument => ({
  key,
  label,
  kind: "price",
  yahoo: key,
});

/** Helper: a crypto pair on Yahoo (e.g. BTC-USD), keyed by its short symbol. */
const crypto = (key: string, label: string): Instrument => ({
  key,
  label,
  kind: "price",
  yahoo: `${key}-USD`,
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
      { key: "UST2Y", label: "UST 2Y", kind: "yield", av: "2year", fred: "DGS2" },
      { key: "UST5Y", label: "UST 5Y", kind: "yield", yahoo: "^FVX" },
      { key: "UST10Y", label: "UST 10Y", kind: "yield", yahoo: "^TNX" },
      { key: "UST30Y", label: "UST 30Y", kind: "yield", yahoo: "^TYX" },
    ],
  },
  {
    // OAS spreads (ICE BofA, FRED) + the tradeable credit ETFs.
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
    // 24/7 spot via Yahoo's crypto symbols (BTC-USD …) — no key.
    title: "Crypto",
    items: [
      crypto("BTC", "Bitcoin"),
      crypto("ETH", "Ethereum"),
      crypto("SOL", "Solana"),
      crypto("XRP", "XRP"),
      crypto("BNB", "BNB"),
      crypto("DOGE", "Dogecoin"),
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
  // WSJ — public RSS gives free headlines + links. Article bodies are paywalled;
  // clicking through opens wsj.com, where a logged-in subscription renders the
  // full piece. (There is no public API for a personalized "My WSJ" feed, so we
  // surface WSJ's section feeds and let the browser session handle the read.)
  // NOTE: the legacy feeds.a.dj.com WSJ feeds are FROZEN (stale Jan-2025 items) —
  // these point at the live content.dowjones.io host (same host as the working
  // MarketWatch feed below). If a WSJ feed ever goes stale, the recency sort +
  // 50-item cap drops it silently; re-verify the slug here.
  { source: "WSJ Markets", url: "https://feeds.content.dowjones.io/public/rss/RSSMarketsMain" },
  { source: "WSJ Business", url: "https://feeds.content.dowjones.io/public/rss/WSJcomUSBusiness" },
  { source: "WSJ World", url: "https://feeds.content.dowjones.io/public/rss/RSSWorldNews" },
  { source: "WSJ Tech", url: "https://feeds.content.dowjones.io/public/rss/RSSWSJD" },
  { source: "CNBC", url: "https://www.cnbc.com/id/100003114/device/rss/rss.html" },
  { source: "CNBC Markets", url: "https://www.cnbc.com/id/20910258/device/rss/rss.html" },
  { source: "MarketWatch", url: "https://feeds.content.dowjones.io/public/rss/mw_topstories" },
  // Recognized publishers with verified-fresh direct feeds.
  { source: "NYT Business", url: "https://rss.nytimes.com/services/xml/rss/nyt/Business.xml" },
  { source: "NYT Economy", url: "https://rss.nytimes.com/services/xml/rss/nyt/Economy.xml" },
  { source: "The Economist", url: "https://www.economist.com/finance-and-economics/rss.xml" },
  { source: "Guardian Business", url: "https://www.theguardian.com/uk/business/rss" },
  { source: "Investing.com", url: "https://www.investing.com/rss/news_25.rss" },
  { source: "Seeking Alpha", url: "https://seekingalpha.com/market_currents.xml" },
  // Marquee finance names whose own RSS is dead/empty (FT) or discontinued
  // (Reuters, Bloomberg) — surfaced via Google News site-scoped queries so the
  // brand still shows in the tape. Thin feeds are harmless: the merge dedupes
  // and the recency sort + 50-cap drops anything stale.
  { source: "Reuters", url: "https://news.google.com/rss/search?q=site:reuters.com+(markets+OR+economy+OR+stocks)&hl=en-US&gl=US&ceid=US:en" },
  { source: "Bloomberg", url: "https://news.google.com/rss/search?q=site:bloomberg.com+(markets+OR+stocks+OR+economy)&hl=en-US&gl=US&ceid=US:en" },
  { source: "Financial Times", url: "https://news.google.com/rss/search?q=site:ft.com+(markets+OR+economy)&hl=en-US&gl=US&ceid=US:en" },
];

/**
 * A dedicated M&A / deals query for the Deals strip. Headlines from here are
 * tagged "deal" and surfaced separately from the general tape.
 */
export const DEALS_FEED = {
  source: "Deals",
  url: "https://news.google.com/rss/search?q=(merger+OR+acquisition+OR+takeover+OR+buyout+OR+%22agreed+to+acquire%22+OR+%22completes+acquisition%22+OR+%22closes+acquisition%22)+when:30d&hl=en-US&gl=US&ceid=US:en",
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
  /**
   * Expected YouTube oembed author handle (e.g. "@markets") for kind=youtube.
   * The live-id resolver verifies the candidate video's oembed author matches
   * this before embedding, so a sidebar recommendation that leaks onto the
   * bot-walled /live page can never be embedded as the channel's live stream.
   */
  liveAuthor?: string;
  note?: string;
}

/**
 * Live-TV / radio boxes. YouTube channels use the `embed/live_stream?channel=`
 * form, which auto-resolves the channel's CURRENT live broadcast (no need to
 * hard-code a rotating video id). Channel ids are real and current; if a network
 * disables embedding, the box surfaces a "watch on YouTube/site" link instead.
 *
 * Lineup: Bloomberg TV, CNBC, Schwab Network — each box embeds its own channel's
 * current live broadcast. Bloomberg is free 24/7; CNBC runs an always-on 24/7
 * stream; Schwab is markets-hours. If a network swaps to a members-only/gated
 * broadcast, that box surfaces its "watch on site" link instead of a dead embed.
 */
export const TV_CHANNELS: TvChannel[] = [
  {
    name: "Bloomberg TV",
    kind: "youtube",
    src: "UCIALMKvObZNtJ6AmdCLP7Lg",
    watch: "https://www.youtube.com/@markets/live",
    liveAuthor: "@markets",
  },
  {
    // CNBC's main channel runs an always-on 24/7 live stream ("CNBC Marathon")
    // that resolves + embeds via the canonical-id path. If CNBC ever swaps to a
    // members-only/login-gated broadcast, the embed renders "video unavailable" —
    // the box then surfaces the cnbc.com/live-tv watch link as a fallback.
    name: "CNBC",
    kind: "youtube",
    src: "UCvJJ_dzjViJCoLf5uKUTwoA",
    watch: "https://www.cnbc.com/live-tv/",
    liveAuthor: "@CNBC",
  },
  {
    // id = canonical channel id, confirmed against the channel's own videos.xml
    // feed (<name>Schwab Network</name>). Free markets TV — live through the
    // trading day, so it can genuinely go off-air overnight/weekends (the
    // stale-fallback can't revive a stream that has actually ended). Swap freely:
    // any always-on YouTube finance channel's UC id works with the resolver.
    name: "Schwab Network",
    kind: "youtube",
    src: "UCqoSrYgusd8ZddtMoWhjHYA",
    watch: "https://schwabnetwork.com/watch",
    liveAuthor: "@SchwabNetwork",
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
  source: "yahoo" | "alphavantage" | "fred" | null;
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

export interface LiveChannel {
  name: string;
  /** Current live broadcast video id, or null when the channel is off-air /
   * unresolved. The client embeds by video id (the channel-live embed form is
   * deprecated and shows "video unavailable"). */
  videoId: string | null;
  /** External watch URL — fallback link when off-air or embed-blocked. */
  watch?: string;
  note?: string;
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

// ── Macro / economic dashboard (FRED) ──────────────────────────────────────

/**
 * One macro print sourced from FRED. `transform` maps to FRED's `units` param:
 *   pc1 → percent change from a year ago (YoY)
 *   chg → change from prior observation (MoM / weekly delta)
 *   lin → level, as reported
 * `scale` divides the raw value before display (e.g. initial claims arrive in
 * persons; scale 1000 shows them in thousands). `good` says which direction is
 * risk-on for coloring the trend arrow ("up" green when rising, "down" green
 * when falling, undefined = neutral grey).
 */
export interface MacroSeries {
  key: string;
  label: string;
  fred: string;
  transform: "pc1" | "chg" | "lin";
  unit: string;
  decimals: number;
  hint?: string;
  scale?: number;
  good?: "up" | "down";
}

/** What an S&T desk actually watches — all free via FRED. */
export const MACRO_SERIES: MacroSeries[] = [
  { key: "CPI", label: "CPI", fred: "CPIAUCSL", transform: "pc1", unit: "%", decimals: 1, hint: "YoY", good: "down" },
  { key: "COREPCE", label: "Core PCE", fred: "PCEPILFE", transform: "pc1", unit: "%", decimals: 1, hint: "YoY", good: "down" },
  { key: "UNRATE", label: "Unemploy", fred: "UNRATE", transform: "lin", unit: "%", decimals: 1, hint: "rate", good: "down" },
  { key: "NFP", label: "Payrolls", fred: "PAYEMS", transform: "chg", unit: "k", decimals: 0, hint: "MoM Δ", good: "up" },
  { key: "GDP", label: "Real GDP", fred: "A191RL1Q225SBEA", transform: "lin", unit: "%", decimals: 1, hint: "QoQ ann", good: "up" },
  { key: "FEDFUNDS", label: "Fed Funds", fred: "DFEDTARU", transform: "lin", unit: "%", decimals: 2, hint: "target hi" },
  { key: "CLAIMS", label: "Init Claims", fred: "ICSA", transform: "lin", unit: "k", decimals: 0, hint: "weekly", scale: 1000, good: "down" },
  { key: "RETAIL", label: "Retail Sales", fred: "RSAFS", transform: "pc1", unit: "%", decimals: 1, hint: "YoY", good: "up" },
  { key: "REAL10Y", label: "10Y Real", fred: "DFII10", transform: "lin", unit: "%", decimals: 2, hint: "TIPS" },
];

export interface MacroItem {
  key: string;
  label: string;
  hint?: string;
  /** Latest value, already scaled for display. null when unresolved / no key. */
  value: number | null;
  /** Prior observation, for the trend arrow. */
  prior: number | null;
  unit: string;
  decimals: number;
  good?: "up" | "down";
  /** Observation date (YYYY-MM-DD) of the latest value. */
  date: string;
}

// ── Yield curve ────────────────────────────────────────────────────────────

/**
 * The UST tenors plotted on the curve, with their x-axis position in years.
 * Values are read from the live `quotes` set (no extra fetch) by instrument key.
 */
export const CURVE_POINTS: { key: string; label: string; years: number }[] = [
  { key: "UST3M", label: "3M", years: 0.25 },
  { key: "UST2Y", label: "2Y", years: 2 },
  { key: "UST5Y", label: "5Y", years: 5 },
  { key: "UST10Y", label: "10Y", years: 10 },
  { key: "UST30Y", label: "30Y", years: 30 },
];

// ── Equity fundamentals + earnings (Yahoo quoteSummary) ────────────────────

export interface EarningsRow {
  /** Fiscal quarter end (e.g. "2026-03-31"). */
  quarter: string;
  epsActual: number | null;
  epsEstimate: number | null;
  /** Surprise %, signed. null when either side is missing. */
  surprisePct: number | null;
}

/** One scheduled earnings report on the forward calendar (Nasdaq, no key). */
export interface EarningsEvent {
  /** Report date, YYYY-MM-DD. */
  date: string;
  symbol: string;
  name: string;
  /** Session: before the open / after the close / unspecified. */
  time: "bmo" | "amc" | "";
  /** Consensus EPS forecast as a display string (e.g. "$3.28"), or null. */
  epsForecast: string | null;
  marketCap: number | null;
  /** True when the ticker is on the terminal's watchlist. */
  watch: boolean;
}

export interface Fundamentals {
  symbol: string;
  name: string | null;
  price: number | null;
  changePct: number | null;
  marketCap: number | null;
  trailingPE: number | null;
  forwardPE: number | null;
  dividendYield: number | null;
  beta: number | null;
  eps: number | null;
  profitMargin: number | null;
  revenue: number | null;
  revenueGrowth: number | null;
  grossMargin: number | null;
  fiftyTwoWeekLow: number | null;
  fiftyTwoWeekHigh: number | null;
  targetMeanPrice: number | null;
  recommendationKey: string | null;
  nextEarningsDate: string | null;
  earningsHistory: EarningsRow[];
  /** Set when the quote service couldn't be reached / symbol not found. */
  error?: string;
}
