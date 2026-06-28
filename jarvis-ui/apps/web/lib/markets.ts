/**
 * Markets data layer — SERVER ONLY. Imported exclusively by the /api/markets/*
 * route handlers, never by a client component, so API keys (read from
 * process.env inside these functions) never reach the browser bundle.
 *
 * Providers, in precedence order per instrument:
 *   1. Alpha Vantage — the UST 2Y (instrument has an `av` maturity), if keyed.
 *   2. FRED          — 2Y fallback + IG/HY credit-spread OAS (`fred` series), if keyed.
 *   3. Yahoo         — the no-key baseline for everything else.
 *
 * All upstream fetches are read-only GETs against fixed, config-defined URLs —
 * there is no user input on this path, so there is no injection surface. RSS
 * payloads are treated as untrusted text: titles are HTML-stripped and emitted
 * as plain strings, links are scheme-checked, and nothing is ever rendered as
 * HTML downstream.
 */

import { readFileSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { getWsjNewsletterNews } from "./gmailNews";
import {
  ALL_INSTRUMENTS,
  DEAL_KEYWORDS,
  DEALS_FEED,
  MACRO_SERIES,
  NEWS_FEEDS,
  QUOTE_GROUPS,
  TV_CHANNELS,
  type EarningsEvent,
  type EarningsRow,
  type Fundamentals,
  type Instrument,
  type IpoItem,
  type LiveChannel,
  type MacroItem,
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

/**
 * Alpha Vantage TREASURY_YIELD — used only for the UST 2Y (Yahoo has no clean
 * 2Y index). AV's free tier is 25 req/day, so we cache HARD: a good value lives
 * 12h (~2 calls/day), a miss is retried after 2h (caps failures at ~12/day).
 * This keeps AV well clear of the daily limit even though getQuotes runs on the
 * 15s poll — every poll inside the window is a cache hit, not a network call.
 */
const AV_OK_TTL = 12 * 60 * 60 * 1000;
const AV_MISS_TTL = 2 * 60 * 60 * 1000;
const avCache = new Map<string, { at: number; raw: Raw | null }>();

async function fromAlphaVantage(maturity: string, key: string): Promise<Raw | null> {
  const hit = avCache.get(maturity);
  if (hit && Date.now() - hit.at < (hit.raw ? AV_OK_TTL : AV_MISS_TTL)) return hit.raw;

  const url = `https://www.alphavantage.co/query?function=TREASURY_YIELD&interval=daily&maturity=${encodeURIComponent(
    maturity,
  )}&apikey=${key}`;
  const data = await fetchJson<{ data?: Array<{ value?: string }> }>(url);
  // Newest first; AV marks missing days with ".". Take the first two real values.
  const nums = (data?.data ?? []).map((r) => Number(r.value)).filter((n) => Number.isFinite(n));
  const raw: Raw | null = nums.length ? { value: nums[0], prev: nums[1] ?? null, source: "alphavantage" } : null;
  avCache.set(maturity, { at: Date.now(), raw });
  return raw;
}

/** Resolve one instrument through the provider precedence chain. */
async function resolve(inst: Instrument, group: string, avKey: string, fredKey: string): Promise<Quote> {
  let raw: Raw | null = null;
  if (inst.av && avKey) raw = await fromAlphaVantage(inst.av, avKey);
  if (!raw && inst.fred && fredKey) raw = await fromFred(inst.fred, fredKey);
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
  const avKey = process.env.ALPHAVANTAGE_API_KEY ?? "";
  const fredKey = process.env.FRED_API_KEY ?? "";
  return mapLimit(ALL_INSTRUMENTS, 8, (inst) => resolve(inst, GROUP_OF.get(inst.key) ?? "", avKey, fredKey));
}

/**
 * Resolve only a named subset of the watchlist — used by the "ask Kenny" route
 * to ground an answer in the few instruments a question actually touches (plus a
 * fixed market backdrop) without paying for the full 150-instrument sweep. Keys
 * that don't match an instrument are silently ignored; order follows the
 * watchlist, not the input.
 */
export async function getQuotesFor(keys: string[]): Promise<Quote[]> {
  const want = new Set(keys);
  const insts = ALL_INSTRUMENTS.filter((i) => want.has(i.key));
  if (insts.length === 0) return [];
  const avKey = process.env.ALPHAVANTAGE_API_KEY ?? "";
  const fredKey = process.env.FRED_API_KEY ?? "";
  return mapLimit(insts, 8, (inst) => resolve(inst, GROUP_OF.get(inst.key) ?? "", avKey, fredKey));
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
  // Deals now span the last ~30 days (see DEALS_FEED), so surface more of them.
  const deals = merged.filter((it) => it.deal).slice(0, 20);
  return { items, deals };
}

// ── Live TV (resolve each channel's current live video id) ─────────────────

/**
 * Resolve the CURRENT live broadcast video id for a configured TV channel.
 *
 * Why this is non-trivial (verified 2026-06-23): YouTube's
 * `embed/live_stream?channel=<id>` form is deprecated, and the live video's id
 * rotates per session, so we resolve it from the channel's /live page. But
 * YouTube now BOT-WALLS server-side requests to that page: it comes back ~1MB
 * but stripped — the `<link rel="canonical">` is literally `href="undefined"`,
 * and `videoDetails` / `og:url` / `embedUrl` are absent. The old
 * "canonical, else first videoId" extraction therefore fell through to the FIRST
 * bare `"videoId"`, which on the walled page is a sidebar RECOMMENDATION (an
 * unrelated Last Week Tonight / Judge Judy clip), not the channel — so the wall
 * showed the wrong video or blanked the box.
 *
 * Two signals still survive the wall and pin the real broadcast:
 *   1. FREQUENCY — the live video's id saturates the leftover player config, so
 *      it is the MOST-frequent `"videoId"` on the page; a recommendation appears
 *      only a handful of times.
 *   2. OEMBED — `youtube.com/oembed` is NOT bot-walled and returns the
 *      candidate's `author_url`. We require it to match the channel's configured
 *      `liveAuthor` handle, so a leaked recommendation can never be embedded as
 *      the channel's stream.
 *
 * Off-air guard: a genuinely-live page carries a live marker
 * (`hlsManifestUrl` / `"isLive":true` / `"isLiveNow":true`). A /live page that
 * has fallen back to a VOD or channel home does not — so no marker => off-air
 * => null (the box shows the watch-link card, never a stale VOD). One retry + an
 * accept-language header ride out transient walls.
 */
async function fetchLiveVideoId(channelId: string, liveAuthor?: string): Promise<string | null> {
  for (let attempt = 0; attempt < 2; attempt++) {
    const ctrl = new AbortController();
    const t = setTimeout(() => ctrl.abort(), 8000);
    try {
      const r = await fetch(`https://www.youtube.com/channel/${channelId}/live`, {
        headers: {
          "user-agent": UA,
          "accept-language": "en-US,en;q=0.9",
          cookie: "CONSENT=YES+1",
          accept: "text/html",
        },
        cache: "no-store",
        signal: ctrl.signal,
      });
      if (!r.ok) continue;
      const html = await r.text();
      // Off-air guard: no live marker => not broadcasting => don't embed a VOD.
      if (!/hlsManifestUrl/.test(html) && !/"isLive(?:Now)?":true/.test(html)) continue;

      // Rank every videoId by how often it appears; the live broadcast dominates.
      const counts = new Map<string, number>();
      const re = /"videoId":"([A-Za-z0-9_-]{11})"/g;
      let mm: RegExpExecArray | null;
      while ((mm = re.exec(html)) !== null) counts.set(mm[1], (counts.get(mm[1]) ?? 0) + 1);
      const ranked = [...counts.entries()].sort((a, b) => b[1] - a[1]).map(([id]) => id);
      if (ranked.length === 0) continue;

      // No expected author configured => trust the dominant id (gate already passed).
      if (!liveAuthor) return ranked[0];

      // Verify the top few candidates (frequency order) against the channel's
      // oembed author. A mismatch is skipped (it's a recommendation); only an
      // author match is embedded. If oembed is unreachable for all of them, we
      // degrade to the dominant id rather than blanking the box.
      const want = liveAuthor.toLowerCase();
      let oembedReachable = false;
      for (const id of ranked.slice(0, 4)) {
        const author = await fetchOembedAuthorHandle(id);
        if (author === null) continue; // network/parse miss — not a mismatch
        oembedReachable = true;
        if (author === want) return id;
      }
      if (!oembedReachable) return ranked[0];
      // oembed worked but no candidate belongs to this channel => genuinely off-air.
    } catch {
      /* fall through to the retry */
    } finally {
      clearTimeout(t);
    }
  }
  return null;
}

/**
 * A video's YouTube oembed author handle, lowercased (e.g. "@markets"), or null
 * on any miss (network error, non-200, no handle). oembed is a small JSON
 * endpoint that — unlike the /live HTML page — is not bot-walled server-side.
 */
async function fetchOembedAuthorHandle(videoId: string): Promise<string | null> {
  const ctrl = new AbortController();
  const t = setTimeout(() => ctrl.abort(), 5000);
  try {
    const r = await fetch(
      `https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v=${videoId}&format=json`,
      { headers: { "user-agent": UA }, cache: "no-store", signal: ctrl.signal },
    );
    if (!r.ok) return null;
    const j = (await r.json()) as { author_url?: string };
    const m = j.author_url?.match(/@[A-Za-z0-9._-]+/);
    return m ? m[0].toLowerCase() : null;
  } catch {
    return null;
  } finally {
    clearTimeout(t);
  }
}

/**
 * Live-TV resolution is cached + stale-tolerant so the video wall stays live
 * through YouTube hiccups AND extended blocks. Both the SSR paint (page.tsx) and
 * the /api/markets/tv poll read one in-memory cache (TV_TTL_MS), so we scrape
 * YouTube at most ~twice an hour — important, because hammering its ~1MB /live
 * page on a tight loop is what gets a long-running server's connections flagged
 * (the exact failure where fresh curl/node resolve fine but the dev server gets
 * nulls). The last-good video id per channel is persisted to disk, so a server
 * restart or a multi-hour block doesn't blank the wall: these channel→id
 * mappings are stable for days, so a banked id keeps embedding the live stream
 * until a fresh resolve succeeds (TV_STALE_MS). Only a genuinely-ended stream
 * past the stale window flips a box to the watch-link card.
 */
const TV_TTL_MS = 30 * 60_000;
const TV_STALE_MS = 24 * 60 * 60_000;
const TV_STORE = join(tmpdir(), "jarvis-markets-tv.json");
let tvCache: { at: number; channels: LiveChannel[] } | null = null;
let tvInflight: Promise<LiveChannel[]> | null = null;

type LastGood = Record<string, { id: string; at: number }>;
function loadLastGood(): LastGood {
  try {
    return JSON.parse(readFileSync(TV_STORE, "utf8")) as LastGood;
  } catch {
    return {};
  }
}
function saveLastGood(store: LastGood): void {
  try {
    writeFileSync(TV_STORE, JSON.stringify(store));
  } catch {
    /* best-effort — disk persistence is an optimization, not a requirement */
  }
}
const lastGoodVid: LastGood = loadLastGood();

async function resolveLiveTv(): Promise<LiveChannel[]> {
  let dirty = false;
  const channels = await mapLimit(TV_CHANNELS, 4, async (ch): Promise<LiveChannel> => {
    // kind "youtube" carries a channel id we resolve; anything else passes its
    // src through as a direct embed (none configured today, but kept honest).
    let videoId = ch.kind === "youtube" ? await fetchLiveVideoId(ch.src, ch.liveAuthor) : null;
    if (videoId) {
      lastGoodVid[ch.name] = { id: videoId, at: Date.now() };
      dirty = true;
    } else {
      const last = lastGoodVid[ch.name];
      if (last && Date.now() - last.at < TV_STALE_MS) videoId = last.id;
    }
    return { name: ch.name, videoId, watch: ch.watch, note: ch.note };
  });
  if (dirty) saveLastGood(lastGoodVid);
  return channels;
}

/** Resolve all configured channels to embeddable live video ids (cached). */
export async function getLiveTv(): Promise<LiveChannel[]> {
  if (tvCache && Date.now() - tvCache.at < TV_TTL_MS) return tvCache.channels;
  if (tvInflight) return tvInflight;
  tvInflight = (async () => {
    try {
      const channels = await resolveLiveTv();
      tvCache = { at: Date.now(), channels };
      return channels;
    } finally {
      tvInflight = null;
    }
  })();
  return tvInflight;
}

// ── IPO calendar (Nasdaq public API — no key) ──────────────────────────────

interface NasdaqIpoRow {
  proposedTickerSymbol?: string;
  companyName?: string;
  proposedExchange?: string;
  proposedSharePrice?: string;
  sharesOffered?: string;
  expectedPriceDate?: string;
  /** Present on rows in the `priced` (completed) section. */
  pricedDate?: string;
  dollarValueOfSharesOffered?: string;
}

/** "6/25/2026" → "2026-06-25" for stable sorting; pass through anything else. */
function isoFromMDY(s: string | undefined): string {
  const m = /^(\d{1,2})\/(\d{1,2})\/(\d{4})$/.exec(s ?? "");
  if (!m) return s ?? "";
  return `${m[3]}-${m[1].padStart(2, "0")}-${m[2].padStart(2, "0")}`;
}

/** Both sections of one month of Nasdaq's IPO calendar. */
interface NasdaqMonth {
  upcoming: NasdaqIpoRow[];
  priced: NasdaqIpoRow[];
}

/** Fetch one month of Nasdaq's IPO calendar. Needs browser-ish headers. */
async function fetchNasdaqMonth(yyyymm: string): Promise<NasdaqMonth> {
  const ctrl = new AbortController();
  const t = setTimeout(() => ctrl.abort(), 8000);
  try {
    const r = await fetch(`https://api.nasdaq.com/api/ipo/calendar?date=${yyyymm}`, {
      headers: { "user-agent": UA, accept: "application/json, text/plain, */*", "accept-language": "en-US,en;q=0.9" },
      cache: "no-store",
      signal: ctrl.signal,
    });
    if (!r.ok) return { upcoming: [], priced: [] };
    const data = (await r.json()) as {
      data?: {
        upcoming?: { upcomingTable?: { rows?: NasdaqIpoRow[] } };
        priced?: { rows?: NasdaqIpoRow[] };
      };
    };
    return {
      upcoming: data?.data?.upcoming?.upcomingTable?.rows ?? [],
      priced: data?.data?.priced?.rows ?? [],
    };
  } catch {
    return { upcoming: [], priced: [] };
  } finally {
    clearTimeout(t);
  }
}

function toIpoItem(r: NasdaqIpoRow, status: IpoItem["status"], dateStr: string | undefined): IpoItem {
  return {
    date: isoFromMDY(dateStr),
    symbol: (r.proposedTickerSymbol ?? "").trim(),
    name: r.companyName ?? "",
    exchange: r.proposedExchange ?? "",
    priceRange: r.proposedSharePrice ? `$${r.proposedSharePrice}` : "—",
    shares: r.sharesOffered ?? "—",
    status,
  };
}

/**
 * IPO calendar from Nasdaq's public API (no key). Returns two lists:
 *   - `ipos`   — upcoming, soonest-first (current + next month).
 *   - `priced` — completed in the last 30 days, newest-first (prev + current
 *                month, so a date near the boundary isn't missed).
 * Both dedupe by ticker/company.
 */
export async function getIpos(): Promise<{ ipos: IpoItem[]; priced: IpoItem[] }> {
  const now = new Date();
  const ym = (d: Date) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}`;
  const prev = new Date(now.getFullYear(), now.getMonth() - 1, 1);
  const next = new Date(now.getFullYear(), now.getMonth() + 1, 1);

  const [p, a, b] = await Promise.all([
    fetchNasdaqMonth(ym(prev)),
    fetchNasdaqMonth(ym(now)),
    fetchNasdaqMonth(ym(next)),
  ]);

  // Upcoming — current + next month, soonest-first.
  const seenUp = new Set<string>();
  const ipos: IpoItem[] = [];
  for (const r of [...a.upcoming, ...b.upcoming]) {
    const key = (r.proposedTickerSymbol ?? "").trim() || (r.companyName ?? "");
    if (!key || seenUp.has(key)) continue;
    seenUp.add(key);
    ipos.push(toIpoItem(r, "upcoming", r.expectedPriceDate));
  }
  ipos.sort((x, y) => (x.date < y.date ? -1 : x.date > y.date ? 1 : 0));

  // Priced — last 30 days, newest-first.
  const cutoff = new Date(now.getFullYear(), now.getMonth(), now.getDate() - 30);
  const cutoffIso = `${cutoff.getFullYear()}-${String(cutoff.getMonth() + 1).padStart(2, "0")}-${String(
    cutoff.getDate(),
  ).padStart(2, "0")}`;
  const seenPr = new Set<string>();
  const priced: IpoItem[] = [];
  for (const r of [...p.priced, ...a.priced]) {
    const key = (r.proposedTickerSymbol ?? "").trim() || (r.companyName ?? "");
    if (!key || seenPr.has(key)) continue;
    const date = isoFromMDY(r.pricedDate);
    if (date < cutoffIso) continue; // older than 30 days
    seenPr.add(key);
    priced.push(toIpoItem(r, "priced", r.pricedDate));
  }
  priced.sort((x, y) => (x.date > y.date ? -1 : x.date < y.date ? 1 : 0));

  return { ipos: ipos.slice(0, 20), priced: priced.slice(0, 20) };
}

// ── Earnings calendar (Nasdaq public API — no key) ─────────────────────────

interface NasdaqEarnRow {
  symbol?: string;
  name?: string;
  time?: string;
  epsForecast?: string;
  marketCap?: string;
}

/** "$60,568,279,650" → 60568279650; "" / junk → null. */
function parseUsd(s: string | undefined): number | null {
  if (!s) return null;
  const n = Number(s.replace(/[$,\s]/g, ""));
  return Number.isFinite(n) && n > 0 ? n : null;
}

/** Map Nasdaq's verbose session label to a compact code. */
function normSession(t: string | undefined): "bmo" | "amc" | "" {
  if (!t) return "";
  if (/pre-?market|before/i.test(t)) return "bmo";
  if (/after-?hours|after/i.test(t)) return "amc";
  return "";
}

/** Fetch one day of Nasdaq's earnings calendar. Needs browser-ish headers. */
async function fetchNasdaqEarnings(date: string): Promise<NasdaqEarnRow[]> {
  const ctrl = new AbortController();
  const t = setTimeout(() => ctrl.abort(), 8000);
  try {
    const r = await fetch(`https://api.nasdaq.com/api/calendar/earnings?date=${date}`, {
      headers: { "user-agent": UA, accept: "application/json, text/plain, */*", "accept-language": "en-US,en;q=0.9" },
      cache: "no-store",
      signal: ctrl.signal,
    });
    if (!r.ok) return [];
    const data = (await r.json()) as { data?: { rows?: NasdaqEarnRow[] } };
    return data?.data?.rows ?? [];
  } catch {
    return [];
  } finally {
    clearTimeout(t);
  }
}

/**
 * Forward earnings calendar — the next ~10 trading days from Nasdaq's public API
 * (no key). To stay an S&T-desk read rather than a wall of micro-caps, a row is
 * kept only if it's a large cap (≥ $10B) OR sits on the terminal's watchlist;
 * watchlist names are flagged so the UI can star them. Grouped/sorted by date,
 * then by market cap within a day.
 */
export async function getEarningsCalendar(): Promise<EarningsEvent[]> {
  const MIN_CAP = 10e9;
  // Watchlist = the plain-ticker equities in the config (same gate the tape
  // uses to decide a row is clickable for the research drawer).
  const watch = new Set(
    ALL_INSTRUMENTS.map((i) => i.yahoo).filter((s): s is string => !!s && /^[A-Z]{1,5}$/.test(s)),
  );

  // The next 10 trading days (skip weekends), inclusive of today.
  const days: string[] = [];
  const d = new Date();
  while (days.length < 10) {
    const dow = d.getDay();
    if (dow !== 0 && dow !== 6) {
      days.push(
        `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`,
      );
    }
    d.setDate(d.getDate() + 1);
  }

  const perDay = await mapLimit(days, 4, (day) => fetchNasdaqEarnings(day));

  const events: EarningsEvent[] = [];
  perDay.forEach((rows, idx) => {
    const date = days[idx];
    const seen = new Set<string>();
    for (const r of rows) {
      const symbol = (r.symbol ?? "").trim().toUpperCase();
      if (!symbol || seen.has(symbol)) continue;
      const cap = parseUsd(r.marketCap);
      const onWatch = watch.has(symbol);
      if (!onWatch && (cap === null || cap < MIN_CAP)) continue;
      seen.add(symbol);
      events.push({
        date,
        symbol,
        name: r.name ?? "",
        time: normSession(r.time),
        epsForecast: r.epsForecast?.trim() || null,
        marketCap: cap,
        watch: onWatch,
      });
    }
  });

  // Date ascending; within a date, watchlist first then market cap descending.
  events.sort((a, b) => {
    if (a.date !== b.date) return a.date < b.date ? -1 : 1;
    if (a.watch !== b.watch) return a.watch ? -1 : 1;
    return (b.marketCap ?? 0) - (a.marketCap ?? 0);
  });

  return events.slice(0, 60);
}

// ── Macro / economic dashboard (FRED, with units transforms) ───────────────

/**
 * Latest macro prints from FRED. Each series carries its own transform (YoY /
 * MoM-change / level), applied server-side via FRED's `units` param so we read
 * the desired figure straight off the newest observation — no client math.
 *
 * FRED is the only source here (its `units` transforms have no keyless
 * equivalent), so with NO key every row resolves to null and the panel renders
 * a "set FRED_API_KEY" hint rather than fabricating numbers. The fetch is a
 * fixed-host GET with no user input — no injection surface.
 */
export async function getMacro(): Promise<MacroItem[]> {
  const key = process.env.FRED_API_KEY ?? "";
  const blank = (): MacroItem[] =>
    MACRO_SERIES.map((s) => ({
      key: s.key,
      label: s.label,
      hint: s.hint,
      value: null,
      prior: null,
      unit: s.unit,
      decimals: s.decimals,
      good: s.good,
      date: "",
    }));
  if (!key) return blank();

  return mapLimit(MACRO_SERIES, 6, async (s): Promise<MacroItem> => {
    const units = s.transform === "lin" ? "" : `&units=${s.transform}`;
    const url =
      `https://api.stlouisfed.org/fred/series/observations?series_id=${encodeURIComponent(s.fred)}` +
      `&api_key=${key}&file_type=json&sort_order=desc&limit=16${units}`;
    const data = await fetchJson<{ observations?: Array<{ date?: string; value?: string }> }>(url);
    // FRED marks missing days with "." — keep only real numbers, newest first.
    const obs = (data?.observations ?? []).filter((o) => Number.isFinite(Number(o.value)));
    const scale = s.scale ?? 1;
    const value = obs[0] ? Number(obs[0].value) / scale : null;
    const prior = obs[1] ? Number(obs[1].value) / scale : null;
    return {
      key: s.key,
      label: s.label,
      hint: s.hint,
      value,
      prior,
      unit: s.unit,
      decimals: s.decimals,
      good: s.good,
      date: obs[0]?.date ?? "",
    };
  });
}

// ── Equity fundamentals + earnings (Yahoo quoteSummary, crumb-gated) ────────

/**
 * Yahoo locked quoteSummary behind a per-session crumb in 2023: a cookie from
 * fc.yahoo.com plus a crumb token from /v1/test/getcrumb must ride on the
 * request. We fetch the pair once and cache it ~30min (the crumb is stable for
 * the session), so a burst of ticker lookups makes one handshake, not many.
 */
const CRUMB_TTL = 30 * 60_000;
let crumbCache: { crumb: string; cookie: string; at: number } | null = null;

async function getCrumb(): Promise<{ crumb: string; cookie: string } | null> {
  if (crumbCache && Date.now() - crumbCache.at < CRUMB_TTL) return crumbCache;
  const ctrl = new AbortController();
  const t = setTimeout(() => ctrl.abort(), 8000);
  try {
    const r1 = await fetch("https://fc.yahoo.com", {
      headers: { "user-agent": UA, accept: "text/html" },
      redirect: "manual",
      cache: "no-store",
      signal: ctrl.signal,
    });
    // fc.yahoo.com returns a 404 page but sets the session cookies we need.
    const setCookies = r1.headers.getSetCookie?.() ?? [];
    const cookie = setCookies.map((c) => c.split(";")[0]).join("; ");
    if (!cookie) return null;

    const r2 = await fetch("https://query1.finance.yahoo.com/v1/test/getcrumb", {
      headers: { "user-agent": UA, cookie, accept: "text/plain" },
      cache: "no-store",
      signal: ctrl.signal,
    });
    if (!r2.ok) return null;
    const crumb = (await r2.text()).trim();
    // A valid crumb is a short opaque token; reject anything HTML-ish or long.
    if (!crumb || crumb.length > 24 || /[<>{}\s]/.test(crumb)) return null;
    crumbCache = { crumb, cookie, at: Date.now() };
    return crumbCache;
  } catch {
    return null;
  } finally {
    clearTimeout(t);
  }
}

/** Yahoo wraps numerics as { raw, fmt }; pull the raw number or null. */
function raw(x: unknown): number | null {
  const v = (x as { raw?: unknown } | null | undefined)?.raw;
  return typeof v === "number" && Number.isFinite(v) ? v : null;
}

interface YahooModule {
  [k: string]: unknown;
}

/**
 * Fundamentals + recent earnings for one ticker (Yahoo quoteSummary). The
 * symbol is the only user-controlled value on this path, so it is hard-sanitized
 * to the charset a real ticker uses before it ever reaches the URL — no path or
 * query injection is representable. On any failure (no crumb, bad symbol, Yahoo
 * down) the shape returns fully-null with an `error` string; callers render the
 * empty card rather than throwing.
 */
export async function getFundamentals(symbol: string): Promise<Fundamentals> {
  const sym = symbol.toUpperCase().replace(/[^A-Z0-9.\-^=]/g, "").slice(0, 12);
  const empty: Fundamentals = {
    symbol: sym,
    name: null,
    price: null,
    changePct: null,
    marketCap: null,
    trailingPE: null,
    forwardPE: null,
    dividendYield: null,
    beta: null,
    eps: null,
    profitMargin: null,
    revenue: null,
    revenueGrowth: null,
    grossMargin: null,
    fiftyTwoWeekLow: null,
    fiftyTwoWeekHigh: null,
    targetMeanPrice: null,
    recommendationKey: null,
    nextEarningsDate: null,
    earningsHistory: [],
  };
  if (!sym) return { ...empty, error: "no symbol" };

  const c = await getCrumb();
  if (!c) return { ...empty, error: "quote service unavailable" };

  const modules = "price,summaryDetail,defaultKeyStatistics,financialData,calendarEvents,earningsHistory";
  const url =
    `https://query1.finance.yahoo.com/v10/finance/quoteSummary/${encodeURIComponent(sym)}` +
    `?modules=${modules}&crumb=${encodeURIComponent(c.crumb)}`;

  const ctrl = new AbortController();
  const t = setTimeout(() => ctrl.abort(), 8000);
  try {
    const r = await fetch(url, {
      headers: { "user-agent": UA, cookie: c.cookie, accept: "application/json" },
      cache: "no-store",
      signal: ctrl.signal,
    });
    if (!r.ok) return { ...empty, error: r.status === 404 ? "symbol not found" : "quote service error" };
    const json = (await r.json()) as {
      quoteSummary?: { result?: Array<Record<string, YahooModule>>; error?: { description?: string } };
    };
    const res = json.quoteSummary?.result?.[0];
    if (!res) return { ...empty, error: "symbol not found" };

    const price = (res.price ?? {}) as YahooModule;
    const sd = (res.summaryDetail ?? {}) as YahooModule;
    const ks = (res.defaultKeyStatistics ?? {}) as YahooModule;
    const fd = (res.financialData ?? {}) as YahooModule;
    const cal = (res.calendarEvents ?? {}) as YahooModule;
    const eh = (res.earningsHistory ?? {}) as YahooModule;

    const name =
      (price.longName as string | undefined) ?? (price.shortName as string | undefined) ?? sym;

    // Next earnings date — first entry of calendarEvents.earnings.earningsDate.
    const earnDates = (cal.earnings as { earningsDate?: Array<{ fmt?: string }> } | undefined)?.earningsDate;
    const nextEarningsDate = earnDates?.[0]?.fmt ?? null;

    // Last 4 quarters of actual-vs-estimate, newest first.
    const history = (eh.history as Array<Record<string, unknown>> | undefined) ?? [];
    const earningsHistory: EarningsRow[] = history
      .slice(-4)
      .reverse()
      .map((h) => {
        const epsActual = raw(h.epsActual);
        const epsEstimate = raw(h.epsEstimate);
        const surprise = raw(h.surprisePercent);
        return {
          quarter: (h.quarter as { fmt?: string } | undefined)?.fmt ?? "",
          epsActual,
          epsEstimate,
          // surprisePercent arrives as a ratio (0.05 = +5%); fall back to a
          // computed surprise when the field is absent.
          surprisePct:
            surprise !== null
              ? surprise * 100
              : epsActual !== null && epsEstimate !== null && epsEstimate !== 0
                ? ((epsActual - epsEstimate) / Math.abs(epsEstimate)) * 100
                : null,
        };
      });

    return {
      symbol: sym,
      name,
      price: raw(price.regularMarketPrice),
      changePct: raw(price.regularMarketChangePercent) !== null ? raw(price.regularMarketChangePercent)! * 100 : null,
      marketCap: raw(sd.marketCap) ?? raw(price.marketCap),
      trailingPE: raw(sd.trailingPE),
      forwardPE: raw(sd.forwardPE) ?? raw(ks.forwardPE),
      dividendYield: raw(sd.dividendYield) !== null ? raw(sd.dividendYield)! * 100 : null,
      beta: raw(sd.beta) ?? raw(ks.beta),
      eps: raw(ks.trailingEps),
      profitMargin: raw(fd.profitMargins) !== null ? raw(fd.profitMargins)! * 100 : null,
      revenue: raw(fd.totalRevenue),
      revenueGrowth: raw(fd.revenueGrowth) !== null ? raw(fd.revenueGrowth)! * 100 : null,
      grossMargin: raw(fd.grossMargins) !== null ? raw(fd.grossMargins)! * 100 : null,
      fiftyTwoWeekLow: raw(sd.fiftyTwoWeekLow),
      fiftyTwoWeekHigh: raw(sd.fiftyTwoWeekHigh),
      targetMeanPrice: raw(fd.targetMeanPrice),
      recommendationKey: (fd.recommendationKey as string | undefined) ?? null,
      nextEarningsDate,
      earningsHistory,
    };
  } catch {
    return { ...empty, error: "quote service unavailable" };
  } finally {
    clearTimeout(t);
  }
}
