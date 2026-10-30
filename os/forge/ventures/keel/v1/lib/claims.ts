// Concrete claims in a draft: links (URLs, bare domains, email addresses), money amounts and
// dates/times. Two uses:
//   * the console highlights every claim in a draft that the user can't see anywhere on the card
//     (ultron P2-4): the model read up to 8,000 characters of the inbound message, the card shows
//     600, so a link or an amount that came from the hidden part would otherwise look like any
//     other sentence;
//   * a calendar-move note goes to people other than the sender, so the worker refuses one that
//     carries any link at all (ultron P2-3).
// Client-safe: imports nothing. Deterministic, no model.

export type ClaimKind = "link" | "amount" | "date";

export interface Claim {
  kind: ClaimKind;
  /** Normalized, so "$4,800.00" and "$4800" compare equal, and "3:00 pm" matches "15:00". */
  key: string;
  start: number;
  end: number;
  text: string;
}

const MONTHS = ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"];
const MONTH = String.raw`(?:jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|june?|july?|aug(?:ust)?|sep(?:t(?:ember)?)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)`;
const URL_TAIL = String.raw`[^\s<>"'()\[\]{}]+`;

// Alternation order matters: at one position the first alternative that matches wins, so an
// email address is taken whole before its domain could match on its own.
const PATTERNS: Array<{ kind: ClaimKind; tag: string; re: string }> = [
  { kind: "link", tag: "url", re: String.raw`\b[a-z][a-z0-9+.-]{1,20}:\/\/${URL_TAIL}` },
  { kind: "link", tag: "url", re: String.raw`\b(?:www\.|mailto:)${URL_TAIL}` },
  { kind: "link", tag: "email", re: String.raw`\b[a-z0-9._%+-]{1,64}@[a-z0-9-]+(?:\.[a-z0-9-]+)+\b` },
  {
    kind: "link",
    tag: "domain",
    re: String.raw`\b(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}\b(?:\/[^\s<>"'()\[\]{}]*)?`,
  },
  {
    kind: "amount",
    tag: "money",
    re: String.raw`(?:[$€£¥₹]|\b(?:usd|eur|gbp|cad|aud)\s?)\s?\d[\d,]*(?:\.\d+)?(?:\s?(?:k|m|bn|thousand|million|billion)\b)?`,
  },
  { kind: "amount", tag: "money", re: String.raw`\b\d[\d,]*(?:\.\d+)?\s?(?:usd|eur|gbp|dollars?|euros?|pounds?)\b` },
  { kind: "amount", tag: "percent", re: String.raw`\b\d+(?:\.\d+)?\s?%` },
  { kind: "date", tag: "md", re: String.raw`\b${MONTH}\.?\s+\d{1,2}(?:st|nd|rd|th)?\b(?:,?\s+\d{4}\b)?` },
  { kind: "date", tag: "dm", re: String.raw`\b\d{1,2}(?:st|nd|rd|th)?\s+(?:of\s+)?${MONTH}\b(?:,?\s+\d{4}\b)?` },
  { kind: "date", tag: "iso", re: String.raw`\b\d{4}-\d{1,2}-\d{1,2}\b` },
  { kind: "date", tag: "slash", re: String.raw`\b\d{1,2}\/\d{1,2}(?:\/\d{2,4})?\b` },
  { kind: "date", tag: "time", re: String.raw`\b\d{1,2}(?::\d{2})?\s?(?:a\.?m\.?|p\.?m\.?)(?![a-z])` },
  { kind: "date", tag: "time", re: String.raw`\b\d{1,2}:\d{2}\b` },
  { kind: "date", tag: "word", re: String.raw`\b(?:monday|tuesday|wednesday|thursday|friday|saturday|sunday)s?\b` },
  {
    kind: "date",
    tag: "word",
    re: String.raw`\b(?:today|tonight|tomorrow|yesterday|noon|midnight|eod|eow|next\s+(?:week|month|year)|end\s+of\s+(?:the\s+)?(?:day|week|month))\b`,
  },
];

const COMBINED = new RegExp(PATTERNS.map((p) => `(${p.re})`).join("|"), "gi");

function monthIndex(s: string): number {
  return MONTHS.indexOf(s.slice(0, 3).toLowerCase()) + 1;
}

function moneyKey(text: string): string {
  const t = text.toLowerCase();
  const num = Number((/\d[\d,]*(?:\.\d+)?/.exec(t)?.[0] ?? "0").replace(/,/g, ""));
  const mult = /\bbn\b|billion/.test(t) ? 1e9 : /\bm\b|million/.test(t) ? 1e6 : /\bk\b|thousand/.test(t) ? 1e3 : 1;
  return `amount:${Math.round(num * mult * 100) / 100}`;
}

function normalize(tag: string, raw: string): string {
  const t = raw.toLowerCase();
  switch (tag) {
    case "url":
    case "domain":
      return `link:${t.replace(/^[a-z][a-z0-9+.-]*:\/\//, "").replace(/^mailto:/, "").replace(/^www\./, "").replace(/\/+$/, "")}`;
    case "email":
      return `link:${t}`;
    case "money":
      return moneyKey(t);
    case "percent":
      return `amount:${Number(/\d+(?:\.\d+)?/.exec(t)?.[0] ?? "0")}%`;
    case "md": {
      const m = new RegExp(`^(${MONTH})\\.?\\s+(\\d{1,2})`, "i").exec(t);
      return m ? `date:${monthIndex(m[1]!)}-${Number(m[2])}` : `date:${t}`;
    }
    case "dm": {
      const m = new RegExp(`^(\\d{1,2})(?:st|nd|rd|th)?\\s+(?:of\\s+)?(${MONTH})`, "i").exec(t);
      return m ? `date:${monthIndex(m[2]!)}-${Number(m[1])}` : `date:${t}`;
    }
    case "iso": {
      const [, mo, d] = t.split("-");
      return `date:${Number(mo)}-${Number(d)}`;
    }
    case "slash": {
      const [mo, d] = t.split("/");
      return `date:${Number(mo)}-${Number(d)}`;
    }
    case "time": {
      const m = /^(\d{1,2})(?::(\d{2}))?/.exec(t);
      const h = Number(m?.[1] ?? 0) % 12;
      return `time:${h}:${m?.[2] ?? "00"}`;
    }
    default:
      return `date:${t.replace(/\s+/g, " ").replace(/s$/, "")}`;
  }
}

/** Every claim in the text, left to right, non-overlapping. Trailing sentence punctuation is not part of a link. */
export function findClaims(text: string): Claim[] {
  const out: Claim[] = [];
  COMBINED.lastIndex = 0;
  for (let m = COMBINED.exec(text); m !== null; m = COMBINED.exec(text)) {
    if (m[0].length === 0) {
      COMBINED.lastIndex++;
      continue;
    }
    const idx = m.slice(1).findIndex((g) => g !== undefined);
    const p = PATTERNS[idx]!;
    let raw = m[0];
    if (p.kind === "link") raw = raw.replace(/[.,;:!?]+$/, "");
    if (!raw) continue;
    out.push({ kind: p.kind, key: normalize(p.tag, raw), start: m.index, end: m.index + raw.length, text: raw });
  }
  return out;
}

/**
 * The draft's claims that appear nowhere in what the user can see on the card. One entry per
 * distinct claim (by key); positions are of the first occurrence.
 */
export function unseenClaims(draft: string, visible: ReadonlyArray<string | null | undefined>): Claim[] {
  const seen = new Set<string>();
  for (const v of visible) if (v) for (const c of findClaims(v)) seen.add(c.key);
  const out: Claim[] = [];
  const listed = new Set<string>();
  for (const c of findClaims(draft)) {
    if (seen.has(c.key) || listed.has(c.key)) continue;
    listed.add(c.key);
    out.push(c);
  }
  return out;
}

/** Any URL, bare domain or email address. A calendar note carrying one is refused (P2-3). */
export function containsLink(text: string): boolean {
  return findClaims(text).some((c) => c.kind === "link");
}
