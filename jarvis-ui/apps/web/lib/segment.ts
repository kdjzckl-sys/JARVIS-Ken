import type { Deal } from "@/config/pipelines";

/**
 * Ownership segmentation for Auctus real-estate leads — the TS twin of
 * `bin/loops/gates/boutique-filter.py` (keep the two brand lists in sync; the
 * Python engine owns the offline cold-call-queue.csv, this owns the live board).
 *
 * The exclusion rule is OWNERSHIP, not brand (Kenneth, 2026-07-08):
 *   - `corporate`   — the office is company-owned (central ops + procurement):
 *                     wrong Auctus buyer. Hidden from the dial view by default.
 *   - `franchisee`  — an independent local owner operating under a brand license
 *                     (own P&L + tech/ops decisions): a real buyer, kept + flagged.
 *   - `independent` — unbranded local shop: a real buyer, kept.
 *
 * Derived on read and attached to the API response like `touchpoints` — NEVER
 * written to deals.json (the store is co-owned by the TS board + Lambo + the
 * Python loop; segment is a pure function of the brand name, so persisting it is
 * both a write-war with `writeDeals` and pointless — it's recomputed every read).
 */
export type Segment = "corporate" | "franchisee" | "independent";

// Word-boundary matched against title + subtitle + email domain, so "ERA" never
// matches "Management" and "Compass" only matches the brand token.
const CORPORATE_OWNED: Record<string, RegExp[]> = {
  Compass: [/\bcompass\b/i],
  Corcoran: [/corcoran/i],
  "Howard Hanna": [/howard\s+hanna/i],
  "Nest Seekers": [/nest\s+seekers/i],
  "Douglas Elliman": [/douglas\s+elliman/i],
};
const FRANCHISEE_OWNED: Record<string, RegExp[]> = {
  "RE/MAX": [/re\/?max/i],
  "Century 21": [/century\s?21/i, /\bc21\b/i],
  "Keller Williams": [/keller\s+williams/i, /\bkw\b/i],
  "Coldwell Banker": [/coldwell\s+banker/i, /\bcoldwell\b/i],
  "Sotheby's": [/sotheby/i],
  "Berkshire Hathaway": [/berkshire\s+hathaway/i, /\bbhhs\b/i],
  Weichert: [/weichert/i],
  "Christie's Intl": [/christie'?s\s+international/i, /christie'?s\s+ire/i],
  "Better Homes & Gardens": [/better\s+homes/i],
  "Realty Executives": [/realty\s+executives/i],
  "Realty ONE Group": [/realty\s+one\s+group/i],
  "eXp Realty": [/\bexp\s+realty\b/i],
  ERA: [/\bera\b\s+(realty|real\s+estate)/i],
  HomeSmart: [/homesmart/i],
  "United Real Estate": [/united\s+real\s+estate/i],
  "Fathom Realty": [/fathom\s+realty/i],
};

function brandBlob(deal: Deal): string {
  const email = deal.channels?.email || "";
  const domain = email.includes("@") ? email.split("@").pop() || "" : "";
  return `${deal.title} ${deal.subtitle} ${domain}`;
}

/** Classify one deal by ownership. Returns the segment and matched brand (if any). */
export function segmentOf(deal: Deal): { segment: Segment; brand: string } {
  const blob = brandBlob(deal);
  for (const [brand, regexes] of Object.entries(CORPORATE_OWNED)) {
    if (regexes.some((re) => re.test(blob))) return { segment: "corporate", brand };
  }
  for (const [brand, regexes] of Object.entries(FRANCHISEE_OWNED)) {
    if (regexes.some((re) => re.test(blob))) return { segment: "franchisee", brand };
  }
  return { segment: "independent", brand: "" };
}
