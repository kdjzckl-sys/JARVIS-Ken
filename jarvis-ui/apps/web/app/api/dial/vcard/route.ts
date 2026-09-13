/**
 * GET /api/dial/vcard — the Auctus pipeline as an iOS-importable contact file.
 *
 * WHY THIS EXISTS
 * Kenneth dials from his own handset, so the numbers should live ON the phone,
 * not be streamed to it one at a time. The real payoff is the RETURN leg: 19% of
 * cold non-bookings ask for a follow-up, and a callback from an unknown number
 * gets ignored. Once these are in Contacts, an incoming call reads
 * "Auctus · Acres Land Title Agency" instead of a bare 973 number — he knows to
 * pick it up, and in what voice.
 *
 * Read-only and unguarded, like the other dial read routes: it exposes numbers
 * already on screen at /dial and changes nothing.
 *
 * Query params:
 *   scope=queue   (default) exactly what is dialable today — the /dial queue
 *   scope=all     every Auctus lead with a phone, INCLUDING later stages, minus
 *                 DNC and disqualified. Use this for the callback-ID benefit: a
 *                 lead at `meeting` is the one most likely to ring you back.
 *   prefix=...    display-name prefix (default "Auctus · "). Pass prefix= to
 *                 disable. The prefix is what makes 600+ work contacts findable
 *                 and bulk-removable later — do not drop it casually.
 */
import { readDealsWithActivity, callAttemptsById, etToday } from "@/lib/deals";
import {
  buildQueue,
  normalizePhone,
  phoneExtension,
  formatPhone,
  phoneConfidence,
  DO_NOT_CONTACT,
  pipelineKeyOrDefault,
} from "@/lib/dialer";
import { readEnrichment } from "@/lib/enrichment";
import type { Deal } from "@/config/pipelines";

export const dynamic = "force-dynamic";

/**
 * Escape a vCard text value. RFC 6350 §3.4: backslash, comma and semicolon are
 * structural and MUST be escaped, and a literal newline becomes \n. Skipping
 * this is not cosmetic — a firm named "Smith, Jones & Co" would silently split
 * into extra fields and corrupt the card on import.
 */
function esc(v: string): string {
  return String(v ?? "")
    .replace(/\\/g, "\\\\")
    .replace(/\n/g, "\\n")
    .replace(/,/g, "\\,")
    .replace(/;/g, "\\;");
}

/**
 * Fold a content line to 75 octets per RFC 6350 §3.2 (continuations begin with a
 * single space). iOS is tolerant of long lines, but Contacts on macOS and most
 * CardDAV servers are not, and an unfolded 2KB NOTE is the usual reason a big
 * .vcf imports with fields missing.
 *
 * Folds on OCTET width, not characters, so a multi-byte character is never split
 * across a fold boundary.
 */
function fold(line: string): string {
  const bytes = Buffer.from(line, "utf-8");
  if (bytes.length <= 75) return line;
  const out: string[] = [];
  let start = 0;
  let limit = 75;
  while (start < bytes.length) {
    let end = Math.min(start + limit, bytes.length);
    // Never cut mid-codepoint: walk back off continuation bytes (0b10xxxxxx).
    while (end > start && end < bytes.length && (bytes[end] & 0xc0) === 0x80) end--;
    out.push(bytes.subarray(start, end).toString("utf-8"));
    start = end;
    limit = 74; // continuation lines carry a leading space
  }
  return out.join("\r\n ");
}

function card(fields: Array<[string, string]>): string {
  return fields.map(([k, v]) => fold(`${k}:${v}`)).join("\r\n");
}

// ET, not UTC — same clock as the calling window and the log stamp; the card
// body carries this date. See `etToday` in lib/deals.
const todayISO = etToday;

export async function GET(req: Request) {
  const url = new URL(req.url);
  const key = pipelineKeyOrDefault(url.searchParams.get("pipeline"));
  const scope = url.searchParams.get("scope") === "all" ? "all" : "queue";
  const prefix = url.searchParams.has("prefix")
    ? String(url.searchParams.get("prefix"))
    : "Auctus · ";

  try {
    const file = await readDealsWithActivity(key);
    const attempts = await callAttemptsById(key, file.deals);
    const enriched = await readEnrichment();
    const phones = new Map(
      [...enriched].flatMap(([id, e]) =>
        e.phone ? [[id, { value: e.phone.value, confidence: e.phone.confidence }] as const] : [],
      ),
    );

    // Rows to export, each already carrying a dialable number.
    let rows: Array<{
      deal: Deal;
      phone: string;
      /** Extension, or "". Kept beside `phone` rather than inside it because
       *  `phone` is the dial string. */
      ext: string;
      confidence: string;
      rank: number | null;
      attemptsLogged: number;
    }>;

    if (scope === "queue") {
      // Reuse buildQueue verbatim so the export can never disagree with what
      // /dial will actually call — one filter, one truth.
      const q = buildQueue(file.deals, todayISO(), attempts, {}, phones);
      const byId = new Map(file.deals.map((d) => [d.id, d]));
      rows = q.flatMap((t) => {
        const deal = byId.get(t.id);
        return deal
          ? [{
              deal,
              phone: t.phone,
              ext: t.phoneExt,
              confidence: t.phoneConfidence,
              rank: t.rank,
              attemptsLogged: t.attemptsLogged,
            }]
          : [];
      });
    } else {
      // Every stage, because the callback-ID benefit matters MOST for leads
      // already in conversation. The two exclusions that still bind: a DNC lead
      // must never end up one tap from being dialed, and a disqualified lead is
      // not a contact worth carrying.
      rows = file.deals.flatMap((deal) => {
        if (deal.qual?.disqualified) return [];
        if (DO_NOT_CONTACT.test(`${deal.notes || ""} ${deal.next_action || ""}`)) return [];
        if (String(deal.source || "").startsWith("enterprise:")) return [];
        const ownRaw = (deal.channels || {}).phone || "";
        const own = normalizePhone(ownRaw);
        const side = phones.get(deal.id);
        const phone = own || normalizePhone(side?.value || "");
        if (!phone) return [];
        return [{
          deal,
          phone,
          // Carried onto the card: a direct dial whose extension is dropped
          // rings the switchboard instead of the person, which is the whole
          // value of having the extension.
          ext: phoneExtension(own ? ownRaw : side?.value || ""),
          confidence: own ? phoneConfidence(deal) : (side?.confidence ?? "main-line"),
          rank: null,
          attemptsLogged: attempts.get(deal.id) ?? 0,
        }];
      });
    }

    const rev = new Date().toISOString().replace(/\.\d{3}/, "");
    const cards = rows.map(({ deal, phone, ext, confidence, rank, attemptsLogged }) => {
      const display = `${prefix}${deal.title}`;
      const note = [
        deal.subtitle ? `Contact: ${deal.subtitle}` : "",
        `Stage: ${deal.stage}`,
        `Number: ${confidence}`,
        rank !== null ? `Work-rank: ${rank}` : "",
        attemptsLogged ? `Attempts: ${attemptsLogged}` : "",
        deal.next_action ? `Next: ${deal.next_action}` : "",
      ]
        .filter(Boolean)
        .join("\n");

      return card([
        ["BEGIN", "VCARD"],
        ["VERSION", "3.0"],
        // N is required by 3.0. Everything sits in the family-name slot so iOS
        // renders FN verbatim rather than re-ordering a parsed given/family pair.
        ["N", `${esc(display)};;;;`],
        ["FN", esc(display)],
        ["ORG", esc(deal.title)],
        ["TEL;TYPE=WORK,VOICE", ext ? `${formatPhone(phone)};ext=${ext}` : formatPhone(phone)],
        ["NOTE", esc(note)],
        // iOS ignores CATEGORIES for grouping, but macOS Contacts and CardDAV
        // honor it — and it is the machine-readable marker for a future cleanup
        // pass that needs to find exactly these cards.
        ["CATEGORIES", "Auctus"],
        // Stable UID: a re-export after the pipeline grows should update rather
        // than duplicate. Matching is imperfect across clients, which is why the
        // prefix above is the real removal handle.
        ["UID", `auctus-${deal.id}`],
        ["REV", rev],
        ["END", "VCARD"],
      ]);
    });

    const body = cards.join("\r\n") + (cards.length ? "\r\n" : "");
    const stamp = todayISO();
    return new Response(body, {
      headers: {
        "Content-Type": "text/vcard; charset=utf-8",
        "Content-Disposition": `attachment; filename="auctus-${scope}-${stamp}.vcf"`,
        "Cache-Control": "no-store",
        "X-Contact-Count": String(cards.length),
      },
    });
  } catch (err) {
    return Response.json(
      { ok: false, error: `Could not build the contact file: ${(err as Error).message}` },
      { status: 500 },
    );
  }
}
