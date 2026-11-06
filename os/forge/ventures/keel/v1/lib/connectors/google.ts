import { GOOGLE_TOKEN_URL, grantedScopes, revokeGoogleToken, scopeViolation } from "../auth/google";
import { decryptToken, encryptToken, parseKeyRing, tokenAad } from "../crypto/tokens";
import { type Db, withUser } from "../db/client";
import type { PushSender } from "../push/sender";
import { BODY_MAX, isPlainEmail } from "../sanitize/untrusted";
import type { Party } from "../types";
import { NUDGE_AFTER_DAYS } from "./fixture";
import {
  type AwaitingReply,
  type CalendarEvent,
  type Connector,
  ConnectionUnusable,
  type ConnectorSnapshot,
  type ConnectorUser,
  type FetchOptions,
  type InboundEmail,
  ReconsentRequired,
  type SelfResponse,
  type SentMeta,
  type SentSample,
  TransientConnectorError,
} from "./types";

// The user's own Gmail and Calendar, READ-ONLY (gmail.readonly + calendar.readonly), through the
// REST APIs with plain fetch. Nothing here can send, modify, label, delete or move anything: there
// is no write call in this file, and the token's scopes couldn't make one work anyway.
//
// Gmail is delete-first (musk's pipeline): list INBOX messages newer than the last pass (ids only,
// LIST_PAGE per page, up to MAX_LIST_PAGES pages), read the OLDEST 50 of them, and only their headers (format=metadata), drop what is obviously not a person waiting on
// the user (bulk, lists, automated senders, promotions/social/updates/forums), and fetch the body
// (format=full) only for what's left. Attachments are never fetched: a part with an attachmentId
// or a filename is skipped, and no URL in this file can address one.
//
// Every call has its own timeout and starts only if it ends before the pass deadline (ultron
// P3-4). A 429, a 5xx, a timeout or a network error stops this pass's reading with no retry: what
// was read is kept, the cursor stops before what wasn't, and the next pass picks it up.
//
// Tokens: the refresh token is decrypted here and nowhere else in the worker (G9). A dead refresh
// token (invalid_grant: Testing-mode tokens die after 7 days) marks the connection
// needs_reconsent, pushes "Reconnect Google" once, and stops that user's passes until they sign in
// again. Never a retry loop. Tokens and Authorization headers are never logged or stored in an error.

export const GMAIL_API = "https://gmail.googleapis.com/gmail/v1/users/me";
export const CALENDAR_API = "https://www.googleapis.com/calendar/v3/calendars/primary/events";

/** One Google call, worst case. A call starts only if now + this fits the deadline. */
export const GOOGLE_CALL_TIMEOUT_MS = 8_000;
/** Inbound messages read per pass (the brief's cap). */
export const INBOX_PAGE = 50;
/**
 * Ids per list page: Gmail's maximum (ultron R-1). Listing is id-only, so this is cheap. NOT
 * INBOX_PAGE, which is what is READ per pass: 4 pages of 50 listed only 200 ids, and once more than
 * 200 INBOX messages were newer than the cursor, the cursor never moved again.
 */
export const LIST_PAGE = 500;
/** Id-only list pages followed per pass (ultron V11-6). They count against MAX_GOOGLE_CALLS and the deadline. */
export const MAX_LIST_PAGES = 4;
/** Hard ceiling on Google calls in one pass, whatever the deadline. */
export const MAX_GOOGLE_CALLS = 140;
const CONCURRENCY = 4;
/** How far back the first pass reads, and the horizon a catch-up re-anchors to (ultron R-1). */
export const FIRST_PASS_LOOKBACK_MS = 3 * 86_400_000;
const AWAITING_WINDOW_MS = 14 * 86_400_000;
const SENT_LIST = 25;
const AWAITING_THREADS = 12;
const STYLE_SAMPLES = 5;
const CALENDAR_WINDOW_MS = 2 * 86_400_000;
const ACCESS_TOKEN_MARGIN_MS = 60_000;
/** Raw decoded text kept before sanitizing: bounds the work on a huge message. */
const RAW_TEXT_MAX = BODY_MAX * 4;

// ---------------------------------------------------------------------------- HTTP

type Got<T> = { ok: true; data: T } | { ok: false; why: "deadline" | "transient" | "unauthorized" | "missing" | "refused"; status?: number };

class GoogleHttp {
  calls = 0;
  /** Set once a call fails transiently or the deadline is near: no further call starts. */
  stopped: "deadline" | "transient" | "unauthorized" | null = null;

  constructor(
    private readonly fetchFn: typeof fetch,
    private readonly token: string,
    private readonly deadlineAt: number | undefined,
  ) {}

  canStart(): boolean {
    if (this.stopped) return false;
    if (this.calls >= MAX_GOOGLE_CALLS) return false;
    return this.deadlineAt === undefined || Date.now() + GOOGLE_CALL_TIMEOUT_MS <= this.deadlineAt;
  }

  async get<T>(url: string): Promise<Got<T>> {
    if (!this.canStart()) {
      this.stopped ??= "deadline";
      return { ok: false, why: "deadline" };
    }
    this.calls++;
    let res: Response;
    try {
      res = await this.fetchFn(url, {
        method: "GET",
        redirect: "error",
        signal: AbortSignal.timeout(GOOGLE_CALL_TIMEOUT_MS),
        headers: { authorization: `Bearer ${this.token}`, accept: "application/json" },
      });
    } catch {
      this.stopped = "transient";
      return { ok: false, why: "transient" };
    }
    if (res.ok) {
      try {
        return { ok: true, data: (await res.json()) as T };
      } catch {
        this.stopped = "transient";
        return { ok: false, why: "transient" };
      }
    }
    if (res.status === 429 || res.status >= 500) {
      this.stopped = "transient";
      return { ok: false, why: "transient", status: res.status };
    }
    if (res.status === 401) {
      this.stopped = "unauthorized";
      return { ok: false, why: "unauthorized", status: 401 };
    }
    if (res.status === 403) {
      // Gmail also signals rate limits as 403 rateLimitExceeded / userRateLimitExceeded: stop like a
      // 429 instead of calling on toward the 140-call bound (ultron V11-7).
      let reason = "";
      try {
        reason = ((await res.json()) as { error?: { errors?: Array<{ reason?: string }> } }).error?.errors?.[0]?.reason ?? "";
      } catch {
        /* not JSON: a plain refusal */
      }
      if (reason === "rateLimitExceeded" || reason === "userRateLimitExceeded") {
        this.stopped = "transient";
        return { ok: false, why: "transient", status: 403 };
      }
    }
    if (res.status === 404) return { ok: false, why: "missing", status: 404 };
    return { ok: false, why: "refused", status: res.status };
  }
}

/** Run fn over items, CONCURRENCY at a time, starting nothing once the client has stopped. */
async function eachLimited<T>(http: GoogleHttp, items: T[], fn: (item: T) => Promise<void>): Promise<void> {
  let next = 0;
  const worker = async () => {
    while (next < items.length && http.canStart()) {
      const item = items[next++] as T;
      await fn(item);
    }
  };
  await Promise.all(Array.from({ length: Math.min(CONCURRENCY, items.length) }, worker));
}

// ---------------------------------------------------------------------------- Gmail shapes + parsing

interface GmailHeader {
  name: string;
  value: string;
}

export interface GmailPart {
  partId?: string;
  mimeType?: string;
  filename?: string;
  headers?: GmailHeader[];
  body?: { size?: number; data?: string; attachmentId?: string };
  parts?: GmailPart[];
}

export interface GmailMessage {
  id: string;
  threadId: string;
  labelIds?: string[];
  snippet?: string;
  internalDate?: string;
  payload?: GmailPart;
}

interface GmailList {
  messages?: Array<{ id: string; threadId: string }>;
  nextPageToken?: string;
}

interface GmailThread {
  id: string;
  messages?: GmailMessage[];
}

function header(m: GmailMessage | GmailPart | undefined, name: string): string | null {
  const hs = (m && "payload" in m ? m.payload?.headers : (m as GmailPart | undefined)?.headers) ?? [];
  const h = hs.find((x) => x.name.toLowerCase() === name.toLowerCase());
  return h ? h.value : null;
}

/** Split an address header into parties: `"Last, First" <a@b.example>, c@d.example`. Bad entries are dropped. */
export function parseAddressList(raw: string | null | undefined): Party[] {
  if (!raw) return [];
  const out: Party[] = [];
  let cur = "";
  let quoted = false;
  let angle = false;
  const flush = () => {
    const s = cur.trim();
    cur = "";
    if (!s) return;
    const m = /<([^<>]+)>\s*$/.exec(s);
    const addr = (m ? (m[1] as string) : s).trim().toLowerCase();
    if (!isPlainEmail(addr)) return;
    const name = m ? s.slice(0, m.index).trim().replace(/^"|"$/g, "").trim() : "";
    out.push({ email: addr, name: name || null });
  };
  for (const ch of raw) {
    if (ch === '"' && !angle) quoted = !quoted;
    else if (ch === "<" && !quoted) angle = true;
    else if (ch === ">" && !quoted) angle = false;
    if (ch === "," && !quoted && !angle) flush();
    else cur += ch;
  }
  flush();
  return out;
}

function decodeData(data: string, charset: string | null): string {
  const bytes = Buffer.from(data, "base64url");
  try {
    return new TextDecoder(charset ?? "utf-8", { fatal: false }).decode(bytes);
  } catch {
    return new TextDecoder("utf-8", { fatal: false }).decode(bytes);
  }
}

function charsetOf(p: GmailPart): string | null {
  const ct = header(p, "Content-Type") ?? "";
  const m = /charset="?([A-Za-z0-9._-]{1,40})"?/i.exec(ct);
  return m ? (m[1] as string).toLowerCase() : null;
}

/** A part that is (or carries) an attachment. Never read, never fetched. */
function isAttachment(p: GmailPart): boolean {
  return !!p.filename || !!p.body?.attachmentId || /^\s*attachment/i.test(header(p, "Content-Disposition") ?? "");
}

const ENTITIES: Record<string, string> = { amp: "&", lt: "<", gt: ">", quot: '"', apos: "'", nbsp: " " };

/** HTML to the plain text a person would read. Script, style and head go entirely; tags become breaks or nothing. */
export function htmlToText(html: string): string {
  return html
    .slice(0, RAW_TEXT_MAX)
    .replace(/<(script|style|head|title|template)\b[\s\S]*?<\/\1\s*>/gi, " ")
    .replace(/<!--[\s\S]*?-->/g, " ")
    .replace(/<\s*br\s*\/?>/gi, "\n")
    .replace(/<\/\s*(p|div|li|tr|h[1-6]|blockquote|table|section|article)\s*>/gi, "\n")
    .replace(/<[^>]*>/g, "")
    .replace(/&(#x[0-9a-f]{1,6}|#\d{1,7}|[a-z]{2,8});/gi, (all, e: string) => {
      if (e[0] === "#") {
        const n = e[1] === "x" || e[1] === "X" ? Number.parseInt(e.slice(2), 16) : Number.parseInt(e.slice(1), 10);
        return Number.isFinite(n) && n > 0 && n <= 0x10ffff ? String.fromCodePoint(n) : "";
      }
      return ENTITIES[e.toLowerCase()] ?? all;
    })
    .replace(/[ \t]+\n/g, "\n")
    .replace(/\n{3,}/g, "\n\n")
    .trim();
}

/** The readable body of a full-format message: text/plain first, else text/html stripped. Never an attachment. */
export function extractBody(payload: GmailPart | undefined): string {
  if (!payload) return "";
  let plain: string | null = null;
  let html: string | null = null;
  const walk = (p: GmailPart, depth: number) => {
    if (depth > 8 || isAttachment(p)) return;
    const type = (p.mimeType ?? "").toLowerCase();
    if (p.parts?.length) {
      for (const c of p.parts) walk(c, depth + 1);
      return;
    }
    const data = p.body?.data;
    if (!data) return;
    if (type === "text/plain" && plain === null) plain = decodeData(data, charsetOf(p)).slice(0, RAW_TEXT_MAX);
    else if (type === "text/html" && html === null) html = decodeData(data, charsetOf(p)).slice(0, RAW_TEXT_MAX);
  };
  walk(payload, 0);
  if (plain !== null && (plain as string).trim()) return (plain as string).slice(0, RAW_TEXT_MAX);
  return html !== null ? htmlToText(html) : "";
}

/** The user's own words in a sent message: quoted replies and forwarded blocks removed. */
export function stripQuoted(text: string): string {
  const lines = text.replace(/\r\n?/g, "\n").split("\n");
  const out: string[] = [];
  for (const line of lines) {
    if (/^On .{4,200}wrote:\s*$/.test(line.trim())) break;
    if (/^-{2,}\s*(Original Message|Forwarded message)\s*-{2,}/i.test(line.trim())) break;
    if (/^From:\s.+/.test(line) && out.length > 0 && out[out.length - 1]!.trim() === "") break;
    if (line.startsWith(">")) continue;
    out.push(line);
  }
  return out.join("\n").trim();
}

const SKIP_LABELS = new Set([
  "CATEGORY_PROMOTIONS",
  "CATEGORY_SOCIAL",
  "CATEGORY_UPDATES",
  "CATEGORY_FORUMS",
  "SPAM",
  "TRASH",
  "DRAFT",
  "SENT",
  "CHAT",
]);
const AUTOMATED_FROM_RE = /^(no-?reply|do-?not-?reply|notifications?|notify|mailer-daemon|postmaster|bounces?|alerts?|news(letter)?)([+._-][^@]*)?@/i;

export type MetaVerdict = { candidate: true } | { candidate: false; reason: string };

/**
 * Delete-first, on headers alone: is this possibly a person waiting on the user? Bulk mail, mailing
 * lists, auto-submitted mail, automated senders, Gmail's non-personal categories and the user's
 * own mail are dropped here, so their bodies are never fetched and no model ever sees them.
 */
export function triageByMetadata(m: GmailMessage, self: string): MetaVerdict {
  const from = parseAddressList(header(m, "From"))[0];
  if (!from) return { candidate: false, reason: "no_sender" };
  if (from.email === self) return { candidate: false, reason: "self" };
  if ((m.labelIds ?? []).some((l) => SKIP_LABELS.has(l))) return { candidate: false, reason: "category" };
  if (header(m, "List-Unsubscribe") || header(m, "List-Id")) return { candidate: false, reason: "list" };
  if (/^(bulk|list|junk)$/i.test((header(m, "Precedence") ?? "").trim())) return { candidate: false, reason: "bulk" };
  const auto = (header(m, "Auto-Submitted") ?? "").trim().toLowerCase();
  if (auto && auto !== "no") return { candidate: false, reason: "auto_submitted" };
  if (AUTOMATED_FROM_RE.test(from.email)) return { candidate: false, reason: "automated_sender" };
  return { candidate: true };
}

const META_HEADERS = ["From", "To", "Cc", "Reply-To", "Subject", "Date", "List-Unsubscribe", "List-Id", "Precedence", "Auto-Submitted"];

function metaUrl(id: string): string {
  return `${GMAIL_API}/messages/${encodeURIComponent(id)}?format=metadata&${META_HEADERS.map((h) => `metadataHeaders=${encodeURIComponent(h)}`).join("&")}`;
}

function fullUrl(id: string): string {
  return `${GMAIL_API}/messages/${encodeURIComponent(id)}?format=full`;
}

function internalMs(m: GmailMessage): number {
  const n = Number(m.internalDate);
  return Number.isFinite(n) && n > 0 ? n : 0;
}

/**
 * From / To / Cc of the thread. NOT Reply-To: the sender sets it, it is shown on the card when it
 * differs from From, and it is never a recipient the hand-off allows (ultron G13).
 */
function participantsOf(ms: GmailMessage[]): string[] {
  const set = new Set<string>();
  for (const m of ms) for (const h of ["From", "To", "Cc"]) for (const p of parseAddressList(header(m, h))) set.add(p.email);
  return [...set].slice(0, 50);
}

// ---------------------------------------------------------------------------- Calendar shapes

interface GcalTime {
  dateTime?: string;
  date?: string;
}

export interface GcalEvent {
  id: string;
  status?: string;
  summary?: string;
  description?: string;
  htmlLink?: string;
  start?: GcalTime;
  end?: GcalTime;
  transparency?: string;
  organizer?: { email?: string; self?: boolean };
  attendees?: Array<{ email?: string; displayName?: string; self?: boolean; responseStatus?: string; resource?: boolean }>;
  recurringEventId?: string;
}

const RESPONSES: ReadonlySet<string> = new Set(["accepted", "tentative", "needsAction", "declined"]);

/**
 * One Calendar event, or null for what can't be a timed commitment (cancelled, all-day, marked
 * free). selfResponse comes from the attendee marked `self`, organizerSelf from organizer.self. An
 * event with no attendee list is the user's own only if they organize it.
 */
export function toCalendarEvent(e: GcalEvent): CalendarEvent | null {
  if (!e.id || e.status === "cancelled" || e.transparency === "transparent") return null;
  if (!e.start?.dateTime || !e.end?.dateTime) return null;
  const start = new Date(e.start.dateTime);
  const end = new Date(e.end.dateTime);
  if (Number.isNaN(start.getTime()) || Number.isNaN(end.getTime()) || end <= start) return null;
  const organizerSelf = e.organizer?.self === true;
  const me = (e.attendees ?? []).find((a) => a.self === true);
  const selfResponse: SelfResponse = me
    ? RESPONSES.has(me.responseStatus ?? "")
      ? (me.responseStatus as SelfResponse)
      : "needsAction"
    : organizerSelf
      ? "accepted"
      : "needsAction";
  const attendees: Party[] = (e.attendees ?? [])
    .filter((a) => !a.self && !a.resource && typeof a.email === "string")
    .map((a) => ({ email: (a.email as string).trim().toLowerCase(), name: a.displayName ?? null }))
    .filter((p) => isPlainEmail(p.email));
  const description = e.description ? (/<[a-z][\s\S]*>/i.test(e.description) ? htmlToText(e.description) : e.description) : null;
  return {
    externalId: e.id,
    title: e.summary ?? "(no title)",
    description,
    start,
    end,
    organizerSelf,
    selfResponse,
    attendees,
    recurringEventId: e.recurringEventId ?? null,
    htmlLink: e.htmlLink ?? null,
  };
}

// ---------------------------------------------------------------------------- the connector

export interface GoogleConnectorDeps {
  db: Db;
  env: NodeJS.ProcessEnv;
  fetch: typeof fetch;
  push: PushSender | null;
}

interface ConnectionRow {
  status: string;
  google_email: string;
  access_token_enc: Uint8Array;
  refresh_token_enc: Uint8Array | null;
  access_token_expires_at: Date | string;
  gmail_cursor_ms: string | number | bigint | null;
}

export const RECONNECT_PUSH = {
  title: "Keel can't read your mail",
  body: "Google access ended. Reconnect to keep Keel reading. Nothing was sent.",
  tag: "keel-reconnect",
  url: "/connections",
} as const;

export class GoogleConnector implements Connector {
  readonly source = "google" as const;

  constructor(private readonly deps: GoogleConnectorDeps) {}

  async fetch(user: ConnectorUser, now: Date, opts: FetchOptions = {}): Promise<ConnectorSnapshot> {
    const conn = await this.connection(user.id);
    const token = await this.accessToken(user.id, conn, now, opts.deadlineAt);
    const http = new GoogleHttp(this.deps.fetch, token, opts.deadlineAt);
    const self = (conn.google_email || user.email).toLowerCase();

    const cursorIn = conn.gmail_cursor_ms === null ? null : Number(conn.gmail_cursor_ms);
    const { inbound, cursor, skippedBeforeMs } = await this.readInbox(http, self, now, cursorIn);
    const events = await this.readCalendar(http, now);
    const { awaiting, sentMeta, sentSamples } = await this.readSent(http, self, now, opts.withStyleSamples === true);

    if (http.stopped === "unauthorized") {
      // The cached access token was refused: make the next pass refresh it. Not a retry here.
      await withUser(this.deps.db, user.id, (tx) =>
        tx.query("update keel.google_connections set access_token_expires_at = $2::timestamptz where user_id = $1", [user.id, now.toISOString()]),
      );
    }

    return {
      inbound,
      awaiting,
      events,
      sentMeta,
      sentSamples,
      ...(skippedBeforeMs !== null ? { skippedBefore: new Date(skippedBeforeMs) } : {}),
      commit: async () => {
        // A catch-up records how far back mail was given up on (ultron R-1); the console shows it.
        await withUser(this.deps.db, user.id, (tx) =>
          tx.query(
            `update keel.google_connections set gmail_cursor_ms = $2, last_sync_at = $3::timestamptz,
                    skipped_before_ms = case when $4::bigint is null then skipped_before_ms
                                             else greatest(coalesce(skipped_before_ms, 0), $4::bigint) end,
                    skipped_at = case when $4::bigint is null then skipped_at else $3::timestamptz end
              where user_id = $1 and status = 'active'`,
            [user.id, cursor, now.toISOString(), skippedBeforeMs],
          ),
        );
      },
    };
  }

  private async connection(userId: string): Promise<ConnectionRow> {
    const r = await withUser(this.deps.db, userId, (tx) =>
      tx.query<ConnectionRow>(
        `select status, google_email, access_token_enc, refresh_token_enc, access_token_expires_at, gmail_cursor_ms
           from keel.google_connections where user_id = $1`,
        [userId],
      ),
    );
    const row = r.rows[0];
    if (!row) throw new ConnectionUnusable("no connection");
    if (row.status === "needs_reconsent") throw new ReconsentRequired();
    if (row.status !== "active") throw new ConnectionUnusable(row.status);
    return row;
  }

  private async markError(userId: string): Promise<void> {
    await withUser(this.deps.db, userId, (tx) =>
      tx.query("update keel.google_connections set status = 'error' where user_id = $1 and status = 'active'", [userId]),
    );
  }

  /** needs_reconsent, and one push on the transition only (a second dead pass changes no row). */
  private async markReconsent(userId: string): Promise<void> {
    const r = await withUser(this.deps.db, userId, (tx) =>
      tx.query("update keel.google_connections set status = 'needs_reconsent' where user_id = $1 and status = 'active' returning user_id", [userId]),
    );
    if (r.rows.length > 0 && this.deps.push) {
      try {
        await this.deps.push.notifyUser(this.deps.db, userId, { ...RECONNECT_PUSH });
      } catch {
        /* push is best effort; the console shows the same thing */
      }
    }
  }

  private async accessToken(userId: string, conn: ConnectionRow, now: Date, deadlineAt: number | undefined): Promise<string> {
    let ring;
    try {
      ring = parseKeyRing(this.deps.env.KEEL_TOKEN_KEYS);
    } catch {
      throw new ConnectionUnusable("token key ring");
    }
    if (new Date(conn.access_token_expires_at).getTime() > now.getTime() + ACCESS_TOKEN_MARGIN_MS) {
      try {
        return decryptToken(ring, conn.access_token_enc, tokenAad(userId, "access_token_enc"));
      } catch {
        await this.markError(userId);
        throw new ConnectionUnusable("access token blob");
      }
    }
    if (!conn.refresh_token_enc) {
      await this.markReconsent(userId);
      throw new ReconsentRequired();
    }
    let refresh: string;
    try {
      refresh = decryptToken(ring, conn.refresh_token_enc, tokenAad(userId, "refresh_token_enc"));
    } catch {
      await this.markError(userId);
      throw new ConnectionUnusable("refresh token blob");
    }
    if (deadlineAt !== undefined && Date.now() + GOOGLE_CALL_TIMEOUT_MS > deadlineAt) throw new TransientConnectorError("deadline before token refresh");

    let res: Response;
    try {
      res = await this.deps.fetch(GOOGLE_TOKEN_URL, {
        method: "POST",
        redirect: "error",
        signal: AbortSignal.timeout(GOOGLE_CALL_TIMEOUT_MS),
        headers: { "content-type": "application/x-www-form-urlencoded" },
        body: new URLSearchParams({
          grant_type: "refresh_token",
          refresh_token: refresh,
          client_id: this.deps.env.GOOGLE_CLIENT_ID ?? "",
          client_secret: this.deps.env.GOOGLE_CLIENT_SECRET ?? "",
        }).toString(),
      });
    } catch {
      throw new TransientConnectorError("token endpoint unreachable");
    }
    if (res.status === 429 || res.status >= 500) throw new TransientConnectorError(`token endpoint ${res.status}`);
    let body: { access_token?: string; expires_in?: number; error?: string; scope?: string } = {};
    try {
      body = (await res.json()) as typeof body;
    } catch {
      /* an unreadable body is handled below */
    }
    if (!res.ok) {
      if (body.error === "invalid_grant") {
        await this.markReconsent(userId);
        throw new ReconsentRequired();
      }
      if (body.error === "invalid_client" || body.error === "unauthorized_client") {
        // A rotated or deleted OAuth client never heals by retrying every pass (ultron V11-7).
        await this.markError(userId);
        throw new ConnectionUnusable(body.error);
      }
      throw new TransientConnectorError(`token endpoint ${res.status}`);
    }
    if (typeof body.access_token !== "string" || typeof body.expires_in !== "number") throw new TransientConnectorError("token endpoint answer");
    // The refreshed grant must still be exactly the read-only set (ultron V11-1). Google returns the
    // granted scopes on refresh; if they ever differ, end the grant, mark the connection, stop reading.
    const violation = body.scope === undefined ? null : scopeViolation(body.scope);
    if (violation) {
      await revokeGoogleToken(this.deps.fetch, refresh);
      await this.markError(userId);
      throw new ConnectionUnusable(violation);
    }
    const enc = encryptToken(ring, body.access_token, tokenAad(userId, "access_token_enc"));
    const expires = new Date(now.getTime() + body.expires_in * 1000);
    // Google's own answer on refresh is the freshest record of what the grant can do: it is what
    // the Connections screen shows (grantedScopes(), never a hardcoded list). No answer = keep.
    const refreshedScopes = body.scope === undefined ? null : grantedScopes(body.scope);
    await withUser(this.deps.db, userId, (tx) =>
      tx.query(
        `update keel.google_connections set access_token_enc = $2, token_key_id = $3, access_token_expires_at = $4::timestamptz,
                scopes = coalesce($5::text[], scopes)
          where user_id = $1 and status = 'active'`,
        [userId, enc, ring.current, expires.toISOString(), refreshedScopes],
      ),
    );
    return body.access_token;
  }

  private async readInbox(
    http: GoogleHttp,
    self: string,
    now: Date,
    cursorIn: number | null,
  ): Promise<{ inbound: InboundEmail[]; cursor: number | null; skippedBeforeMs: number | null }> {
    const horizon = now.getTime() - FIRST_PASS_LOOKBACK_MS;
    const sinceMs = cursorIn ?? horizon;
    const query = encodeURIComponent(`after:${Math.floor(sinceMs / 1000)}`);

    // List ids only (cheap), following nextPageToken up to MAX_LIST_PAGES, newest first. If the walk
    // stops early, `truncated` is true: mail OLDER than everything listed was never listed, and no
    // listed message may carry the cursor past it (ultron V11-6). `bounded` says the page bound
    // stopped it (more than LIST_PAGE * MAX_LIST_PAGES ids newer than the cursor), not a failure.
    const listed: Array<{ id: string }> = [];
    let pageToken: string | undefined;
    let truncated = false;
    let bounded = false;
    for (let page = 0; page < MAX_LIST_PAGES; page++) {
      const list = await http.get<GmailList>(
        `${GMAIL_API}/messages?labelIds=INBOX&maxResults=${LIST_PAGE}&q=${query}${pageToken ? `&pageToken=${encodeURIComponent(pageToken)}` : ""}`,
      );
      if (!list.ok) {
        if (page === 0) return { inbound: [], cursor: cursorIn, skippedBeforeMs: null };
        truncated = true;
        break;
      }
      listed.push(...(list.data.messages ?? []));
      pageToken = list.data.nextPageToken;
      if (!pageToken) break;
      if (page === MAX_LIST_PAGES - 1) {
        truncated = true;
        bounded = true;
      }
    }

    // Oldest first, at most INBOX_PAGE per pass: if the call ceiling or the deadline cuts the pass
    // short it is the NEWEST that wait, so the cursor can still move over an unbroken oldest run.
    // Everything listed but not read now stays newer than the cursor and is read next pass.
    const work = [...listed].reverse().slice(0, INBOX_PAGE);

    // Headers first, for every message in the work set.
    const metas = new Map<string, GmailMessage>();
    await eachLimited(http, work, async ({ id }) => {
      const g = await http.get<GmailMessage>(metaUrl(id));
      if (g.ok) metas.set(id, g.data);
    });

    // Bounded catch-up (ultron R-1). Holding the cursor on a bounded walk is a liveness trap: the
    // backlog newer than the cursor only grows, so the walk is cut again every pass and the newest
    // mail is never read. So when the page bound cut the walk AND the cursor is older than the
    // first-pass horizon (a dead Testing token, a long disconnect, a flood), Keel gives up on mail
    // older than max(horizon, the oldest listed message), records that boundary, and the console
    // says so: a bounded, disclosed loss instead of an unbounded, silent one. Gmail lists newest
    // first, so everything unlisted is older than everything listed and nothing above the floor is
    // skipped. A cursor still inside the horizon is held as before; it ages past it in 3 days at most.
    const catchUp = bounded && cursorIn !== null && cursorIn < horizon;
    let floor = cursorIn ?? 0;
    if (catchUp) {
      const oldestListed = work[0] ? metas.get(work[0].id) : undefined;
      floor = Math.max(horizon, oldestListed ? internalMs(oldestListed) - 1 : horizon);
    }

    // Bodies only for what survives the header triage, oldest first.
    const candidates = work
      .map(({ id }) => metas.get(id))
      .filter((m): m is GmailMessage => m !== undefined && internalMs(m) > floor && triageByMetadata(m, self).candidate);
    const full = new Map<string, GmailMessage>();
    await eachLimited(http, candidates, async (m) => {
      const g = await http.get<GmailMessage>(fullUrl(m.id));
      if (g.ok) full.set(m.id, g.data);
    });

    // The cursor moves past a message only once it is fully handled (dropped on headers, or read),
    // and only across an unbroken run from the oldest: a failed read waits for the next pass.
    const handled = (id: string) => {
      const m = metas.get(id);
      if (!m) return false;
      return !triageByMetadata(m, self).candidate || internalMs(m) <= floor || full.has(id);
    };
    let cursor = catchUp ? floor : cursorIn;
    for (const { id } of work) {
      if (!handled(id)) break;
      cursor = Math.max(cursor ?? 0, internalMs(metas.get(id) as GmailMessage));
    }
    // Cut short and not a catch-up: unlisted mail is older than every listed message, so no listed
    // message may carry the cursor past it. What was read is kept (ingest dedups); the cursor waits.
    // A FIRST pass cut by the bound anchors at its own horizon instead of staying null, so the next
    // pass can catch up rather than re-list a window that rolls forward forever (R-1 trigger b).
    if (truncated && !catchUp) cursor = cursorIn ?? (bounded ? sinceMs : null);

    const inbound: InboundEmail[] = [];
    for (const m of full.values()) {
      const from = parseAddressList(header(m, "From"))[0];
      if (!from) continue;
      const replyTo = parseAddressList(header(m, "Reply-To"))[0]?.email ?? null;
      inbound.push({
        externalId: m.id,
        threadId: m.threadId,
        receivedAt: new Date(internalMs(m) || now.getTime()),
        fromAddr: from.email,
        fromName: from.name,
        subject: header(m, "Subject") ?? "",
        body: extractBody(m.payload),
        participants: participantsOf([m]),
        replyTo: replyTo && replyTo !== from.email ? replyTo : null,
      });
    }
    return { inbound, cursor, skippedBeforeMs: catchUp ? floor : null };
  }

  private async readCalendar(http: GoogleHttp, now: Date): Promise<CalendarEvent[]> {
    const q = new URLSearchParams({
      timeMin: now.toISOString(),
      timeMax: new Date(now.getTime() + CALENDAR_WINDOW_MS).toISOString(),
      singleEvents: "true",
      orderBy: "startTime",
      maxResults: "100",
    });
    const g = await http.get<{ items?: GcalEvent[] }>(`${CALENDAR_API}?${q.toString()}`);
    if (!g.ok) return [];
    return (g.data.items ?? []).map(toCalendarEvent).filter((e): e is CalendarEvent => e !== null);
  }

  private async readSent(
    http: GoogleHttp,
    self: string,
    now: Date,
    withStyleSamples: boolean,
  ): Promise<{ awaiting: AwaitingReply[]; sentMeta: SentMeta[]; sentSamples: SentSample[] }> {
    const empty = { awaiting: [], sentMeta: [], sentSamples: [] };
    const since = Math.floor((now.getTime() - AWAITING_WINDOW_MS) / 1000);
    const list = await http.get<GmailList>(`${GMAIL_API}/messages?labelIds=SENT&maxResults=${SENT_LIST}&q=${encodeURIComponent(`after:${since}`)}`);
    if (!list.ok) return empty;
    const threadIds: string[] = [];
    for (const m of list.data.messages ?? []) if (!threadIds.includes(m.threadId)) threadIds.push(m.threadId);

    const threads: GmailThread[] = [];
    await eachLimited(http, threadIds.slice(0, AWAITING_THREADS), async (tid) => {
      const q = ["From", "To", "Cc", "Reply-To", "Subject"].map((h) => `metadataHeaders=${h}`).join("&");
      const g = await http.get<GmailThread>(`${GMAIL_API}/threads/${encodeURIComponent(tid)}?format=metadata&${q}`);
      if (g.ok) threads.push(g.data);
    });

    // Authorship comes from Gmail's own record that this account sent the message (the SENT label),
    // never from the From header alone, which the sender controls (ultron V11-2). A message forged
    // with the user's address must not become "the user wrote last", a style sample, or a key
    // person's recipient. Spam and trash never count when deciding who wrote last.
    const labels = (m: GmailMessage) => m.labelIds ?? [];
    const fromSelf = (m: GmailMessage) => labels(m).includes("SENT") && parseAddressList(header(m, "From"))[0]?.email === self;
    const sentMeta: SentMeta[] = [];
    const awaitingCandidates: Array<{ last: GmailMessage; to: Party; participants: string[] }> = [];
    for (const t of threads) {
      const ms = (t.messages ?? [])
        .filter((m) => !labels(m).some((l) => l === "SPAM" || l === "TRASH"))
        .sort((a, b) => internalMs(a) - internalMs(b));
      for (const m of ms) {
        if (!fromSelf(m)) continue;
        sentMeta.push({
          externalId: m.id,
          sentAt: new Date(internalMs(m)),
          to: [...parseAddressList(header(m, "To")), ...parseAddressList(header(m, "Cc"))].filter((p) => p.email !== self).slice(0, 20),
          subject: header(m, "Subject") ?? "",
        });
      }
      const last = ms[ms.length - 1];
      // Awaiting: the user wrote last, so nothing inbound came after it.
      if (!last || !fromSelf(last) || internalMs(last) < now.getTime() - AWAITING_WINDOW_MS) continue;
      const to = parseAddressList(header(last, "To")).find((p) => p.email !== self);
      if (!to) continue;
      awaitingCandidates.push({ last, to, participants: participantsOf(ms) });
    }

    // Bodies: the awaiting messages old enough to nudge, and a few recent sends for the style profile.
    const needBody = new Set<string>();
    for (const c of awaitingCandidates) if (now.getTime() - internalMs(c.last) >= NUDGE_AFTER_DAYS * 86_400_000) needBody.add(c.last.id);
    const recentSent = withStyleSamples ? [...sentMeta].sort((a, b) => b.sentAt.getTime() - a.sentAt.getTime()).slice(0, STYLE_SAMPLES) : [];
    for (const s of recentSent) needBody.add(s.externalId);
    const bodies = new Map<string, string>();
    await eachLimited(http, [...needBody], async (id) => {
      const g = await http.get<GmailMessage>(fullUrl(id));
      if (g.ok) bodies.set(id, stripQuoted(extractBody(g.data.payload)));
    });

    const awaiting: AwaitingReply[] = [];
    for (const c of awaitingCandidates) {
      if (now.getTime() - internalMs(c.last) < NUDGE_AFTER_DAYS * 86_400_000) continue;
      const body = bodies.get(c.last.id);
      if (body === undefined) continue;
      awaiting.push({
        externalId: c.last.id,
        threadId: c.last.threadId,
        sentAt: new Date(internalMs(c.last)),
        toAddr: c.to.email,
        toName: c.to.name,
        subject: header(c.last, "Subject") ?? "",
        lastBody: body,
        participants: c.participants,
      });
    }
    const sentSamples: SentSample[] = recentSent
      .filter((s) => bodies.has(s.externalId))
      .map((s) => ({ externalId: s.externalId, sentAt: s.sentAt, body: bodies.get(s.externalId) as string }));
    return { awaiting, sentMeta, sentSamples };
  }
}
