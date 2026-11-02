import { executedMessage, executorFailedMessage } from "../copy";
import { type Db, isUuid, withUser } from "../db/client";
import { type DecisionStatus, type Draft, type ExecutorName, FILL_IN_RE, type HandoffLinks, draftBody } from "../types";
import type { Effect, Executor } from "./fake";
import { type HandoffDenial, handOffApproval, isRealSource } from "./handoff";

// THE choke point for anything that goes out of Keel. An action executes only when ALL hold:
//   1. a live session for the acting user (not revoked, not expired);
//   2. an approval row that belongs to that user AND was created by that same session, for this
//      decision, unexpired and unconsumed. It is consumed atomically here, so one tap is at most
//      one attempt, and a replay finds nothing;
//   3. the decision is still open (pending / held / failed) and its draft_version is the one the
//      user approved (any edit bumps the version);
//   4. the draft has no [[fill: ...]] left (any "[[ fill" opening, malformed or not);
//   5. provenance: the decision's inbox item came from the source this executor is allowed to
//      act on (phase 1: the "fake" executor runs fixture-born effects and nothing else);
//   6. the server flag KEEL_SEND_ENABLED is exactly "true".
// The DB repeats the core of it (see the migrations): an execution row needs a consumed approval
// of the same user and decision, one live execution per decision, executor = 'fake' only, and an
// inbox-item source that matches the executor.
//
// At-most-once: the approval is consumed and a 'pending' execution row (with the exact effect) is
// committed BEFORE the executor runs. A crash after that leaves a pending row and no retry.
//
// v1.1: a decision born from the user's own Gmail or Calendar NEVER reaches this executor.
// approveDecision() hands it to Gmail instead (lib/send/handoff.ts): Keel opens a pre-filled
// compose window and the user presses send. Three layers keep it that way: the branch in
// approveDecision, sourceAllowed() below (fake runs fixture only), and the DB provenance trigger.

export interface SessionCtx {
  userId: string;
  sessionId: string;
}

export interface SendDeps {
  db: Db;
  executor: Executor;
  sendEnabled: () => boolean;
}

export type SendDenial =
  | "no_session"
  | "approval_invalid"
  | "decision_invalid"
  | "draft_changed"
  | "needs_fill_in"
  | "wrong_source"
  | "send_disabled"
  | "executor_failed";

/** Every result names the executor that was wired, so the caller's copy can't claim otherwise. */
export type SendResult =
  | { ok: true; executionId: string; ref: string; status: "executed"; message: string; executor: ExecutorName }
  | { ok: true; handoffId: string; status: "handed_off"; handoff: HandoffLinks; message: string; executor: ExecutorName }
  | { ok: false; code: SendDenial | HandoffDenial; status: DecisionStatus | null; message: string; executor: ExecutorName };

type Unstamped =
  | { ok: true; executionId: string; ref: string; status: "executed"; message: string }
  | { ok: false; code: SendDenial; status: DecisionStatus | null; message: string };

// Every denial below happens BEFORE the executor runs, so "Nothing was sent" is true for any
// executor. executor_failed is the exception: its message comes from lib/copy.ts.
const MESSAGES: Record<SendDenial, string> = {
  no_session: "Sign in again to approve.",
  approval_invalid: "That approval isn't valid. Nothing was sent.",
  decision_invalid: "This decision is no longer open. Nothing was sent.",
  draft_changed: "The draft changed after you approved it. Nothing was sent; review it and approve again.",
  needs_fill_in: "The draft still has a blank to fill in. Nothing was sent.",
  wrong_source: "This draft didn't come from the account this server sends from. Nothing was sent.",
  send_disabled: "Approved, but sending is switched off on this server. Nothing was sent.",
  executor_failed: "The send failed. Nothing was sent; approve again to retry.",
};

function deny(code: SendDenial, status: DecisionStatus | null = null): Unstamped {
  return { ok: false, code, status, message: MESSAGES[code] };
}

/**
 * Provenance (ultron P3-5 / G4). An executor may only run an effect born from its own source, so a
 * fixture decision sitting on a real account's queue can never become a real send. Phase 1: the
 * "fake" executor runs fixture-born effects and nothing else. A real executor adds its own pair
 * here AND in keel.executions_insert_guard, in the same reviewed change.
 */
export function sourceAllowed(executor: ExecutorName, source: string): boolean {
  return executor === "fake" && source === "fixture";
}

export function effectFor(draft: Draft): Effect {
  if (draft.kind === "calendar_move") {
    return {
      type: "move_event",
      eventId: draft.event.externalId,
      title: draft.event.title,
      from: draft.event.from,
      to: draft.event.to,
      notify: draft.notify.to.length > 0 && draft.notify.body ? draft.notify : null,
    };
  }
  return { type: "send_email", to: draft.to, subject: draft.subject, body: draft.body, inReplyTo: draft.inReplyTo };
}

const APPROVAL_TTL = "2 minutes";

/** Record one tap: an approval for (decision, draft version) by the current session. */
export async function createApproval(
  db: Db,
  ctx: SessionCtx | null,
  decisionId: unknown,
  draftVersion: unknown,
): Promise<{ ok: true; approvalId: string; source: string | null } | { ok: false; code: SendDenial; message: string }> {
  if (!ctx || !isUuid(ctx.userId) || !isUuid(ctx.sessionId)) return { ok: false, code: "no_session", message: MESSAGES.no_session };
  if (!isUuid(decisionId) || !Number.isInteger(draftVersion)) {
    return { ok: false, code: "decision_invalid", message: MESSAGES.decision_invalid };
  }
  return withUser(db, ctx.userId, async (tx) => {
    const live = await tx.query<{ live: boolean }>("select keel.session_is_live($1) as live", [ctx.sessionId]);
    if (!live.rows[0]?.live) return { ok: false as const, code: "no_session" as const, message: MESSAGES.no_session };
    const d = await tx.query<{ status: DecisionStatus; draft_version: number; source: string | null }>(
      `select d.status, d.draft_version, i.source
         from keel.decisions d
         left join keel.inbox_items i on i.id = d.inbox_item_id and i.user_id = d.user_id
        where d.id = $1 and d.user_id = $2`,
      [decisionId, ctx.userId],
    );
    const row = d.rows[0];
    if (!row || !["pending", "held", "failed"].includes(row.status)) {
      return { ok: false as const, code: "decision_invalid" as const, message: MESSAGES.decision_invalid };
    }
    if (row.draft_version !== draftVersion) {
      return { ok: false as const, code: "draft_changed" as const, message: MESSAGES.draft_changed };
    }
    const a = await tx.query<{ id: string }>(
      `insert into keel.approvals (user_id, decision_id, session_id, draft_version, expires_at)
       values ($1, $2, $3, $4, now() + $5::interval) returning id`,
      [ctx.userId, decisionId, ctx.sessionId, draftVersion, APPROVAL_TTL],
    );
    return { ok: true as const, approvalId: a.rows[0]!.id, source: row.source };
  });
}

type Claim =
  | { go: false; result: Unstamped }
  | { go: true; executionId: string; effect: Effect };

function stamp(deps: SendDeps, r: Unstamped): SendResult {
  return { ...r, executor: deps.executor.name };
}

/** Execute one approved decision. Every path that is not the happy path returns a denial. */
export async function executeApproval(
  deps: SendDeps,
  ctx: SessionCtx | null,
  decisionId: unknown,
  approvalId: unknown,
): Promise<SendResult> {
  return stamp(deps, await claimAndPerform(deps, ctx, decisionId, approvalId));
}

// The only code that runs an executor (tests/send-invariant.test.ts counts the call sites).
// Reached only through executeApproval().
async function claimAndPerform(
  deps: SendDeps,
  ctx: SessionCtx | null,
  decisionId: unknown,
  approvalId: unknown,
): Promise<Unstamped> {
  if (!ctx || !isUuid(ctx.userId) || !isUuid(ctx.sessionId)) return deny("no_session");
  if (!isUuid(decisionId) || !isUuid(approvalId)) return deny("approval_invalid");

  const claim: Claim = await withUser(deps.db, ctx.userId, async (tx): Promise<Claim> => {
    const live = await tx.query<{ live: boolean }>("select keel.session_is_live($1) as live", [ctx.sessionId]);
    if (!live.rows[0]?.live) return { go: false, result: deny("no_session") };

    const a = await tx.query<{ id: string; draft_version: number }>(
      `update keel.approvals set consumed_at = now()
        where id = $1 and decision_id = $2 and user_id = $3 and session_id = $4
          and consumed_at is null and expires_at > now()
        returning id, draft_version`,
      [approvalId, decisionId, ctx.userId, ctx.sessionId],
    );
    const approval = a.rows[0];
    if (!approval) return { go: false, result: deny("approval_invalid") };

    const d = await tx.query<{ status: DecisionStatus; draft_version: number; draft: Draft; source: string | null }>(
      `select d.status, d.draft_version, d.draft, i.source
         from keel.decisions d
         left join keel.inbox_items i on i.id = d.inbox_item_id and i.user_id = d.user_id
        where d.id = $1 and d.user_id = $2
        for update of d`,
      [decisionId, ctx.userId],
    );
    const decision = d.rows[0];
    if (!decision || !["pending", "held", "failed"].includes(decision.status)) {
      return { go: false, result: deny("decision_invalid", decision?.status ?? null) };
    }
    if (decision.draft_version !== approval.draft_version) return { go: false, result: deny("draft_changed", decision.status) };
    if (FILL_IN_RE.test(draftBody(decision.draft))) return { go: false, result: deny("needs_fill_in", decision.status) };
    if (!sourceAllowed(deps.executor.name, decision.source ?? "")) return { go: false, result: deny("wrong_source", decision.status) };

    const effect = effectFor(decision.draft);
    if (!deps.sendEnabled()) {
      await tx.query(
        `insert into keel.executions (user_id, decision_id, approval_id, status, reason, executor, effect, finished_at)
         values ($1, $2, $3, 'blocked', 'send_disabled', $4, $5::jsonb, now())`,
        [ctx.userId, decisionId, approval.id, deps.executor.name, JSON.stringify(effect)],
      );
      await tx.query("update keel.decisions set status = 'blocked', decided_at = now() where id = $1", [decisionId]);
      return { go: false, result: deny("send_disabled", "blocked") };
    }

    const ex = await tx.query<{ id: string }>(
      `insert into keel.executions (user_id, decision_id, approval_id, status, executor, effect)
       values ($1, $2, $3, 'pending', $4, $5::jsonb) returning id`,
      [ctx.userId, decisionId, approval.id, deps.executor.name, JSON.stringify(effect)],
    );
    await tx.query("update keel.decisions set status = 'approved', decided_at = now() where id = $1", [decisionId]);
    return { go: true, executionId: ex.rows[0]!.id, effect };
  });

  if (!claim.go) return claim.result;

  let ref: string;
  try {
    ref = (await deps.executor.perform(claim.effect)).ref;
  } catch (err) {
    await withUser(deps.db, ctx.userId, async (tx) => {
      await tx.query("update keel.executions set status = 'failed', reason = $2, finished_at = now() where id = $1", [
        claim.executionId,
        String((err as Error).message ?? "error").slice(0, 500),
      ]);
      await tx.query("update keel.decisions set status = 'failed' where id = $1", [decisionId]);
    });
    return { ...deny("executor_failed", "failed"), message: executorFailedMessage(deps.executor.name) };
  }

  await withUser(deps.db, ctx.userId, async (tx) => {
    await tx.query("update keel.executions set status = 'done', external_ref = $2, finished_at = now() where id = $1", [
      claim.executionId,
      ref.slice(0, 200),
    ]);
    await tx.query("update keel.decisions set status = 'executed' where id = $1", [decisionId]);
  });
  return {
    ok: true,
    executionId: claim.executionId,
    ref,
    status: "executed",
    message: executedMessage(deps.executor.name, claim.effect.type),
  };
}

/**
 * The approve tap: record the approval for this session, then spend it. A decision from the user's
 * own Gmail or Calendar is handed to Gmail and never reaches an executor; only fixture-born
 * decisions go on to the (fake) executor.
 */
export async function approveDecision(
  deps: SendDeps,
  ctx: SessionCtx | null,
  decisionId: unknown,
  draftVersion: unknown,
): Promise<SendResult> {
  const a = await createApproval(deps.db, ctx, decisionId, draftVersion);
  if (!a.ok) return stamp(deps, deny(a.code));
  if (isRealSource(a.source)) return { ...(await handOffApproval(deps.db, ctx, decisionId, a.approvalId)), executor: deps.executor.name };
  return executeApproval(deps, ctx, decisionId, a.approvalId);
}
