import { containsLink } from "../claims";
import type { CalendarEvent, SentMeta, SentSample } from "../connectors/types";
import type { ProfileOutput } from "../model/run";
import { cleanName, cleanSingleLine, isPlainEmail } from "../sanitize/untrusted";
import { formatClock, zonedParts } from "../time";
import { isCommitment } from "../worker/calendar";

// "What Keel knows about you", derived ONLY from what the user connected: their inbound mail's
// headers (as already stored), their own sent mail, and their own calendar. Pure functions: no I/O.
// What comes out is a short derived fact with the ids it came from, never a raw body.
//
//   people       interaction frequency and recency, from headers; how they relate, from one
//                batched model call over names, addresses and subject lines
//   roles        the areas the mail is about, from the same call
//   style        greeting, sign-off, typical length, formality: from the user's SENT mail only
//   commitments  recurring events the user organizes or accepted

export interface NewFact {
  kind: "person" | "role" | "style" | "commitment";
  key: string;
  value: Record<string, unknown>;
  sourceKind: "gmail" | "gcal" | "fixture";
  sourceIds: string[];
  observedAt: Date;
}

export interface InboundSignal {
  addr: string;
  name: string | null;
  subject: string | null;
  at: Date;
  externalId: string;
}

export interface PersonTally {
  address: string;
  name: string | null;
  inbound: number;
  sent: number;
  lastAt: Date;
  subjects: string[];
  sourceIds: string[];
}

const KEY_PEOPLE = 12;

/** Who matters, by interaction: a message from them counts 1, a message the user sent them counts 2. */
export function tallyPeople(inbound: InboundSignal[], sent: SentMeta[], self: string): PersonTally[] {
  const by = new Map<string, PersonTally>();
  const touch = (addr: string, name: string | null, at: Date, subject: string | null, id: string, weight: "inbound" | "sent") => {
    const a = addr.trim().toLowerCase();
    if (!isPlainEmail(a) || a === self) return;
    const t = by.get(a) ?? { address: a, name: null, inbound: 0, sent: 0, lastAt: at, subjects: [], sourceIds: [] };
    t[weight]++;
    if (at > t.lastAt) t.lastAt = at;
    const n = cleanName(name, 120);
    if (n && !t.name) t.name = n;
    const s = cleanSingleLine(subject, 160);
    if (s && t.subjects.length < 3 && !t.subjects.includes(s)) t.subjects.push(s);
    if (t.sourceIds.length < 5 && !t.sourceIds.includes(id)) t.sourceIds.push(id);
    by.set(a, t);
  };
  for (const m of inbound) touch(m.addr, m.name, m.at, m.subject, m.externalId, "inbound");
  for (const m of sent) for (const p of m.to) touch(p.email, p.name, m.sentAt, m.subject, m.externalId, "sent");
  return [...by.values()]
    .filter((t) => t.sent > 0 || t.inbound >= 2)
    .sort((x, y) => y.inbound + 2 * y.sent - (x.inbound + 2 * x.sent) || y.lastAt.getTime() - x.lastAt.getTime())
    .slice(0, KEY_PEOPLE);
}

/** A relation or role from the model is shown to the user and fenced into drafts: keep it short and plain. */
export function cleanLabel(raw: string, max: number): string | null {
  const s = cleanSingleLine(raw, max).replace(/[<>@"]/g, "").trim();
  if (!s || containsLink(s) || /\d{3,}/.test(s)) return null;
  return s;
}

export const RELATION_MAX_CHARS = 40;
export const RELATION_MAX_WORDS = 6;

/**
 * A relation the MODEL derived ("my accountant", "co-founder"). One batched call reads everyone's
 * headers, so one sender's text could shape another person's standing label, which rides every
 * draft to them (ultron V11-5). So the shape is enforced in code, not asked for in the prompt:
 * letters, marks, spaces, apostrophes and hyphens only; at most 6 words and 40 characters, judged
 * BEFORE any truncation. The user's own edits (repo.ts) keep the looser cleanLabel.
 */
export function cleanRelation(raw: string): string | null {
  const whole = cleanSingleLine(raw, 400).replace(/[<>@"]/g, "").trim();
  if (whole.length > RELATION_MAX_CHARS || whole.split(/ +/).length > RELATION_MAX_WORDS) return null;
  if (!/^\p{L}[\p{L}\p{M}' -]*$/u.test(whole)) return null;
  return cleanLabel(whole, RELATION_MAX_CHARS);
}

export function personFacts(people: PersonTally[], model: ProfileOutput | null, sourceKind: NewFact["sourceKind"], now: Date): NewFact[] {
  const relations = new Map<string, string>();
  for (const r of model?.relations ?? []) {
    const a = r.address.trim().toLowerCase();
    const label = cleanRelation(r.relation);
    // Only someone actually in the input can get a relation: the model can't add a person.
    if (label && people.some((p) => p.address === a)) relations.set(a, label);
  }
  return people.map((p) => ({
    kind: "person" as const,
    key: p.address,
    value: {
      name: p.name,
      address: p.address,
      relation: relations.get(p.address) ?? null,
      interactions: p.inbound + p.sent,
      lastAt: p.lastAt.toISOString(),
    },
    sourceKind,
    sourceIds: p.sourceIds,
    observedAt: now,
  }));
}

export function slug(label: string): string {
  return label
    .toLowerCase()
    .normalize("NFKD")
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-+|-+$/g, "")
    .slice(0, 40);
}

export function roleFacts(model: ProfileOutput | null, sourceIds: string[], sourceKind: NewFact["sourceKind"], now: Date): NewFact[] {
  const out: NewFact[] = [];
  for (const r of model?.roles ?? []) {
    const label = cleanLabel(r.label, 40);
    const key = label ? slug(label) : "";
    if (!label || !key || out.some((f) => f.key === key)) continue;
    out.push({ kind: "role", key, value: { label }, sourceKind, sourceIds: sourceIds.slice(0, 10), observedAt: now });
    if (out.length >= 6) break;
  }
  return out;
}

const GREETING_RE = /^(hi|hey|hello|dear|morning|good morning|hiya|yo)\b/i;
const SIGNOFF_RE = /^(thanks|thank you|thanks so much|many thanks|best|best regards|kind regards|regards|warm regards|warmly|cheers|talk soon|sincerely|all the best)[,.!]?$/i;

function mostCommon(xs: string[]): string | null {
  const counts = new Map<string, number>();
  for (const x of xs) counts.set(x, (counts.get(x) ?? 0) + 1);
  let best: string | null = null;
  let n = 0;
  for (const [k, v] of counts) if (v > n) [best, n] = [k, v];
  return best;
}

/** Greeting, sign-off, typical length and formality, from the user's own sent text. Code, not a model. */
export function styleFacts(samples: SentSample[], sourceKind: NewFact["sourceKind"], now: Date): NewFact[] {
  const usable = samples.filter((s) => s.body.trim().length > 0).slice(0, 10);
  if (usable.length === 0) return [];
  const ids = usable.map((s) => s.externalId).slice(0, 10);
  const greetings: string[] = [];
  const signoffs: string[] = [];
  const words: number[] = [];
  for (const s of usable) {
    const lines = s.body
      .split("\n")
      .map((l) => l.trim())
      .filter(Boolean);
    const first = lines[0] ?? "";
    const g = GREETING_RE.exec(first);
    if (g) greetings.push((g[1] as string).replace(/^\w/, (c) => c.toUpperCase()));
    // A sign-off line, then (optionally) a short name line after it.
    for (let i = lines.length - 1; i >= Math.max(0, lines.length - 3); i--) {
      if (SIGNOFF_RE.test(lines[i] as string)) {
        const tail = lines.slice(i + 1).filter((l) => /^[\p{L}][\p{L} .'-]{0,30}$/u.test(l));
        signoffs.push([lines[i] as string, ...tail.slice(0, 1)].join("\n"));
        break;
      }
    }
    words.push(s.body.split(/\s+/).filter(Boolean).length);
  }
  const out: NewFact[] = [];
  const fact = (key: string, text: string) => out.push({ kind: "style", key, value: { text }, sourceKind, sourceIds: ids, observedAt: now });
  const g = mostCommon(greetings);
  if (g) fact("greeting", g);
  const so = mostCommon(signoffs);
  if (so) fact("signoff", so);
  const sorted = [...words].sort((a, b) => a - b);
  const median = sorted[Math.floor(sorted.length / 2)] ?? 0;
  if (median > 0) fact("length", median <= 40 ? `short, about ${median} words` : median <= 120 ? `medium, about ${median} words` : `long, about ${median} words`);
  const formalHits = greetings.filter((x) => x === "Dear").length + signoffs.filter((x) => /regards|sincerely/i.test(x)).length;
  const casualHits = greetings.filter((x) => /^(Hey|Hiya|Yo)$/.test(x)).length + signoffs.filter((x) => /cheers|talk soon/i.test(x)).length;
  fact("formality", formalHits > casualHits ? "formal" : casualHits > formalHits ? "casual" : "neutral");
  return out;
}

const WEEKDAYS = ["Sundays", "Mondays", "Tuesdays", "Wednesdays", "Thursdays", "Fridays", "Saturdays"];

/** Recurring meetings the user organizes or accepted. */
export function commitmentFacts(events: CalendarEvent[], tz: string, sourceKind: NewFact["sourceKind"], now: Date): NewFact[] {
  const out = new Map<string, NewFact>();
  for (const e of events) {
    if (!e.recurringEventId || !isCommitment(e) || out.has(e.recurringEventId)) continue;
    const p = zonedParts(e.start, tz);
    const wd = new Date(Date.UTC(p.year, p.month - 1, p.day)).getUTCDay();
    out.set(e.recurringEventId, {
      kind: "commitment",
      key: cleanSingleLine(e.recurringEventId, 200),
      value: { title: cleanSingleLine(e.title, 120), when: `${WEEKDAYS[wd]} at ${formatClock(e.start, tz)}` },
      sourceKind,
      sourceIds: [cleanSingleLine(e.externalId, 200)],
      observedAt: now,
    });
  }
  return [...out.values()];
}
