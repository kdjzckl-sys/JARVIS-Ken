import type { DecisionKind, DecisionView, LoopTab, Party, ProfileFactView } from "./types";

// "Still open in your head" (ANGLE-2026-11-06 change 2): every pending decision grouped under one of
// the user's roles from "What Keel knows about you". Pure, no I/O, no model call.
//
// The mapping, in order, first hit wins:
//   1. CODE: the decision's counterpart (the draft's recipients, which come from the thread's own
//      headers or the event's attendees, never from a model) -> that person's relation fact
//      ("investor", "candidate") -> the role whose words or lexicon contain it.
//   2. FALLBACK: the triage step's roleHint, a role key chosen at triage time from a code-built
//      numbered list (no new model call: it is one more field of the existing triage output). A hint
//      that no longer names one of the user's roles (the user deleted it) is ignored.
//   3. "Everything else".
// A user with no roles yet (a new account, or the fixture user) gets the tabs by kind instead.

export const OTHER_KEY = "other";
export const OTHER_LABEL = "Everything else";
/** Role keys are slugs (lib/profile/derive.ts slug()); anything else is never used as a key. */
const ROLE_KEY_RE = /^[a-z0-9][a-z0-9-]{0,39}$/;
const MAX_ROLES = 6;

export interface RoleRef {
  key: string;
  label: string;
}

/**
 * Canonical areas and the words that point at them. The profile prompt prefers fundraise, team, cash
 * and hiring; a user's own role ("Fundraising", "Raise") picks up an area's words when its label
 * shares one with that area.
 */
export const ROLE_LEXICON: Record<string, readonly string[]> = {
  fundraise: ["fundraise", "fundraising", "raise", "raising", "investor", "investment", "angel", "vc", "venture", "lp", "fund", "board", "seed"],
  team: ["team", "teammate", "founder", "cofounder", "colleague", "employee", "engineer", "designer", "staff", "contractor", "manager"],
  cash: ["cash", "finance", "financial", "accountant", "accounting", "bookkeeper", "bookkeeping", "bank", "banker", "cfo", "tax", "payroll", "invoice", "billing", "vendor", "supplier", "payment", "expense"],
  hiring: ["hiring", "hire", "recruiting", "recruiter", "recruitment", "candidate", "applicant", "interview", "talent"],
  customers: ["customer", "client", "buyer", "prospect", "sale", "user"],
  legal: ["legal", "lawyer", "attorney", "counsel"],
};

const STOP = new Set(["my", "our", "the", "a", "an", "of", "at", "and", "to", "from", "for", "in", "on", "with", "co"]);

/** Lowercase letter/digit words, plural "s" folded, stop words dropped. */
export function words(text: string): string[] {
  return text
    .toLowerCase()
    .normalize("NFKD")
    .split(/[^a-z0-9]+/)
    .filter((w) => w && !STOP.has(w))
    .map((w) => (w.length > 3 && w.endsWith("s") && !w.endsWith("ss") ? w.slice(0, -1) : w));
}

const LEXICON_WORDS: Array<[string, Set<string>]> = Object.entries(ROLE_LEXICON).map(([k, ws]) => [k, new Set(ws.flatMap(words))]);

/** Every word that points at a role: its own label's words, plus the lexicon area(s) the label hits. */
export function roleTerms(role: RoleRef): Set<string> {
  const own = new Set([...words(role.label), ...words(role.key)]);
  const out = new Set(own);
  for (const [area, ws] of LEXICON_WORDS) {
    if (own.has(area) || [...own].some((w) => ws.has(w))) for (const w of ws) out.add(w);
  }
  return out;
}

/** The user's roles from their profile facts, in profile order, keys checked. */
export function roleRefs(facts: readonly ProfileFactView[]): RoleRef[] {
  const out: RoleRef[] = [];
  for (const f of facts) {
    if (f.kind !== "role" || !ROLE_KEY_RE.test(f.key) || out.some((r) => r.key === f.key)) continue;
    const label = typeof f.value.label === "string" && f.value.label.trim() ? f.value.label.trim() : f.key;
    out.push({ key: f.key, label });
    if (out.length >= MAX_ROLES) break;
  }
  return out;
}

/** address (lowercase) -> relation, from person facts. */
export function relationsByAddress(facts: readonly ProfileFactView[]): Map<string, string> {
  const m = new Map<string, string>();
  for (const f of facts) {
    if (f.kind !== "person" || typeof f.value.relation !== "string" || !f.value.relation.trim()) continue;
    m.set(f.key.toLowerCase(), f.value.relation);
  }
  return m;
}

/** The first role a relation points at, or null. Deterministic: roles are tried in profile order. */
export function roleForRelation(relation: string, roles: readonly RoleRef[]): RoleRef | null {
  const rel = words(relation);
  if (rel.length === 0) return null;
  for (const r of roles) {
    const terms = roleTerms(r);
    if (rel.some((w) => terms.has(w))) return r;
  }
  return null;
}

function recipients(d: DecisionView): Party[] {
  return d.draft.kind === "calendar_move" ? d.draft.notify.to : d.draft.to;
}

export type RoleVia = "relation" | "hint" | "none";

export function assignRole(
  d: DecisionView,
  roles: readonly RoleRef[],
  relations: ReadonlyMap<string, string>,
): { key: string; via: RoleVia } {
  for (const p of recipients(d)) {
    const rel = relations.get(p.email.toLowerCase());
    const r = rel ? roleForRelation(rel, roles) : null;
    if (r) return { key: r.key, via: "relation" };
  }
  const hint = d.context.roleHint;
  if (typeof hint === "string" && roles.some((r) => r.key === hint)) return { key: hint, via: "hint" };
  return { key: OTHER_KEY, via: "none" };
}

/** When the loop started: the mail's own time, else when Keel drafted it. */
function startOf(d: DecisionView): number {
  const t = Date.parse(d.context.occurredAt);
  return Number.isFinite(t) ? t : Date.parse(d.createdAt);
}

const KIND_TABS: Array<{ kind: DecisionKind; label: string }> = [
  { kind: "reply", label: "Replies" },
  { kind: "calendar_move", label: "Calendar" },
  { kind: "nudge", label: "Follow-ups" },
];

/**
 * The tab strip. Tabs follow the user's role order, "Everything else" last; a tab with nothing in
 * it is not listed. Every pending decision is in exactly one tab, and ids keep queue order.
 */
export function groupLoops(pending: readonly DecisionView[], facts: readonly ProfileFactView[], now: Date): LoopTab[] {
  const roles = roleRefs(facts);
  const relations = relationsByAddress(facts);
  const order: Array<{ key: string; label: string }> =
    roles.length > 0
      ? [...roles, { key: OTHER_KEY, label: OTHER_LABEL }]
      : KIND_TABS.map((k) => ({ key: `kind:${k.kind}`, label: k.label }));
  const keyOf = (d: DecisionView) => (roles.length > 0 ? assignRole(d, roles, relations).key : `kind:${d.kind}`);
  const buckets = new Map<string, DecisionView[]>();
  for (const d of pending) {
    const k = keyOf(d);
    buckets.set(k, [...(buckets.get(k) ?? []), d]);
  }
  const out: LoopTab[] = [];
  for (const t of order) {
    const ds = buckets.get(t.key);
    if (!ds?.length) continue;
    const oldest = Math.min(...ds.map(startOf));
    out.push({
      key: t.key,
      label: t.label,
      count: ds.length,
      oldestDays: Math.max(0, Math.floor((now.getTime() - oldest) / 86_400_000)),
      ids: ds.map((d) => d.id),
    });
  }
  return out;
}
