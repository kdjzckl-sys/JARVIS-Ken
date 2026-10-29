import { monthToDateSpendUsd } from "../budget/guard";
import { type Db, isUuid, withUser } from "../db/client";
import { cleanOutbound } from "../sanitize/untrusted";
import { addDays, formatClock, formatDay, zonedParts, zonedToUtc } from "../time";
import {
  type DecisionContext,
  type DecisionKind,
  type DecisionStatus,
  type DecisionView,
  type Draft,
  type QueueView,
  type RunView,
  withDraftBody,
} from "../types";

// Reads and the non-sending writes (hold, kill, edit). All of it runs as keel_user under RLS.

interface DecisionRow {
  id: string;
  kind: DecisionKind;
  status: DecisionStatus;
  title: string;
  who: string;
  why: string;
  context: DecisionContext;
  draft: Draft;
  draft_version: number;
  model: string;
  created_at: Date | string;
  held_until: Date | string | null;
  decided_at: Date | string | null;
  exec_status: string | null;
  exec_reason: string | null;
}

const DECISION_COLUMNS = `d.id, d.kind, d.status, d.title, d.who, d.why, d.context, d.draft, d.draft_version, d.model,
  d.created_at, d.held_until, d.decided_at, x.status as exec_status, x.reason as exec_reason`;

const LATEST_EXECUTION = `left join lateral (
  select e.status, e.reason from keel.executions e where e.decision_id = d.id order by e.created_at desc limit 1
) x on true`;

function isoOrNull(v: Date | string | null): string | null {
  return v === null ? null : new Date(v).toISOString();
}

function outcomeText(row: DecisionRow, tz: string): string | null {
  switch (row.status) {
    case "executed":
      return row.kind === "calendar_move"
        ? "Approved. The phase-1 fake executor recorded the move; your real calendar was not touched."
        : "Approved. The phase-1 fake executor recorded it; nothing actually left Keel.";
    case "blocked":
      return "Approved, but sending is switched off on this server. Nothing was sent.";
    case "killed":
      return "Draft discarded. Nothing sent, and Keel won't raise it again.";
    case "held":
      return row.held_until
        ? `Back in your queue ${formatDay(new Date(row.held_until), tz)}, ${formatClock(new Date(row.held_until), tz)}. Nothing sent.`
        : "Held. Nothing sent.";
    case "failed":
      return "The send failed, so nothing was sent. Approve again to retry.";
    case "approved":
      return "Approved and in progress.";
    default:
      return null;
  }
}

function toView(row: DecisionRow, tz: string): DecisionView {
  return {
    id: row.id,
    kind: row.kind,
    status: row.status,
    title: row.title,
    who: row.who,
    why: row.why,
    context: row.context,
    draft: row.draft,
    draftVersion: row.draft_version,
    model: row.model,
    createdAt: new Date(row.created_at).toISOString(),
    heldUntil: isoOrNull(row.held_until),
    decidedAt: isoOrNull(row.decided_at),
    outcome: outcomeText(row, tz),
  };
}

export interface QueueOptions {
  now: Date;
  sendEnabled: boolean;
  devTools: boolean;
  defaultBudgetUsd: number;
}

export async function listQueue(db: Db, userId: string, opts: QueueOptions): Promise<QueueView> {
  return withUser(db, userId, async (tx) => {
    const u = (
      await tx.query<{ email: string; display_name: string | null; timezone: string; budget: number | null }>(
        "select email, display_name, timezone, monthly_budget_usd::float8 as budget from keel.users where id = $1",
        [userId],
      )
    ).rows[0];
    if (!u) throw new Error("user not visible");
    const now = opts.now.toISOString();

    const pending = await tx.query<DecisionRow>(
      `select ${DECISION_COLUMNS} from keel.decisions d ${LATEST_EXECUTION}
        where d.user_id = $1 and (d.status in ('pending', 'failed') or (d.status = 'held' and d.held_until <= $2::timestamptz))
        order by d.created_at, d.id`,
      [userId, now],
    );
    const recent = await tx.query<DecisionRow>(
      `select ${DECISION_COLUMNS} from keel.decisions d ${LATEST_EXECUTION}
        where d.user_id = $1
          and ((d.status in ('executed', 'blocked', 'killed', 'approved') and d.decided_at > $2::timestamptz - interval '24 hours')
               or (d.status = 'held' and d.held_until > $2::timestamptz))
        order by d.decided_at desc nulls last, d.id
        limit 50`,
      [userId, now],
    );
    const run = (
      await tx.query<{
        started_at: Date | string;
        finished_at: Date | string | null;
        status: RunView["status"];
        decisions_drafted: number;
        items_seen: number;
      }>(
        "select started_at, finished_at, status, decisions_drafted, items_seen from keel.worker_runs where user_id = $1 order by started_at desc limit 1",
        [userId],
      )
    ).rows[0];
    const spent = await monthToDateSpendUsd(tx, userId, opts.now);
    const cap = u.budget ?? opts.defaultBudgetUsd;

    return {
      user: { displayName: u.display_name, email: u.email },
      pending: pending.rows.map((r) => toView(r, u.timezone)),
      recent: recent.rows.map((r) => toView(r, u.timezone)),
      lastRun: run
        ? {
            startedAt: new Date(run.started_at).toISOString(),
            finishedAt: isoOrNull(run.finished_at),
            status: run.status,
            decisionsDrafted: run.decisions_drafted,
            itemsSeen: run.items_seen,
          }
        : null,
      budget: { spentUsd: Math.round(spent * 1e4) / 1e4, capUsd: cap, paused: spent >= cap },
      sendEnabled: opts.sendEnabled,
      devTools: opts.devTools,
      fetchedAt: now,
    };
  });
}

export type WriteResult = { ok: true; status: DecisionStatus; draftVersion?: number } | { ok: false; code: string; message: string };

const NOT_OPEN: WriteResult = { ok: false, code: "decision_invalid", message: "This decision is no longer open." };

export async function holdDecision(db: Db, userId: string, decisionId: unknown, now: Date): Promise<WriteResult> {
  if (!isUuid(decisionId)) return NOT_OPEN;
  return withUser(db, userId, async (tx) => {
    const tz = (await tx.query<{ timezone: string }>("select timezone from keel.users where id = $1", [userId])).rows[0]?.timezone;
    if (!tz) return NOT_OPEN;
    // "Tomorrow at 8:00 am" in the user's zone, as the button says (not the next 8:00, which
    // could be twenty minutes away).
    const today = zonedParts(now, tz);
    const t = addDays(today.year, today.month, today.day, 1);
    const until = zonedToUtc(t.year, t.month, t.day, 8, 0, tz);
    const r = await tx.query(
      `update keel.decisions set status = 'held', held_until = $3::timestamptz, decided_at = $4::timestamptz
        where id = $1 and user_id = $2 and status in ('pending', 'held', 'failed') returning id`,
      [decisionId, userId, until.toISOString(), now.toISOString()],
    );
    return r.rows.length ? { ok: true, status: "held" } : NOT_OPEN;
  });
}

export async function killDecision(db: Db, userId: string, decisionId: unknown, now: Date): Promise<WriteResult> {
  if (!isUuid(decisionId)) return NOT_OPEN;
  return withUser(db, userId, async (tx) => {
    const r = await tx.query(
      `update keel.decisions set status = 'killed', decided_at = $3::timestamptz
        where id = $1 and user_id = $2 and status in ('pending', 'held', 'failed') returning id`,
      [decisionId, userId, now.toISOString()],
    );
    return r.rows.length ? { ok: true, status: "killed" } : NOT_OPEN;
  });
}

export const MAX_BODY_EDIT = 6000;

/** Replace the draft body (recipients and subject are not editable in phase 1). Bumps the version. */
export async function editDraftBody(
  db: Db,
  userId: string,
  decisionId: unknown,
  expectedVersion: unknown,
  body: string,
): Promise<WriteResult> {
  if (!isUuid(decisionId) || !Number.isInteger(expectedVersion)) return NOT_OPEN;
  const clean = cleanOutbound(body, MAX_BODY_EDIT);
  return withUser(db, userId, async (tx) => {
    const cur = (
      await tx.query<{ draft: Draft; draft_version: number; status: DecisionStatus }>(
        "select draft, draft_version, status from keel.decisions where id = $1 and user_id = $2 for update",
        [decisionId, userId],
      )
    ).rows[0];
    if (!cur || !["pending", "held", "failed"].includes(cur.status)) return NOT_OPEN;
    if (cur.draft_version !== expectedVersion) {
      return { ok: false, code: "draft_changed", message: "The draft changed elsewhere. Reload to see the latest." };
    }
    const r = await tx.query<{ draft_version: number }>(
      "update keel.decisions set draft = $3::jsonb where id = $1 and user_id = $2 returning draft_version",
      [decisionId, userId, JSON.stringify(withDraftBody(cur.draft, clean))],
    );
    return { ok: true, status: cur.status, draftVersion: r.rows[0]!.draft_version };
  });
}
