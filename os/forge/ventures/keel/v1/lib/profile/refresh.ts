import type { ConnectorSnapshot } from "../connectors/types";
import { type Db, withUser } from "../db/client";
import { type PromptContext, profileExtractRequest } from "../model/prompts";
import type { ModelRequest } from "../model/types";
import type { ProfileOutput } from "../model/run";
import {
  type InboundSignal,
  type NewFact,
  type PersonTally,
  commitmentFacts,
  personFacts,
  roleFacts,
  styleFacts,
  tallyPeople,
} from "./derive";
import { markRefreshed, upsertFacts } from "./repo";

// One profile refresh, in two halves so drafting keeps priority:
//   derived  code only (key-people tallies, writing style from SENT mail, recurring commitments),
//            before drafting, so today's drafts already use the user's own greeting and sign-off;
//   model    ONE batched call (how each key person relates, which areas the mail is about), over
//            names, addresses and subject lines only, never a body. It runs through the pass's
//            budgeted call(), so its cost is logged per user per day like every other call.

export interface DerivedProfile {
  people: PersonTally[];
  subjects: string[];
  sourceIds: string[];
}

const INBOUND_WINDOW = "90 days";

export async function refreshDerived(
  db: Db,
  user: { id: string; email: string; timezone: string },
  snap: ConnectorSnapshot,
  now: Date,
  source: "fixture" | "google",
  fpKey: Uint8Array,
): Promise<DerivedProfile> {
  const mailKind = source === "fixture" ? "fixture" : "gmail";
  const calKind = source === "fixture" ? "fixture" : "gcal";
  return withUser(db, user.id, async (tx) => {
    // Headers already stored at ingest (they outlive the purged bodies): who wrote, about what, when.
    const r = await tx.query<{ external_id: string; counterpart_addr: string | null; counterpart_name: string | null; subject: string | null; occurred_at: Date | string }>(
      `select external_id, counterpart_addr, counterpart_name, subject, occurred_at
         from keel.inbox_items
        where user_id = $1 and kind = 'email_in' and occurred_at > $2::timestamptz - $3::interval
        order by occurred_at desc
        limit 500`,
      [user.id, now.toISOString(), INBOUND_WINDOW],
    );
    const inbound: InboundSignal[] = r.rows
      .filter((x) => x.counterpart_addr)
      .map((x) => ({ addr: x.counterpart_addr as string, name: x.counterpart_name, subject: x.subject, at: new Date(x.occurred_at), externalId: x.external_id }));
    const sent = snap.sentMeta ?? [];
    const people = tallyPeople(inbound, sent, user.email.toLowerCase());

    const facts: NewFact[] = [
      ...personFacts(people, null, mailKind, now),
      ...styleFacts(snap.sentSamples ?? [], mailKind, now),
      ...commitmentFacts(snap.events, user.timezone, calKind, now),
    ];
    await upsertPreservingRelations(tx, user.id, facts, fpKey);

    const subjects = [...inbound.map((x) => x.subject ?? ""), ...sent.map((s) => s.subject)].filter(Boolean).slice(0, 40);
    const sourceIds = [...inbound.map((x) => x.externalId), ...sent.map((s) => s.externalId)].slice(0, 10);
    return { people, subjects, sourceIds };
  });
}

/** A code-only refresh must not wipe a relation the model found earlier. */
async function upsertPreservingRelations(tx: Parameters<typeof upsertFacts>[0], userId: string, facts: NewFact[], fpKey: Uint8Array): Promise<void> {
  const keys = facts.filter((f) => f.kind === "person").map((f) => f.key);
  if (keys.length > 0) {
    const prior = await tx.query<{ fact_key: string; relation: string | null }>(
      "select fact_key, value->>'relation' as relation from keel.profile_facts where user_id = $1 and kind = 'person' and fact_key = any($2::text[])",
      [userId, keys],
    );
    const rel = new Map(prior.rows.map((p) => [p.fact_key, p.relation]));
    for (const f of facts) if (f.kind === "person" && f.value.relation === null && rel.get(f.key)) f.value.relation = rel.get(f.key);
  }
  await upsertFacts(tx, userId, facts, fpKey);
}

/**
 * The model half. `extract` is the pass's budgeted call (null = the call ran but its output was
 * unusable; it throws the pass's own pause errors when the budget or deadline says no, which the
 * caller turns into "paused": the refresh stays due and the next pass tries again).
 */
export async function refreshWithModel(
  db: Db,
  userId: string,
  derived: DerivedProfile,
  ctx: PromptContext,
  now: Date,
  extract: (req: ModelRequest) => Promise<ProfileOutput | null>,
  fpKey: Uint8Array,
): Promise<"done"> {
  let out: ProfileOutput | null = null;
  if (derived.people.length > 0 || derived.subjects.length > 0) {
    out = await extract(
      profileExtractRequest({ people: derived.people.map((p) => ({ address: p.address, name: p.name, subjects: p.subjects })), subjects: derived.subjects }, ctx),
    );
  }
  await withUser(db, userId, async (tx) => {
    if (out) {
      await upsertFacts(tx, userId, [...personFacts(derived.people, out, "gmail", now), ...roleFacts(out, derived.sourceIds, "gmail", now)], fpKey);
    }
    // An unusable answer is not retried every 15 minutes: the next try is the next daily refresh.
    await markRefreshed(tx, userId, now);
  });
  return "done";
}

/** Code-only refresh complete (fixture user, or nothing to ask a model): mark it done. */
export async function markDerivedOnly(db: Db, userId: string, now: Date): Promise<void> {
  await withUser(db, userId, (tx) => markRefreshed(tx, userId, now));
}

export async function neverRefreshed(db: Db, userId: string): Promise<boolean> {
  const r = await withUser(db, userId, (tx) => tx.query<{ refreshed_at: Date | null }>("select refreshed_at from keel.profile_state where user_id = $1", [userId]));
  return !r.rows[0]?.refreshed_at;
}
