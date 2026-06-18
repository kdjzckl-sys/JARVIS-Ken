/**
 * WSJ newsletters from Kenneth's Gmail — the personalized "from my account"
 * news source. SERVER ONLY (reads OAuth creds from process.env).
 *
 * WSJ/Dow Jones email the stories THEY curated for him (What's News, Markets
 * A.M., the 10-Point, etc.). We read the latest few newsletter emails, pull the
 * headline links out of the HTML body, and surface them in the tape tagged
 * "WSJ ✉". Clicking opens the article in his logged-in browser session — so the
 * paywall is satisfied by his subscription, exactly like clicking a WSJ RSS link.
 *
 * Read-only: this only ever LISTS + GETS messages. It never sends, labels, or
 * deletes. Gracefully returns [] when GMAIL_REFRESH_TOKEN is unset, so the tape
 * works fine until the Gmail OAuth is bootstrapped.
 */

import { google } from "googleapis";
import { DEAL_KEYWORDS, type NewsItem } from "@/config/markets";

/** WSJ / Dow Jones newsletter senders. Gmail `from:` matches the domain. */
const WSJ_QUERY = "from:(wsj.com OR dowjones.com OR newsletters.wsj.com OR email.wsj.com) newer_than:3d";

/** Anchor text we never want as a "headline" — newsletter chrome. */
const BOILERPLATE =
  /unsubscribe|privacy|preferences|view (it |this )?in|manage|terms|copyright|©|sign ?in|log ?in|update your|advertisement|app ?store|google play|follow us|all rights|contact us|customer (service|center)|download|newsletters?$|read more$|see all|view all/i;

function gmailAuth() {
  const clientId = process.env.GOOGLE_CLIENT_ID;
  const clientSecret = process.env.GOOGLE_CLIENT_SECRET;
  // Prefer the strictly read-only token (bootstrap-gmail-readonly.mjs); fall back
  // to the gmail.modify token only if that's the one present. This reader never
  // writes either way — least privilege by default.
  const refreshToken = process.env.GMAIL_READONLY_REFRESH_TOKEN || process.env.GMAIL_REFRESH_TOKEN;
  if (!clientId || !clientSecret || !refreshToken) return null;
  const client = new google.auth.OAuth2(clientId, clientSecret);
  client.setCredentials({ refresh_token: refreshToken });
  return client;
}

function decodeEntities(s: string): string {
  return s
    .replace(/<[^>]+>/g, " ")
    .replace(/&amp;/g, "&")
    .replace(/&lt;/g, "<")
    .replace(/&gt;/g, ">")
    .replace(/&quot;/g, '"')
    .replace(/&#0?39;|&apos;|&#x27;/g, "'")
    .replace(/&#8217;|&rsquo;/g, "’")
    .replace(/&nbsp;|&#160;/g, " ")
    .replace(/&#(\d+);/g, (_, d) => String.fromCharCode(Number(d)))
    .replace(/\s+/g, " ")
    .trim();
}

/** Gmail message payloads are a part tree — find the first text/html body. */
interface Part {
  mimeType?: string | null;
  body?: { data?: string | null } | null;
  parts?: Part[];
}
function findHtml(part: Part | undefined): string | null {
  if (!part) return null;
  if (part.mimeType === "text/html" && part.body?.data) {
    return Buffer.from(part.body.data, "base64url").toString("utf8");
  }
  for (const child of part.parts ?? []) {
    const found = findHtml(child);
    if (found) return found;
  }
  return null;
}

/** Pull headline links out of one newsletter's HTML body. */
function extractHeadlines(html: string, ts: number): NewsItem[] {
  const out: NewsItem[] = [];
  const seen = new Set<string>();
  const re = /<a\s[^>]*href="([^"]+)"[^>]*>([\s\S]*?)<\/a>/gi;
  let m: RegExpExecArray | null;
  while ((m = re.exec(html))) {
    const href = m[1].trim();
    if (!/^https?:\/\//i.test(href)) continue;
    const title = decodeEntities(m[2]);
    if (title.length < 25 || title.length > 180) continue;
    if (BOILERPLATE.test(title)) continue;
    const norm = title.toLowerCase().replace(/[^a-z0-9]+/g, " ").trim();
    if (seen.has(norm)) continue;
    seen.add(norm);
    out.push({ title, link: href, source: "WSJ ✉", ts, deal: DEAL_KEYWORDS.test(title) });
    if (out.length >= 8) break;
  }
  return out;
}

/**
 * Latest WSJ newsletter headlines from Gmail. Reads the newest few matching
 * emails, extracts their story links, dedupes across them. Empty (never throws)
 * on missing creds or any API hiccup — the tape degrades gracefully.
 */
export async function getWsjNewsletterNews(): Promise<NewsItem[]> {
  const auth = gmailAuth();
  if (!auth) return [];
  try {
    const gmail = google.gmail({ version: "v1", auth });
    const list = await gmail.users.messages.list({ userId: "me", q: WSJ_QUERY, maxResults: 4 });
    const ids = (list.data.messages ?? []).map((m) => m.id).filter((x): x is string => Boolean(x));
    if (!ids.length) return [];

    const perMsg = await Promise.all(
      ids.map(async (id) => {
        try {
          const msg = await gmail.users.messages.get({ userId: "me", id, format: "full" });
          const html = findHtml(msg.data.payload as Part | undefined);
          if (!html) return [];
          const ts = Number(msg.data.internalDate) || Date.now();
          return extractHeadlines(html, ts);
        } catch {
          return [];
        }
      }),
    );

    // Merge + dedupe across newsletters, newest first, cap the contribution so
    // one big email can't flood the tape.
    const seen = new Set<string>();
    const merged: NewsItem[] = [];
    for (const it of perMsg.flat().sort((a, b) => b.ts - a.ts)) {
      const norm = it.title.toLowerCase().replace(/[^a-z0-9]+/g, " ").trim();
      if (seen.has(norm)) continue;
      seen.add(norm);
      merged.push(it);
    }
    return merged.slice(0, 12);
  } catch {
    return [];
  }
}
