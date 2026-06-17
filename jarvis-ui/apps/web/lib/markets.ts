/**
 * Markets data layer — SERVER ONLY. Imported exclusively by the /api/markets/*
 * route handlers, never by a client component, so API keys (read from
 * process.env inside these functions) never reach the browser bundle.
 *
 * Providers, in precedence order per instrument:
 *   1. FRED   — when an instrument has a `fred` series id (2Y, IG/HY OAS).
 *   2. Finnhub — US equities/ETFs, only when FINNHUB_API_KEY is set.
 *   3. Yahoo  — the no-key baseline for everything else.
 *
 * All upstream fetches are read-only GETs against fixed, config-defined URLs —
 * there is no user input on this path, so there is no injection surface. RSS
 * payloads are treated as untrusted text: titles are HTML-stripped and emitted
 * as plain strings, links are scheme-checked, and nothing is ever rendered as
 * HTML downstream.
 */

import { getWsjNewsletterNews } from "./gmailNews";
import {
  ALL_INSTRUMENTS,
  DEAL_KEYWORDS,
  DEALS_FEED,
  NEWS_FEEDS,
  QUOTE_GROUPS,
  TV_CHANNELS,
  type Instrument,
  type IpoItem,
  type LiveChannel,
  type NewsItem,
  type Quote,
} from "@/config/markets";

/** instrument key → its group title, for display banding. Built once. */
const GROUP_OF = new Map<string, string>();
for (const g of QUOTE_GROUPS) for (const it of g.items) GROUP_OF.set(it.key, g.title);

const UA =
  "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36";

/** Fetch with a hard timeout so one slow upstream can't wedge a whole tick. */
async function fetchText(url: string, ms = 6000): Promise<string | null> {
  const ctrl = new AbortController();
  const t = setTimeout(() => ctrl.abort(), ms);
  try {
    const r = await fetch(url, {
      headers: { "user-agent": UA, accept: "*/*" },
      cache: "no-store",
      signal: ctrl.signal,
    });
    if (!r.ok) return null;
    return await r.text();
  } catch {
    return null;
  } finally {
    clearTimeout(t);
  }
}

async function fetchJson<T>(url: string, ms = 6000): Promise<T | null> {
  const txt = await fetchText(url, ms);
  if (txt === null) return null;
  try {
    return JSON.parse(txt) as T;
  } catch {
    return null;
  }
}

/** Run async tasks with a bounded concurrency — polite to upstreams. */
async function mapLimit<T, R>(items: T[], limit: number, fn: (item: T) => Promise<R>): Promise<R[]> {
  const out: R[] = new Array(items.length);
  let i = 0;
  const workers = Array.from({ length: Math.min(limit, items.length) }, async () => {
    while (i < items.length) {
      const idx = i++;
      out[idx] = await fn(items[idx]);
    }
  });
  await Promise.all(workers);
  return out;
}

// ── Providers ──────────────────────────────────────────────────────────────

interface Raw {
  value: number;
  prev: number | null;
  source: Quote["source"];
}

/** Yahoo v8 chart — no key. Returns regularMarketPrice + chartPreviousClose. */
async function fromYahoo(symbol: string): Promise<Raw | null> {
  const url = `https://query1.finance.yahoo.com/v8/finance/chart/${encodeURIComponent(
    symbol,
  )}?range=1d&interval=1d`;
  const data = await fetchJson<{
    chart?: { result?: Array<{ meta?: { regularMarketPrice?: number; chartPreviousClose?: number; previousClose?: number } }> };
  }>(url);
  const meta = data?.chart?.result?.[0]?.meta;
  if (!meta || typeof meta.regularMarketPrice !== "number") return null;
  const prev = typeof meta.chartPreviousClose === "number"
    ? meta.chartPreviousClose
    : typeof meta.previousClose === "number"
      ? meta.previousClose
      : null;
  return { value: meta.regularMarketPrice, prev, source: "yahoo" };
}

/** Finnhub /quote — US equities/ETFs, real-time-ish. Requires a key. */
async function fromFinnhub(symbol: string, key: string): Promise<Raw | null> {
  const url = `https://finnhub.io/api/v1/quote?symbol=${encodeURIComponent(symbol)}&token=${key}`;
  const data = await fetchJson<{ c?: number; pc?: number }>(url);
  // c=0 with pc=0 is Finnhub's "unknown symbol" signature — treat as a miss so
  // the caller falls back to Yahoo rather than printing a fake $0.00.
  if (!data || typeof data.c !== "number" || data.c === 0) return null;
  const prev = typeof data.pc === "number" && data.pc !== 0 ? data.pc : null;
  return { value: data.c, prev, source: "finnhub" };
}

/** FRED latest observation (+ prior) for a series. Requires a key. */
async function fromFred(series: string, key: string): Promise<Raw | null> {
  const url = `https://api.stlouisfed.org/fred/series/observations?series_id=${encodeURIComponent(
    series,
  )}&api_key=${key}&file_type=json&sort_order=desc&limit=8`;
  const data = await fetchJson<{ observations?: Array<{ value?: string }> }>(url);
  const obs = data?.observations;
  if (!obs?.length) return null;
  // FRED uses "." for missing days; walk to the first two real numbers.
  const nums = obs.map((o) => Number(o.value)).filter((n) => Number.isFinite(n));
  if (!nums.length) return null;
  return { value: nums[0], prev: nums[1] ?? null, source: "fred" };
}

/** Resolve one instrument through the provider precedence chain. */
async function resolve(inst: Instrument, group: string, finnhubKey: string, fredKey: string): Promise<Quote> {
  let raw: Raw | null = null;
  if (inst.fred && fredKey) raw = await fromFred(inst.fred, fredKey);
  if (!raw && inst.finnhub && finnhubKey) raw = await fromFinnhub(inst.finnhub, finnhubKey);
  if (!raw && inst.yahoo) raw = await fromYahoo(inst.yahoo);

  const base: Quote = {
    key: inst.key,
    label: inst.label,
    group,
    kind: inst.kind,
    value: null,
    change: null,
    changePct: null,
    source: null,
  };
  if (!raw) return base;

  const change = raw.prev === null ? null : raw.value - raw.prev;
  // For yields/spreads the change is expressed in bps (1% = 100bps); for
  // price/fx we carry a percent. Spread OAS series come from FRED in percent,
  // so the value itself is converted to bps for display by the formatter.
  const changePct =
    raw.prev && (inst.kind === "price" || inst.kind === "fx") ? ((raw.value - raw.prev) / raw.prev) * 100 : null;

  return { ...base, value: raw.value, change, changePct, source: raw.source };
}

/** Resolve the whole watchlist for one tick. */
export async function getQuotes(): Promise<Quote[]> {
  const finnhubKey = process.env.FINNHUB_API_KEY ?? "";
  const fredKey = process.env.FRED_API_KEY ?? "";
  return mapLimit(ALL_INSTRUMENTS, 8, (inst) =>
    resolve(inst, GROUP_OF.get(inst.key) ?? "", finnhubKey, fredKey),
  );
}

// ── News (RSS) ───────────────────────────────────────────────────────────

function decodeEntities(s: string): string {
  return s
    .replace(/<!\[CDATA\[([\s\S]*?)\]\]>/g, "$1")
    .replace(/<[^>]+>/g, "") // strip any embedded HTML — titles render as text
    .replace(/&amp;/g, "&")
    .replace(/&lt;/g, "<")
    .replace(/&gt;/g, ">")
    .replace(/&quot;/g, '"')
    .replace(/&#0?39;|&apos;|&#x27;/g, "'")
    .replace(/&#8217;|&rsquo;/g, "’")
    .replace(/&nbsp;/g, " ")
    .replace(/&#(\d+);/g, (_, d) => String.fromCharCode(Number(d)))
    .trim();
}

function pick(block: string, tag: string): string | null {
  const m = new RegExp(`<${tag}[^>]*>([\\s\\S]*?)</${tag}>`, "i").exec(block);
  return m ? m[1] : null;
}

/** Parse an RSS 2.0 or Atom feed into NewsItems. Defensive + scheme-checked. */
function parseFeed(xml: string, source: string): NewsItem[] {
  const items: NewsItem[] = [];
  // Match RSS <item> and Atom <entry> blocks.
  const blocks = xml.match(/<(item|entry)[\s\S]*?<\/(item|entry)>/gi) ?? [];
  for (const block of blocks) {
    const rawTitle = pick(block, "title");
    if (!rawTitle) continue;
    const title = decodeEntities(rawTitle);
    if (!title) continue;

    // RSS: <link>url</link>. Atom: <link href="url"/>.
    let link = pick(block, "link")?.trim() ?? "";
    if (!link) {
      const href = /<link[^>]*href="([^"]+)"/i.exec(block);
      link = href ? href[1] : "";
    }
    link = decodeEntities(link);
    // Only surface http(s) links — drop anything else (defense in depth).
    if (!/^https?:\/\//i.test(link)) link = "";

    const dateStr = pick(block, "pubDate") ?? pick(block, "published") ?? pick(block, "updated") ?? "";
    const parsed = dateStr ? Date.parse(dateStr) : NaN;
    const ts = Number.isFinite(parsed) ? parsed : Date.now();

    items.push({ title, link, source, ts, deal: DEAL_KEYWORDS.test(title) });
  }
  return items;
}

/** Fetch + merge all news feeds, dedupe by title, sort newest first. */
export async function getNews(): Promise<{ items: NewsItem[]; deals: NewsItem[] }> {
  const feeds = [...NEWS_FEEDS, DEALS_FEED];
  const [fetched, wsjMail] = await Promise.all([
    mapLimit(feeds, 8, async (f) => {
      const xml = await fetchText(f.url);
      return xml ? parseFeed(xml, f.source) : [];
    }),
    // Personalized WSJ newsletters from Gmail — empty unless GMAIL_REFRESH_TOKEN
    // is set. Read-only; never throws (see lib/gmailNews).
    getWsjNewsletterNews().catch(() => []),
  ]);
  const all = [...fetched.flat(), ...wsjMail];

  // Dedupe on a normalized title (same story syndicated across feeds).
  const seen = new Set<string>();
  const merged: NewsItem[] = [];
  for (const it of all.sort((a, b) => b.ts - a.ts)) {
    const norm = it.title.toLowerCase().replace(/[^a-z0-9]+/g, " ").trim().slice(0, 80);
    if (seen.has(norm)) continue;
    seen.add(norm);
    merged.push(it);
  }

  const items = merged.slice(0, 50);
  const deals = merged.filter((it) => it.deal).slice(0, 12);
  return { items, deals };
}

// ── Live TV (resolve each channel's current live video id) ─────────────────

/**
 * Resolve the CURRENT live broadcast video id for each configured TV channel.
 *
 * Why: YouTube's `embed/live_stream?channel=<id>` form is deprecated and renders
 * "video unavailable". The working path is to embed the live broadcast's actual
 * video id — but that id rotates per stream session, so we resolve it live here
 * (server-side, cached) instead of hard-coding. We fetch the channel's /live
 * page with a consent cookie and pull the first videoId; presence of an
 * hlsManifestUrl confirms it's actually broadcasting (vs an old VOD).
 */
async function fetchLiveVideoId(channelId: string): Promise<string | null> {
  const ctrl = new AbortController();
  const t = setTimeout(() => ctrl.abort(), 8000);
  try {
    const r = await fetch(`https://www.youtube.com/channel/${channelId}/live`, {
      headers: { "user-agent": UA, cookie: "CONSENT=YES+1", accept: "text/html" },
      cache: "no-store",
      signal: ctrl.signal,
    });
    if (!r.ok) return null;
    const html = await r.text();
    // Only treat as live if a live manifest is present — guards against the
    // page falling back to a recent VOD when the channel is off-air.
    if (!/hlsManifestUrl/.test(html)) return null;
    const m = /"videoId":"([A-Za-z0-9_-]{11})"/.exec(html);
    return m ? m[1] : null;
  } catch {
    return null;
  } finally {
    clearTimeout(t);
  }
}

/** Resolve all configured channels to embeddable live video ids. */
export async function getLiveTv(): Promise<LiveChannel[]> {
  return mapLimit(TV_CHANNELS, 4, async (ch): Promise<LiveChannel> => {
    // kind "youtube" carries a channel id we resolve; anything else passes its
    // src through as a direct embed (none configured today, but kept honest).
    const videoId = ch.kind === "youtube" ? await fetchLiveVideoId(ch.src) : null;
    return { name: ch.name, videoId, watch: ch.watch, note: ch.note };
  });
}

// ── IPO calendar (Finnhub) ─────────────────────────────────────────────────

/** Upcoming IPOs from Finnhub for the next ~30 days. Empty without a key. */
export async function getIpos(): Promise<{ ipos: IpoItem[]; hasKey: boolean }> {
  const key = process.env.FINNHUB_API_KEY ?? "";
  if (!key) return { ipos: [], hasKey: false };

  const today = new Date();
  const to = new Date(today.getTime() + 30 * 24 * 60 * 60 * 1000);
  const fmt = (d: Date) => d.toISOString().slice(0, 10);
  const url = `https://finnhub.io/api/v1/calendar/ipo?from=${fmt(today)}&to=${fmt(to)}&token=${key}`;

  const data = await fetchJson<{
    ipoCalendar?: Array<{
      date?: string;
      symbol?: string;
      name?: string;
      exchange?: string;
      price?: string;
      numberOfShares?: number;
      status?: string;
    }>;
  }>(url);

  const rows = data?.ipoCalendar ?? [];
  const ipos: IpoItem[] = rows.slice(0, 20).map((r) => ({
    date: r.date ?? "",
    symbol: r.symbol ?? "",
    name: r.name ?? "",
    exchange: r.exchange ?? "",
    priceRange: r.price ? `$${r.price}` : "—",
    shares: r.numberOfShares ? r.numberOfShares.toLocaleString() : "—",
    status: r.status ?? "",
  }));
  // Soonest first.
  ipos.sort((a, b) => (a.date < b.date ? -1 : a.date > b.date ? 1 : 0));
  return { ipos, hasKey: true };
}
