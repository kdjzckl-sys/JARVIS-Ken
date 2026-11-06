import { z } from "zod";
import { fingerprint } from "../crypto/tokens";
import { type Db, type Queryable, isUuid, withUser } from "../db/client";
import type { ProfileHints } from "../model/prompts";
import { cleanName, cleanSingleLine } from "../sanitize/untrusted";
import { type RoleRef, roleRefs } from "../loops";
import type { ProfileFactView, ProfileKind } from "../types";
import { type NewFact, cleanLabel } from "./derive";

// Storage for "What Keel knows about you". Everything runs as keel_user under RLS: a user reads,
// edits and deletes only their own facts. A pass never overwrites a fact the user edited, and
// never learns back a fact the user deleted (profile_suppressions holds only a keyed HMAC of its key).

/** A full refresh (people, roles, style, commitments) runs at most this often per user. */
export const REFRESH_EVERY_MS = 20 * 3_600_000;

interface FactRow {
  id: string;
  kind: ProfileKind;
  fact_key: string;
  value: Record<string, unknown>;
  source_kind: ProfileFactView["sourceKind"];
  source_ids: string[];
  user_edited: boolean;
  observed_at: Date | string;
}

/** The stored fingerprint of a fact's key: HMAC-SHA256 under the server's fingerprint key (ultron V11-9). */
function suppressionKey(fpKey: Uint8Array, kind: string, key: string): Buffer {
  return fingerprint(fpKey, kind, key);
}

function toView(r: FactRow): ProfileFactView {
  return {
    id: r.id,
    kind: r.kind,
    key: r.fact_key,
    value: r.value,
    sourceKind: r.source_kind,
    sourceIds: r.source_ids,
    userEdited: r.user_edited,
    observedAt: new Date(r.observed_at).toISOString(),
  };
}

export async function listFactsTx(tx: Queryable, userId: string): Promise<ProfileFactView[]> {
  const r = await tx.query<FactRow>(
    `select id, kind, fact_key, value, source_kind, source_ids, user_edited, observed_at
       from keel.profile_facts where user_id = $1
      order by kind, (value->>'interactions')::int desc nulls last, fact_key`,
    [userId],
  );
  return r.rows.map(toView);
}

export async function listFacts(db: Db, userId: string): Promise<ProfileFactView[]> {
  return withUser(db, userId, (tx) => listFactsTx(tx, userId));
}

/** Insert or refresh derived facts. Suppressed keys are skipped; user-edited facts are left alone. */
export async function upsertFacts(tx: Queryable, userId: string, facts: NewFact[], fpKey: Uint8Array): Promise<number> {
  if (facts.length === 0) return 0;
  const sup = await tx.query<{ kind: string; key_sha256: Uint8Array }>(
    "select kind, key_sha256 from keel.profile_suppressions where user_id = $1",
    [userId],
  );
  const suppressed = new Set(sup.rows.map((s) => `${s.kind}:${Buffer.from(s.key_sha256).toString("hex")}`));
  let n = 0;
  for (const f of facts) {
    if (suppressed.has(`${f.kind}:${suppressionKey(fpKey, f.kind, f.key).toString("hex")}`)) continue;
    const r = await tx.query(
      `insert into keel.profile_facts (user_id, kind, fact_key, value, source_kind, source_ids, observed_at)
       values ($1, $2, $3, $4::jsonb, $5, $6, $7::timestamptz)
       on conflict (user_id, kind, fact_key) do update set
         value = excluded.value, source_kind = excluded.source_kind, source_ids = excluded.source_ids, observed_at = excluded.observed_at
       where keel.profile_facts.user_edited = false
       returning id`,
      [userId, f.kind, f.key.slice(0, 400), JSON.stringify(f.value), f.sourceKind, f.sourceIds.slice(0, 20), f.observedAt.toISOString()],
    );
    n += r.rows.length;
  }
  return n;
}

export async function refreshDue(tx: Queryable, userId: string, now: Date): Promise<boolean> {
  const r = await tx.query<{ refreshed_at: Date | string | null }>("select refreshed_at from keel.profile_state where user_id = $1", [userId]);
  const at = r.rows[0]?.refreshed_at;
  return !at || now.getTime() - new Date(at).getTime() >= REFRESH_EVERY_MS;
}

export async function markRefreshed(tx: Queryable, userId: string, now: Date): Promise<void> {
  await tx.query(
    `insert into keel.profile_state (user_id, refreshed_at) values ($1, $2::timestamptz)
     on conflict (user_id) do update set refreshed_at = excluded.refreshed_at`,
    [userId, now.toISOString()],
  );
}

/**
 * Claim the one onboarding pass (ultron V11-10). True for exactly one caller per user: the row is
 * written only while onboarded_at is still null, so a second request, or a retry after the first
 * one died inside maxDuration, gets false. Claim BEFORE the pass, never after it.
 */
export async function claimOnboarding(db: Db, userId: string, now: Date): Promise<boolean> {
  const r = await withUser(db, userId, (tx) =>
    tx.query<{ user_id: string }>(
      `insert into keel.profile_state (user_id, onboarded_at) values ($1, $2::timestamptz)
       on conflict (user_id) do update set onboarded_at = excluded.onboarded_at
       where keel.profile_state.onboarded_at is null
       returning user_id`,
      [userId, now.toISOString()],
    ),
  );
  return r.rows.length === 1;
}

/** Mark a user onboarded if not already (first write wins). */
export async function markOnboarded(db: Db, userId: string, now: Date): Promise<void> {
  await claimOnboarding(db, userId, now);
}

/** What a draft may use. Style for every draft; the sender's relation for the draft to them. */
export interface DraftProfile {
  style: Omit<ProfileHints, "senderRelation" | "senderIsKeyPerson">;
  people: Map<string, { relation: string | null }>;
  /** The user's roles (areas of work), in profile order: the triage step may tag mail with one of these keys. */
  roles: RoleRef[];
}

export function draftProfile(facts: ProfileFactView[]): DraftProfile {
  const style: DraftProfile["style"] = {};
  const people = new Map<string, { relation: string | null }>();
  const roles = roleRefs(facts);
  for (const f of facts) {
    const text = typeof f.value.text === "string" ? f.value.text : null;
    if (f.kind === "style" && text) {
      if (f.key === "greeting") style.greeting = text;
      else if (f.key === "signoff") style.signoff = text;
      else if (f.key === "length") style.typicalLength = text;
      else if (f.key === "formality") style.formality = text;
    } else if (f.kind === "person") {
      people.set(f.key, { relation: typeof f.value.relation === "string" ? f.value.relation : null });
    }
  }
  return { style, people, roles };
}

export function hintsFor(p: DraftProfile | null, addr: string): ProfileHints | undefined {
  if (!p) return undefined;
  const person = p.people.get(addr.toLowerCase());
  return { ...p.style, senderRelation: person?.relation ?? null, senderIsKeyPerson: !!person };
}

// ---------------------------------------------------------------------------- edit + delete (the profile page)

const Text = (max: number) => z.string().trim().min(1).max(max);
export const FactEdit = {
  person: z.strictObject({ name: Text(120).nullable(), relation: Text(60).nullable() }),
  role: z.strictObject({ label: Text(40) }),
  style: z.strictObject({ text: Text(200) }),
  commitment: z.strictObject({ title: Text(120), when: Text(80) }),
} as const;

export type EditResult = { ok: true; fact: ProfileFactView } | { ok: false; code: "not_found" | "bad_request" };

/** The user's own words replace the derived ones. Cleaned like any text a model will see (fenced, as data). */
export async function editFact(db: Db, userId: string, factId: unknown, patch: unknown): Promise<EditResult> {
  if (!isUuid(factId)) return { ok: false, code: "not_found" };
  return withUser(db, userId, async (tx) => {
    const cur = (await tx.query<FactRow>("select id, kind, fact_key, value, source_kind, source_ids, user_edited, observed_at from keel.profile_facts where id = $1 and user_id = $2 for update", [factId, userId])).rows[0];
    if (!cur) return { ok: false as const, code: "not_found" as const };
    const parsed = FactEdit[cur.kind].safeParse(patch);
    if (!parsed.success) return { ok: false as const, code: "bad_request" as const };
    const v = parsed.data as Record<string, string | null>;
    const cleaned: Record<string, unknown> = { ...cur.value };
    for (const [k, raw] of Object.entries(v)) {
      if (raw === null) cleaned[k] = null;
      else if (k === "name") cleaned[k] = cleanName(raw, 120) || null;
      else if (k === "relation" || k === "label") cleaned[k] = cleanLabel(raw, k === "label" ? 40 : 60);
      else if (k === "text" && cur.fact_key === "signoff") cleaned[k] = raw.replace(/\r\n?/g, "\n").split("\n").map((l) => cleanSingleLine(l, 80)).filter(Boolean).slice(0, 3).join("\n");
      else cleaned[k] = cleanSingleLine(raw, 200);
    }
    const r = await tx.query<FactRow>(
      `update keel.profile_facts set value = $3::jsonb, user_edited = true
        where id = $1 and user_id = $2
        returning id, kind, fact_key, value, source_kind, source_ids, user_edited, observed_at`,
      [factId, userId, JSON.stringify(cleaned)],
    );
    return { ok: true as const, fact: toView(r.rows[0]!) };
  });
}

/** Gone, and not learned back: only a hash of the fact's key is kept. */
export async function deleteFact(db: Db, userId: string, factId: unknown, fpKey: Uint8Array): Promise<boolean> {
  if (!isUuid(factId)) return false;
  return withUser(db, userId, async (tx) => {
    const r = await tx.query<{ kind: string; fact_key: string }>(
      "delete from keel.profile_facts where id = $1 and user_id = $2 returning kind, fact_key",
      [factId, userId],
    );
    const row = r.rows[0];
    if (!row) return false;
    await tx.query(
      "insert into keel.profile_suppressions (user_id, kind, key_sha256) values ($1, $2, $3) on conflict do nothing",
      [userId, row.kind, suppressionKey(fpKey, row.kind, row.fact_key)],
    );
    return true;
  });
}
