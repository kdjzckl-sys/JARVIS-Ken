import { monthToDateSpendUsd } from "../budget/guard";
import { googleTestingMode } from "../config";
import { accessClock } from "../google-access";
import { executedOutcome, failedOutcome, handoffOutcome } from "../copy";
import { describeGrant } from "../grant";
import { groupLoops } from "../loops";
import { listFactsTx } from "../profile/repo";
import { sentByKeelTx } from "../receipt";
import { type Db, type Queryable, isUuid, withUser } from "../db/client";
import { allowedRecipients, buildHandoff, gmailMessageUrl } from "../send/handoff";
import { cleanOutbound } from "../sanitize/untrusted";
import { queueVersionTx } from "./sync";
import { addDays, formatClock, formatDay, zonedParts, zonedToUtc } from "../time";
import {
  type AccountView,
  type DecisionContext,
  type DecisionKind,
  type DecisionStatus,
  type DecisionView,
  type Draft,
  type ExecutorName,
  type ItemSource,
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
  exec_executor: ExecutorName | null;
  full_text: string | null;
  source: ItemSource | null;
  item_kind: string | null;
  item_external_id: string | null;
  counterpart_addr: string | null;
  item_payload: Record<string, unknown> | null;
}

// full_text is what the model read (sanitized, up to 8,000 characters for mail): the card shows a
// 600-character excerpt, and "show the full message" shows this (ultron P2-4). Since v1.1 the raw
// body is purged once drafted, so for drafted items it is null and real sources link to Gmail.
const DECISION_COLUMNS = `d.id, d.kind, d.status, d.title, d.who, d.why, d.context, d.draft, d.draft_version, d.model,
  d.created_at, d.held_until, d.decided_at, x.status as exec_status, x.reason as exec_reason, x.executor as exec_executor,
  i.body_text as full_text, i.source, i.kind as item_kind, i.external_id as item_external_id, i.counterpart_addr,
  i.payload as item_payload`;

const DECISION_JOINS = `left join lateral (
  select e.status, e.reason, e.executor from keel.executions e where e.decision_id = d.id order by e.created_at desc limit 1
) x on true
left join keel.inbox_items i on i.id = d.inbox_item_id and i.user_id = d.user_id`;

function isoOrNull(v: Date | string | null): string | null {
  return v === null ? null : new Date(v).toISOString();
}

// What happened is described by the executor recorded on the decision's execution row, never by
// whatever is wired today (ultron P2-5).
function outcomeText(row: DecisionRow, tz: string): string | null {
  switch (row.status) {
    case "executed":
      return executedOutcome(row.exec_executor, row.kind);
    case "blocked":
      return "Approved, but sending is switched off on this server. Nothing was sent.";
    case "killed":
      return "Draft discarded. Nothing sent, and Keel won't raise it again.";
    case "held":
      return row.held_until
        ? `Back in your queue ${formatDay(new Date(row.held_until), tz)}, ${formatClock(new Date(row.held_until), tz)}. Nothing sent.`
        : "Held. Nothing sent.";
    case "failed":
      return failedOutcome(row.exec_executor);
    case "approved":
      return "Approved and in progress.";
    case "handed_off":
      return handoffOutcome(row.kind);
    default:
      return null;
  }
}

/** Real sources only: the original in Gmail, and (handed-off items) the hand-off links again. */
function realLinks(row: DecisionRow, googleEmail: string | null): Pick<DecisionView, "sourceUrl" | "handoff"> {
  if (!googleEmail || (row.source !== "gmail" && row.source !== "gcal")) return { sourceUrl: null, handoff: null };
  const id = row.source === "gmail" && row.item_external_id ? row.item_external_id.replace(/^nudge:/, "") : null;
  const sourceUrl = id ? gmailMessageUrl(id, googleEmail) : null;
  if (row.status !== "handed_off") return { sourceUrl, handoff: null };
  const payload = row.item_payload ?? {};
  const eventLink = (payload.event as { htmlLink?: unknown } | undefined)?.htmlLink;
  const built = buildHandoff(
    row.draft,
    allowedRecipients({ kind: row.item_kind ?? "", counterpart_addr: row.counterpart_addr, payload }),
    googleEmail,
    typeof eventLink === "string" ? eventLink : null,
  );
  return { sourceUrl, handoff: built.ok ? built.links : null };
}

function toView(row: DecisionRow, tz: string, withFullText: boolean, googleEmail: string | null = null): DecisionView {
  return {
    ...realLinks(row, googleEmail),
    source: row.source ?? "fixture",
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
    fullText: withFullText ? row.full_text : null,
  };
}

export interface QueueOptions {
  now: Date;
  sendEnabled: boolean;
  /** The executor wired on this server (lib/runtime.ts wiredExecutorName()). */
  executor: ExecutorName;
  devTools: boolean;
  defaultBudgetUsd: number;
}

/** Whose account this is, and the state of its Google connection. Runs under withUser. */
export async function accountViewTx(
  tx: Queryable,
  userId: string,
  now: Date = new Date(),
  env: NodeJS.ProcessEnv = process.env,
): Promise<AccountView> {
  const c = (
    await tx.query<{
      status: AccountView["connection"];
      google_email: string;
      skipped_before_ms: string | null;
      consented_at: Date | string;
      scopes: string[];
    }>(
      `select status, google_email, consented_at, scopes,
              case when skipped_at > $2::timestamptz - interval '7 days' then skipped_before_ms::text end as skipped_before_ms
         from keel.google_connections where user_id = $1`,
      [userId, now.toISOString()],
    )
  ).rows[0];
  const u = (await tx.query<{ google_sub: string | null }>("select google_sub from keel.users where id = $1", [userId])).rows[0];
  const s = (await tx.query<{ onboarded_at: Date | null }>("select onboarded_at from keel.profile_state where user_id = $1", [userId])).rows[0];
  const google = !!c || !!u?.google_sub;
  const skipped = c?.skipped_before_ms ? new Date(Number(c.skipped_before_ms)).toISOString() : null;
  const clock = c && c.status ? accessClock({ status: c.status, consentedAt: new Date(c.consented_at) }, googleTestingMode(env), now) : null;
  return {
    kind: google ? "google" : "fixture",
    googleEmail: c?.google_email ?? null,
    connection: c?.status ?? null,
    onboarded: !!s?.onboarded_at,
    skippedMailBefore: skipped,
    reconsentBy: clock?.bannerDue ? clock.endsAt.toISOString() : null,
    // From the scopes Google returned and Keel stored, never a hardcoded "read-only".
    grant: c ? describeGrant(c.scopes ?? []) : null,
    sentByKeel: await sentByKeelTx(tx, userId),
  };
}

export async function accountView(db: Db, userId: string, now: Date = new Date(), env: NodeJS.ProcessEnv = process.env): Promise<AccountView> {
  return withUser(db, userId, (tx) => accountViewTx(tx, userId, now, env));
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
    const account = await accountViewTx(tx, userId, opts.now);

    const pending = await tx.query<DecisionRow>(
      `select ${DECISION_COLUMNS} from keel.decisions d ${DECISION_JOINS}
        where d.user_id = $1 and (d.status in ('pending', 'failed') or (d.status = 'held' and d.held_until <= $2::timestamptz))
        order by d.created_at, d.id`,
      [userId, now],
    );
    const recent = await tx.query<DecisionRow>(
      `select ${DECISION_COLUMNS} from keel.decisions d ${DECISION_JOINS}
        where d.user_id = $1
          and ((d.status in ('executed', 'blocked', 'killed', 'approved', 'handed_off') and d.decided_at > $2::timestamptz - interval '24 hours')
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
    const pendingViews = pending.rows.map((r) => toView(r, u.timezone, true, account.googleEmail));
    // Grouped by the user's roles in code; no model call happens on a read.
    const loops = groupLoops(pendingViews, await listFactsTx(tx, userId), opts.now);

    return {
      user: { displayName: u.display_name, email: u.email, timeZone: u.timezone },
      // In the same transaction as the rows above, so a poll that matches it saw this exact data.
      version: await queueVersionTx(tx, userId, opts.now),
      pending: pendingViews,
      loops,
      recent: recent.rows.map((r) => toView(r, u.timezone, false, account.googleEmail)),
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
      executor: opts.executor,
      account,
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
