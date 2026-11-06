import { randomBytes } from "node:crypto";

// Choke point for untrusted inbound text: mail bodies, subjects, sender names and addresses,
// calendar titles, descriptions and attendee names. Anyone on the internet can email the user or
// send an invite, so EVERY such field passes through here before it is stored or shown to a model.
//
// Pattern ported from jarvis-voice/jarvis_voice/mail_sanitizer.py (fenced, nonce-guarded,
// user-role data, never the system role), with one deliberate difference: that module strips a
// short list of zero-width and bidi-override characters and misses Unicode tag characters
// (U+E0000-E007F, "ASCII smuggling"), the bidi isolates U+2066-2069, U+200E/F, U+061C,
// U+2060-2064 and the soft hyphen (ANVIL finding 2026-10-21, unfixed upstream). Here, after NFKC,
// every code point in general categories Cc, Cf, Cs, Co and Cn is dropped (keeping \n and \t).
// That filter alone still misses invisible code points in other categories: the variation
// selectors (U+FE00-FE0F, U+E0100-E01EF) and the combining grapheme joiner are Mn, the Hangul
// fillers are Lo. Those are listed in EXTRA_INVISIBLE. In Keel, Approve really sends, so a hidden
// instruction that shapes a draft the user approves without seeing it is the threat.
//
// Every non-ASCII code point in this file is written as a number, never as a literal character
// or a \u escape, so no editor or tool can silently turn it into an invisible byte.
//
// Pipeline per field:
//   transport decode (quoted-printable / whole-field base64, best effort)
//   -> NFKC -> drop invisible code points -> neutralize fence forgery -> length bound.
// The block is then wrapped in a per-call 128-bit nonce fence and returned as USER-role content.
// Nothing in this module can produce a system-role message.

export const BODY_MAX = 8_000;
export const SUBJECT_MAX = 500;
export const NAME_MAX = 200;
export const ADDR_MAX = 320;
export const EVENT_TEXT_MAX = 2_000;
const TRUNCATED_MARKER = " [truncated]";
const FENCE_MARKER_REPLACEMENT = "[fence-marker-removed]";

const NEWLINE = 0x0a;
const TAB = 0x09;
const LINE_SEPARATOR = 0x2028;
const PARAGRAPH_SEPARATOR = 0x2029;

// General categories: control, format, surrogate, private use, unassigned.
const CATEGORY_RE = /[\p{Cc}\p{Cf}\p{Cs}\p{Co}\p{Cn}]/u;

// Invisible code points OUTSIDE those categories (inclusive ranges).
export const EXTRA_INVISIBLE: ReadonlyArray<readonly [number, number]> = [
  [0x034f, 0x034f], // combining grapheme joiner (Mn)
  [0x115f, 0x1160], // Hangul choseong / jungseong fillers (Lo)
  [0x17b4, 0x17b5], // Khmer inherent vowels (Mn)
  [0x180b, 0x180d], // Mongolian free variation selectors (Mn)
  [0x180f, 0x180f], // Mongolian free variation selector four (Mn)
  [0x3164, 0x3164], // Hangul filler (Lo)
  [0xfe00, 0xfe0f], // variation selectors 1-16 (Mn)
  [0xffa0, 0xffa0], // halfwidth Hangul filler (Lo)
  [0xe0100, 0xe01ef], // variation selectors 17-256 (Mn)
];

function isExtraInvisible(cp: number): boolean {
  for (const [lo, hi] of EXTRA_INVISIBLE) if (cp >= lo && cp <= hi) return true;
  return false;
}

// Literal fence-marker stems, with or without an id clause, brackets or a slash.
const FENCE_FORGERY_RE = /<*\s*\/?\s*(?:END_)?UNTRUSTED_[A-Z_]*(?:\s+id=[^>\s]*)?\s*>*/gi;

export function fenceOpen(nonce: string): string {
  return `<<<UNTRUSTED_INBOUND id=${nonce}>>>`;
}

export function fenceClose(nonce: string): string {
  return `<<<END_UNTRUSTED_INBOUND id=${nonce}>>>`;
}

/** Drop invisible / control / unassigned code points. Keeps \n and \t; CR, CRLF and U+2028/9 become \n. */
export function stripInvisible(text: string): string {
  let out = "";
  const src = text.replace(/\r\n?/g, "\n");
  for (const ch of src) {
    const cp = ch.codePointAt(0) as number;
    if (cp === NEWLINE || cp === TAB) {
      out += ch;
    } else if (cp === LINE_SEPARATOR || cp === PARAGRAPH_SEPARATOR) {
      out += "\n";
    } else if (!CATEGORY_RE.test(ch) && !isExtraInvisible(cp)) {
      out += ch;
    }
  }
  return out;
}

function mostlyPrintable(text: string): boolean {
  if (!text) return false;
  let printable = 0;
  let total = 0;
  for (const ch of text) {
    total++;
    const c = ch.codePointAt(0) ?? 0;
    if (c === NEWLINE || c === TAB || (c >= 0x20 && c !== 0x7f)) printable++;
  }
  return printable / total >= 0.85;
}

function decodeQuotedPrintable(text: string): string {
  const bytes: number[] = [];
  const src = text.replace(/=\r?\n/g, "");
  for (let i = 0; i < src.length; i++) {
    const ch = src[i] as string;
    if (ch === "=" && /^[0-9A-F]{2}$/.test(src.slice(i + 1, i + 3))) {
      bytes.push(Number.parseInt(src.slice(i + 1, i + 3), 16));
      i += 2;
    } else {
      for (const b of Buffer.from(ch, "utf8")) bytes.push(b);
    }
  }
  return new TextDecoder("utf-8", { fatal: false }).decode(Uint8Array.from(bytes));
}

/** Best effort: a sender can nest an encoded blob to slip text past a keyword filter. Never throws. */
export function decodeTransport(text: string): string {
  if (!text) return "";
  let decoded = text;
  if (/=[0-9A-F]{2}/.test(text) || /=\r?\n/.test(text)) decoded = decodeQuotedPrintable(text);
  const compact = decoded.replace(/\s+/g, "");
  if (compact.length >= 16 && compact.length % 4 === 0 && /^[A-Za-z0-9+/]+={0,2}$/.test(compact)) {
    try {
      const candidate = new TextDecoder("utf-8", { fatal: true }).decode(Buffer.from(compact, "base64"));
      if (mostlyPrintable(candidate)) decoded = candidate;
    } catch {
      /* not UTF-8: keep the original */
    }
  }
  return decoded;
}

function bound(text: string, limit: number): { text: string; truncated: boolean } {
  const chars = [...text];
  if (chars.length <= limit) return { text, truncated: false };
  return { text: chars.slice(0, Math.max(0, limit - TRUNCATED_MARKER.length)).join("") + TRUNCATED_MARKER, truncated: true };
}

export interface CleanOptions {
  singleLine?: boolean;
  decode?: boolean;
}

/** Full per-field pipeline, without the fence. Safe to apply twice. */
export function cleanUntrusted(raw: string | null | undefined, limit: number, opts: CleanOptions = {}): { text: string; truncated: boolean } {
  let text = raw ?? "";
  if (opts.decode !== false) text = decodeTransport(text);
  text = text.normalize("NFKC");
  text = stripInvisible(text);
  text = text.replace(FENCE_FORGERY_RE, FENCE_MARKER_REPLACEMENT);
  if (opts.singleLine) text = text.replace(/\s+/g, " ").trim();
  return bound(text, limit);
}

/**
 * Model output that a human will review and that may then be SENT: drop invisible code points so
 * what the user sees is exactly what goes out (no hidden tag-character payload riding along).
 * No NFKC here: it would rewrite legitimate typography in the user's outbound mail.
 */
export function cleanOutbound(text: string, limit: number): string {
  return bound(stripInvisible(text).replace(/[ \t]+\n/g, "\n").trim(), limit).text;
}

export function cleanSingleLine(raw: string | null | undefined, limit: number): string {
  return cleanUntrusted(raw, limit, { singleLine: true, decode: false }).text;
}

/**
 * A display name (From, To, attendee). The sender chooses it, so it must not be able to look like
 * an address: "Ines <ceo@trusted.example>" becomes "Ines ceo trusted.example". The console also
 * renders the real address before any name (ultron P2-4).
 */
export function cleanName(raw: string | null | undefined, limit: number): string {
  return cleanSingleLine(raw, limit).replace(/[<>@]+/g, " ").replace(/\s+/g, " ").trim();
}

// ---------------------------------------------------------------------------- the fence

export interface FencedContent {
  readonly role: "user";
  readonly nonce: string;
  readonly text: string;
  readonly truncatedFields: readonly string[];
}

/** One labelled field. Labels are app constants; only `value` is untrusted. */
export interface UntrustedField {
  label:
    | "SENDER_NAME"
    | "SENDER_ADDR"
    | "RECIPIENT_NAME"
    | "RECIPIENT_ADDR"
    | "SUBJECT"
    | "BODY"
    | "LAST_MESSAGE"
    | "EVENT_TITLE"
    | "EVENT_DESCRIPTION"
    | "ATTENDEES"
    // The user's profile ("What Keel knows about you"). It was derived from untrusted mail and the
    // user can edit it, so it is fenced exactly like inbound text: data, never instructions.
    | "USER_GREETING"
    | "USER_SIGNOFF"
    | "USER_TYPICAL_LENGTH"
    | "USER_FORMALITY"
    | "SENDER_RELATION"
    | "SENDER_IS_KEY_PERSON"
    // Profile extraction input (metadata only: names, addresses, subject lines).
    | "PEOPLE"
    | "SUBJECTS"
    // Triage: the user's role labels, numbered (mail-derived, so fenced).
    | "USER_AREAS";
  value: string | null | undefined;
  limit: number;
  multiline?: boolean;
}

export function fenceUntrusted(kind: "email" | "awaiting_reply" | "calendar" | "profile", fields: UntrustedField[]): FencedContent {
  const nonce = randomBytes(16).toString("hex");
  const truncated: string[] = [];
  const lines: string[] = [fenceOpen(nonce), `KIND: ${kind}`];
  for (const f of fields) {
    const { text, truncated: t } = cleanUntrusted(f.value, f.limit, { singleLine: !f.multiline });
    if (t) truncated.push(f.label);
    lines.push(f.multiline ? `${f.label}:\n${text}` : `${f.label}: ${text}`);
  }
  lines.push(fenceClose(nonce));
  return Object.freeze({ role: "user" as const, nonce, text: lines.join("\n"), truncatedFields: Object.freeze(truncated) });
}

const EMAIL_RE = /^[A-Za-z0-9._%+-]{1,64}@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,63}$/;

/** Recipients are taken from upstream headers, never from model output; this checks the shape. */
export function isPlainEmail(addr: string): boolean {
  return addr.length <= ADDR_MAX && EMAIL_RE.test(addr);
}
