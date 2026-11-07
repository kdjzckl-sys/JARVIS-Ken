import type { ZodType } from "zod";
import { BudgetGuard, globalMonthToDateSpendUsd, monthToDateSpendUsd, recordUsage } from "../budget/guard";
import { containsLink } from "../claims";
import {
  ConnectionUnusable,
  type Connector,
  type ConnectorSnapshot,
  type ConnectorUser,
  ReconsentRequired,
  TransientConnectorError,
} from "../connectors/types";
import { NUDGE_AFTER_DAYS } from "../connectors/fixture";
import { type Db, type Queryable, withService, withUser } from "../db/client";
import { costUsd, estimateMaxCostUsd } from "../model/pricing";
import {
  type PromptContext,
  calendarNoteRequest,
  nudgeDraftRequest,
  replyDraftRequest,
  roleFromTriage,
  triageRequest,
} from "../model/prompts";
import { DraftOutput, ProfileOutput, type StructuredResult, TriageOutput, runStructured } from "../model/run";
import { type DerivedProfile, markDerivedOnly, neverRefreshed, refreshDerived, refreshWithModel } from "../profile/refresh";
import { type DraftProfile, draftProfile, hintsFor, listFactsTx, refreshDue } from "../profile/repo";
import { type ModelProvider, type ModelRequest, type ModelUsage, TransientModelError, ZERO_USAGE } from "../model/types";
import { type PushSender, draftedPayload } from "../push/sender";
import { notifyIfAllowed } from "../push/notify";
import {
  ADDR_MAX,
  BODY_MAX,
  EVENT_TEXT_MAX,
  NAME_MAX,
  SUBJECT_MAX,
  cleanName,
  cleanOutbound,
  cleanSingleLine,
  cleanUntrusted,
  isPlainEmail,
} from "../sanitize/untrusted";
import { formatClock, formatDay, localDecimalHour, relativeAgo } from "../time";
import type { DayBlock, DecisionContext, DecisionKind, Draft, Party } from "../types";
import { findConflicts } from "./calendar";

// One worker pass. It reads through a connector, drafts decisions into the queue, and pushes
// "N decisions drafted, nothing sent". It has NO path to the executor: this module does not
// import lib/send, and nothing here can create an approval or an execution. Drafting is the most
// a pass can do, whatever a model or an email says.
//
// Idempotency: inbox items are unique per (user, source, external_id); an item is claimed, then
// marked processed in the same transaction that inserts its decision; decisions are unique per
// (user, item, kind). A rerun on the same data makes no model calls and drafts nothing.

export interface WorkerDeps {
  db: Db;
  provider: ModelProvider;
  /**
   * The connector for this user, or null to skip them: an active Google connection gets
   * GoogleConnector, the dev fixture user gets FixtureConnector, anyone else is skipped
   * (lib/connectors/resolve.ts).
   */
  connectorFor: (user: ConnectorUser) => Promise<Connector | null>;
  push: PushSender;
  /**
   * Key for the profile's stored fingerprints (HMAC-SHA256, HKDF'd from KEEL_COOKIE_SECRET with its own
   * label, lib/crypto/tokens.ts fingerprintKey). Threaded in, never read from env inside lib (ultron V11-9).
   */
  fingerprintKey: Uint8Array;
  now: () => Date;
  /** Per-user monthly cap when the user row has none (KEEL_USER_MONTHLY_BUDGET_USD, default $5). */
  defaultBudgetUsd: number;
  /** All users together, per UTC month (KEEL_MONTHLY_BUDGET_USD, default $25). Unset = no global cap. */
  globalBudgetUsd?: number;
  maxItemsPerPass?: number;
  /**
   * Wall-clock ms (Date.now()) after which no model call may still be running. A call starts only
   * if its worst case (provider.worstCaseMs) ends before this, so a serverless function killed at
   * maxDuration never dies with a billed call in flight and its cost unrecorded (ultron P3-4).
   * Unset = no deadline (CLI, dev, tests).
   */
  deadlineAt?: number;
}

export type RunTrigger = "cron" | "cli" | "dev" | "test" | "onboarding";

export interface UserPassResult {
  userId: string;
  /** null when the pass was skipped because another pass for this user is running. */
  runId: string | null;
  /**
   * "busy": another pass for this user holds the slot; this one did nothing. "skipped": nothing to
   * read for this user (no active connection). "needs_reconsent": the Google grant died; the user
   * was asked to reconnect and no further pass runs for them until they do.
   */
  status: "ok" | "paused_budget" | "needs_reconsent" | "error" | "busy" | "skipped";
  itemsSeen: number;
  itemsNew: number;
  decisionsDrafted: number;
  modelCalls: number;
  costUsd: number;
  /** Tokens this pass spent, cache reads and writes split out; stored on its worker_runs row for the weekly receipt. */
  usage: ModelUsage;
  pushSent: boolean;
  /** The pass stopped starting model calls because the deadline was near. The rest waits for the next pass. */
  deadlineHit?: boolean;
  error?: string;
}

/** Margin between the deadline the worker gets and the function's maxDuration. */
export const DEADLINE_MARGIN_MS = 5_000;

/** The deadline for a pass that must finish inside a serverless function's maxDuration. */
export function deadlineFor(maxDurationSeconds: number, startedAtMs: number = Date.now()): number {
  return startedAtMs + maxDurationSeconds * 1000 - DEADLINE_MARGIN_MS;
}

interface UserRow {
  id: string;
  email: string;
  display_name: string | null;
  timezone: string;
  budget: number | null;
}

interface InboxRow {
  id: string;
  kind: "email_in" | "email_awaiting_reply" | "calendar_conflict";
  external_id: string;
  occurred_at: Date | string;
  counterpart_addr: string | null;
  counterpart_name: string | null;
  subject: string | null;
  body_text: string | null;
  payload: Record<string, unknown>;
}

interface NewItem {
  kind: InboxRow["kind"];
  externalId: string;
  occurredAt: Date;
  addr: string | null;
  name: string | null;
  subject: string | null;
  body: string | null;
  payload: Record<string, unknown>;
}

const CLAIM_TIMEOUT = "10 minutes";
/** A 'running' pass older than this died without finishing; the next pass reaps its slot. */
const STALE_RUN = "10 minutes";
/** Raw bodies never outlive this, drafted or not (v1.1 retention). */
export const BODY_RETENTION = "24 hours";
/** The share of a deadline the connector may spend reading, so drafting still gets time. */
export const CONNECTOR_SHARE_MS = 20_000;

export async function runWorkerPass(deps: WorkerDeps, trigger: RunTrigger): Promise<UserPassResult[]> {
  const users = await withService(deps.db, (tx) => tx.query<{ id: string }>("select id from keel.users order by created_at, id"));
  const out: UserPassResult[] = [];
  // The global cap is read once and carried across users, so one cron pass can't overshoot it.
  let globalSpent = deps.globalBudgetUsd === undefined ? 0 : await globalMonthToDateSpendUsd(deps.db, deps.now());
  for (const u of users.rows) {
    const r = await runUserPass(deps, u.id, trigger, { globalSpentUsd: globalSpent });
    globalSpent += r.costUsd;
    out.push(r);
  }
  return out;
}

/** Purge a raw body, keeping nothing of it (no fingerprint: ultron V11-9). Shared by "once drafted" and the 24-hour cap. */
const PURGE_SET = `body_text = null`;

async function purgeExpired(db: Db, userId: string, now: Date): Promise<void> {
  await withUser(db, userId, (tx) =>
    tx.query(
      `update keel.inbox_items
          set ${PURGE_SET}, purged_at = $2::timestamptz,
              processed_at = coalesce(processed_at, $2::timestamptz),
              outcome = coalesce(outcome, 'retention_expired')
        where user_id = $1 and purged_at is null and created_at < $2::timestamptz - $3::interval`,
      [userId, iso(now), BODY_RETENTION],
    ),
  );
}

/**
 * The 24 h retention bound for every user and nothing else: no connector, no model, no key. The
 * cron route runs it when the worker itself can't be wired (a missing fingerprint secret or model
 * config), so stored bodies never outlive 24 h because of a config mistake (ultron R-2, V11-3).
 * Returns the number of users swept.
 */
export async function runPurgeSweep(db: Db, now: Date): Promise<number> {
  const users = await withService(db, (tx) => tx.query<{ id: string }>("select id from keel.users order by created_at, id"));
  for (const u of users.rows) await purgeExpired(db, u.id, now);
  return users.rows.length;
}

// ---------------------------------------------------------------------------- ingest

function iso(d: Date): string {
  return d.toISOString();
}

/**
 * The addresses already in a thread (headers only), for the hand-off recipient rule. The
 * counterpart is always in it; nothing a model writes can add to it.
 */
function threadParticipants(counterpart: string, raw: string[] | undefined): string[] {
  const set = new Set<string>([counterpart]);
  for (const a of raw ?? []) {
    const e = String(a).trim().toLowerCase();
    if (isPlainEmail(e)) set.add(e);
  }
  return [...set].slice(0, 50);
}

/** Turn a connector snapshot into sanitized inbox rows. Every untrusted string is cleaned here. */
export function snapshotToItems(snap: ConnectorSnapshot, user: { email: string; timezone: string }, now: Date): NewItem[] {
  const items: NewItem[] = [];
  const self = user.email.toLowerCase();

  for (const m of snap.inbound) {
    const addr = m.fromAddr.trim().toLowerCase();
    if (!isPlainEmail(addr) || addr === self) continue;
    const replyTo = m.replyTo ? m.replyTo.trim().toLowerCase() : null;
    items.push({
      kind: "email_in",
      externalId: m.externalId,
      occurredAt: m.receivedAt,
      addr,
      name: cleanName(m.fromName, NAME_MAX) || null,
      subject: cleanSingleLine(m.subject, SUBJECT_MAX),
      body: cleanUntrusted(m.body, BODY_MAX).text,
      payload: {
        threadId: cleanSingleLine(m.threadId, 200),
        participants: threadParticipants(addr, m.participants),
        ...(replyTo && isPlainEmail(replyTo) && replyTo !== addr ? { replyTo } : {}),
      },
    });
  }

  for (const a of snap.awaiting) {
    const addr = a.toAddr.trim().toLowerCase();
    const days = Math.floor((now.getTime() - a.sentAt.getTime()) / 86_400_000);
    if (!isPlainEmail(addr) || days < NUDGE_AFTER_DAYS) continue;
    items.push({
      kind: "email_awaiting_reply",
      externalId: `nudge:${a.externalId}`,
      occurredAt: a.sentAt,
      addr,
      name: cleanName(a.toName, NAME_MAX) || null,
      subject: cleanSingleLine(a.subject, SUBJECT_MAX),
      body: cleanUntrusted(a.lastBody, BODY_MAX).text,
      payload: { threadId: cleanSingleLine(a.threadId, 200), participants: threadParticipants(addr, a.participants) },
    });
  }

  for (const c of findConflicts(snap.events, user.timezone)) {
    const ev = c.organized;
    const attendees: Party[] = ev.attendees
      .map((p) => ({ email: p.email.trim().toLowerCase(), name: cleanName(p.name, NAME_MAX) || null }))
      .filter((p) => isPlainEmail(p.email) && p.email !== self);
    const day = formatDay(ev.start, user.timezone);
    items.push({
      kind: "calendar_conflict",
      externalId: `conflict:${ev.externalId}:${c.other.externalId}:${ev.start.toISOString().slice(0, 10)}`,
      occurredAt: now,
      addr: null,
      name: null,
      subject: cleanSingleLine(ev.title, NAME_MAX),
      body: cleanUntrusted(ev.description, EVENT_TEXT_MAX).text || null,
      payload: {
        day,
        event: {
          externalId: cleanSingleLine(ev.externalId, 200),
          title: cleanSingleLine(ev.title, NAME_MAX),
          start: iso(ev.start),
          end: iso(ev.end),
          // Google's own page for the event; validated again (safeEventLink) before it is ever opened.
          ...(ev.htmlLink ? { htmlLink: cleanSingleLine(ev.htmlLink, 600) } : {}),
        },
        other: { title: cleanSingleLine(c.other.title, NAME_MAX), start: iso(c.other.start), end: iso(c.other.end) },
        proposed: { start: iso(c.proposed.start), end: iso(c.proposed.end) },
        attendees,
        dayEvents: c.dayEvents
          .filter((e) => e.externalId !== ev.externalId)
          .map((e) => ({ title: cleanSingleLine(e.title, NAME_MAX), start: iso(e.start), end: iso(e.end) })),
      },
    });
  }
  return items;
}

/**
 * Provenance is the connector's, never the data's: the fixture ingests as 'fixture'; a Google
 * account's mail as 'gmail' and its calendar as 'gcal'. Only 'fixture' can ever reach the (fake)
 * executor; 'gmail' and 'gcal' can only be handed off (lib/send/handoff.ts).
 */
export function itemSource(connector: Connector["source"], kind: NewItem["kind"]): "fixture" | "gmail" | "gcal" {
  if (connector === "fixture") return "fixture";
  return kind === "calendar_conflict" ? "gcal" : "gmail";
}

async function ingest(tx: Queryable, userId: string, items: NewItem[], connector: Connector["source"]): Promise<number> {
  let inserted = 0;
  for (const it of items) {
    const r = await tx.query(
      `insert into keel.inbox_items
         (user_id, source, external_id, kind, occurred_at, counterpart_addr, counterpart_name, subject, body_text, payload)
       values ($1, $10, $2, $3, $4::timestamptz, $5, $6, $7, $8, $9::jsonb)
       on conflict (user_id, source, external_id) do nothing
       returning id`,
      [userId, it.externalId, it.kind, iso(it.occurredAt), it.addr, it.name, it.subject, it.body, JSON.stringify(it.payload), itemSource(connector, it.kind)],
    );
    inserted += r.rows.length;
  }
  return inserted;
}

// ---------------------------------------------------------------------------- per-user pass

class BudgetPause extends Error {}
class DeadlinePause extends Error {}

/**
 * Take this user's one running-pass slot (unique index worker_runs_one_running_per_user), or
 * return null if another pass holds it. A slot left 'running' by a pass that died is reaped
 * first, so a crash delays the user by at most STALE_RUN.
 */
export async function claimRunSlot(db: Db, userId: string, trigger: RunTrigger | "delete" | "disconnect", now: Date): Promise<string | null> {
  return withUser(db, userId, async (tx) => {
    await tx.query(
      `update keel.worker_runs set status = 'error', finished_at = $2::timestamptz, error = 'abandoned: the pass never finished'
        where user_id = $1 and status = 'running' and started_at < $2::timestamptz - $3::interval`,
      [userId, iso(now), STALE_RUN],
    );
    const r = await tx.query<{ id: string }>(
      `insert into keel.worker_runs (user_id, trigger, started_at) values ($1, $2, $3::timestamptz)
       on conflict do nothing
       returning id`,
      [userId, trigger, iso(now)],
    );
    return r.rows[0]?.id ?? null;
  });
}

function idle(userId: string, status: "busy" | "skipped"): UserPassResult {
  return { userId, runId: null, status, itemsSeen: 0, itemsNew: 0, decisionsDrafted: 0, modelCalls: 0, costUsd: 0, usage: { ...ZERO_USAGE }, pushSent: false };
}

export async function runUserPass(
  deps: WorkerDeps,
  userId: string,
  trigger: RunTrigger,
  opts: { globalSpentUsd?: number } = {},
): Promise<UserPassResult> {
  const { db, provider } = deps;
  const now = deps.now();
  const user = (
    await withUser(db, userId, (tx) =>
      tx.query<UserRow>("select id, email, display_name, timezone, monthly_budget_usd::float8 as budget from keel.users where id = $1", [userId]),
    )
  ).rows[0];
  if (!user) return idle(userId, "skipped");
  // The 24 h retention bound holds whether or not the user still has a working connection (ultron
  // V11-3): a dead Testing token, an error or a revoke must not leave bodies at rest with no limit.
  // So the purge runs for every user on every tick, before anything can return early.
  await purgeExpired(db, userId, now);
  const connectorUser: ConnectorUser = { id: user.id, email: user.email, timezone: user.timezone };
  // Nobody is read without an active connection of their own (or the dev fixture).
  const connector = await deps.connectorFor(connectorUser);
  if (!connector) return idle(userId, "skipped");

  const runId = await claimRunSlot(db, userId, trigger, now);
  if (runId === null) return idle(userId, "busy");

  const result: UserPassResult = {
    userId,
    runId,
    status: "ok",
    itemsSeen: 0,
    itemsNew: 0,
    decisionsDrafted: 0,
    modelCalls: 0,
    costUsd: 0,
    usage: { ...ZERO_USAGE },
    pushSent: false,
  };

  try {
    const cap = user.budget ?? deps.defaultBudgetUsd;
    const spent = await withUser(db, userId, (tx) => monthToDateSpendUsd(tx, userId, now));
    const global =
      deps.globalBudgetUsd === undefined
        ? undefined
        : { capUsd: deps.globalBudgetUsd, spentUsd: opts.globalSpentUsd ?? (await globalMonthToDateSpendUsd(db, now)) };
    const guard = new BudgetGuard(cap, spent, global);
    if (guard.exhausted()) {
      result.status = "paused_budget";
      return await finish(deps, result);
    }

    const profileDue = await withUser(db, userId, (tx) => refreshDue(tx, userId, now));
    const firstProfile = profileDue && (await neverRefreshed(db, userId));
    // Reading gets a share of the deadline; drafting keeps the rest.
    const fetchDeadline = deps.deadlineAt === undefined ? undefined : Math.min(deps.deadlineAt, Date.now() + CONNECTOR_SHARE_MS);
    const snapshot = await connector.fetch(connectorUser, now, { deadlineAt: fetchDeadline, withStyleSamples: profileDue });
    const items = snapshotToItems(snapshot, user, now);
    result.itemsSeen = items.length;
    result.itemsNew = await withUser(db, userId, (tx) => ingest(tx, userId, items, connector.source));
    // Only now that it's stored may the connector move its read cursor past it.
    await snapshot.commit?.();

    // The code-derived half of the profile (style from the user's own sent mail, key people,
    // commitments) runs before drafting, so these drafts already use the user's own sign-off.
    let derived: DerivedProfile | null = null;
    if (profileDue) derived = await refreshDerived(db, connectorUser, snapshot, now, connector.source, deps.fingerprintKey);

    const claimed = await withUser(db, userId, (tx) =>
      tx.query<InboxRow>(
        `update keel.inbox_items set claimed_at = $2::timestamptz, claim_run_id = $3
          where id in (
            select id from keel.inbox_items
             where user_id = $1 and processed_at is null
               and (claimed_at is null or claimed_at < $2::timestamptz - $5::interval)
             order by occurred_at, id
             limit $4
             for update skip locked)
          returning id, kind, external_id, occurred_at, counterpart_addr, counterpart_name, subject, body_text, payload`,
        [userId, iso(now), runId, deps.maxItemsPerPass ?? 25, CLAIM_TIMEOUT],
      ),
    );

    const ctx: PromptContext = { userName: user.display_name ?? user.email.split("@")[0]!, today: formatDay(now, user.timezone) };

    const estimate = (req: ModelRequest) => estimateMaxCostUsd(provider.price(provider.modelFor(req.task)), req);
    // A call may start only if its worst case still ends before the deadline (see WorkerDeps).
    const fitsDeadline = (calls: number): boolean =>
      deps.deadlineAt === undefined || Date.now() + calls * (provider.worstCaseMs ?? 0) <= deps.deadlineAt;
    // Before an item's first call, its whole worst-case path must fit. Otherwise an email could be
    // triaged, refused its draft, released, and re-triaged on every pass until the cap.
    const reserve = (reqs: ModelRequest[]): void => {
      if (!fitsDeadline(reqs.length)) throw new DeadlinePause();
      if (!guard.allows(reqs.reduce((sum, r) => sum + estimate(r), 0))) throw new BudgetPause();
    };
    const call = async <T>(req: ModelRequest, schema: ZodType<T>): Promise<StructuredResult<T>> => {
      if (!fitsDeadline(1)) throw new DeadlinePause();
      if (!guard.allows(estimate(req))) throw new BudgetPause();
      const res = await runStructured(provider, req, schema);
      const cost = costUsd(provider.price(res.completion.model), res.completion.usage);
      guard.record(cost);
      result.modelCalls++;
      result.costUsd += cost;
      const u = res.completion.usage;
      result.usage.inputTokens += u.inputTokens;
      result.usage.outputTokens += u.outputTokens;
      result.usage.cacheReadTokens += u.cacheReadTokens;
      result.usage.cacheWriteTokens += u.cacheWriteTokens;
      await withUser(db, userId, (tx) =>
        recordUsage(tx, { userId, now, provider: provider.name, model: res.completion.model, usage: res.completion.usage, costUsd: cost }),
      );
      return res;
    };

    // The model half of the profile: one batched call, real accounts only (the fixture user's
    // invented inbox gets the code-derived facts). Budgeted and deadline-checked like any call; a
    // pause leaves the refresh due for the next pass.
    const runProfileModel = async (): Promise<void> => {
      if (!derived) return;
      if (connector.source !== "google") return markDerivedOnly(db, userId, now);
      try {
        await refreshWithModel(db, userId, derived, ctx, now, async (req) => {
          const r = await call(req, ProfileOutput);
          return r.ok ? r.value : null;
        }, deps.fingerprintKey);
      } catch (err) {
        if (err instanceof BudgetPause || err instanceof DeadlinePause || err instanceof TransientModelError) return;
        throw err;
      }
    };
    // The first refresh runs before drafting, so onboarding shows a whole profile; the daily ones
    // run after, so drafting keeps priority.
    if (firstProfile) await runProfileModel();
    const profile = await withUser(db, userId, async (tx) => draftProfile(await listFactsTx(tx, userId)));

    const ordered = [...claimed.rows].sort(
      (a, b) => new Date(a.occurred_at).getTime() - new Date(b.occurred_at).getTime() || a.id.localeCompare(b.id),
    );
    for (const item of ordered) {
      try {
        const drafted = await processItem(deps, userId, user, item, ctx, now, { call, reserve }, profile);
        if (drafted) result.decisionsDrafted++;
      } catch (err) {
        if (err instanceof BudgetPause) {
          result.status = "paused_budget";
          break;
        }
        if (err instanceof DeadlinePause) {
          result.deadlineHit = true;
          break;
        }
        if (err instanceof TransientModelError) {
          await withUser(db, userId, (tx) =>
            tx.query("update keel.inbox_items set claimed_at = null, claim_run_id = null where id = $1 and processed_at is null", [item.id]),
          );
          continue;
        }
        throw err;
      }
    }

    // Anything this run claimed but did not finish (budget pause, deadline) goes back for the next pass.
    await withUser(db, userId, (tx) =>
      tx.query("update keel.inbox_items set claimed_at = null, claim_run_id = null where claim_run_id = $1 and processed_at is null", [runId]),
    );

    if (profileDue && !firstProfile && result.status === "ok" && !result.deadlineHit) await runProfileModel();

    if (result.decisionsDrafted > 0) {
      try {
        // The user's "decisions" switch and quiet hours decide (lib/push/notify.ts). Held back by
        // quiet hours = not queued: the morning brief carries the count.
        // Same deadline as the pass (ultron D-2): no push starts that could outlive maxDuration.
        result.pushSent =
          (await notifyIfAllowed(deps.push, db, userId, "decisions", draftedPayload(result.decisionsDrafted), now, { deadlineAt: deps.deadlineAt })) > 0;
      } catch {
        result.pushSent = false;
      }
    }
    return await finish(deps, result);
  } catch (err) {
    if (err instanceof ReconsentRequired) {
      // The connector already marked the connection and pushed "Reconnect Google". No retry: the
      // resolver skips this user until they sign in again.
      result.status = "needs_reconsent";
      result.error = "needs_reconsent";
      return await finish(deps, result);
    }
    result.status = "error";
    // Connector errors carry a fixed description only (never a response body or a token).
    result.error =
      err instanceof ConnectionUnusable || err instanceof TransientConnectorError ? err.message.slice(0, 200) : (err as Error).message.slice(0, 900);
    return await finish(deps, result);
  }
}

async function finish(deps: WorkerDeps, r: UserPassResult): Promise<UserPassResult> {
  if (r.runId === null) return r;
  await withUser(deps.db, r.userId, (tx) =>
    tx.query(
      `update keel.worker_runs set finished_at = $2::timestamptz, status = $3, items_seen = $4, items_new = $5,
         decisions_drafted = $6, model_calls = $7, cost_usd = $8, push_sent = $9, error = $10,
         input_tokens = $11, output_tokens = $12, cache_read_tokens = $13, cache_write_tokens = $14
       where id = $1`,
      [
        r.runId,
        iso(deps.now()),
        r.status,
        r.itemsSeen,
        r.itemsNew,
        r.decisionsDrafted,
        r.modelCalls,
        r.costUsd.toFixed(6),
        r.pushSent,
        r.error ?? null,
        r.usage.inputTokens,
        r.usage.outputTokens,
        r.usage.cacheReadTokens,
        r.usage.cacheWriteTokens,
      ],
    ),
  );
  return r;
}

// ---------------------------------------------------------------------------- one item

interface Budgeted {
  call: <T>(req: ModelRequest, schema: ZodType<T>) => Promise<StructuredResult<T>>;
  reserve: (reqs: ModelRequest[]) => void;
}

interface NewDecision {
  kind: DecisionKind;
  title: string;
  who: string;
  why: string;
  context: DecisionContext;
  draft: Draft;
  model: string;
}

async function markProcessed(tx: Queryable, itemId: string, outcome: string): Promise<void> {
  await tx.query("update keel.inbox_items set processed_at = now(), outcome = $2 where id = $1", [itemId, outcome.slice(0, 64)]);
  // Retention: the raw body goes as soon as the item is settled, drafted or not. Nothing of it stays.
  await tx.query(`update keel.inbox_items set ${PURGE_SET}, purged_at = now() where id = $1 and purged_at is null`, [itemId]);
}

async function settle(deps: WorkerDeps, userId: string, item: InboxRow, outcome: string, decision?: NewDecision): Promise<boolean> {
  return withUser(deps.db, userId, async (tx) => {
    let inserted = false;
    if (decision) {
      const r = await tx.query(
        `insert into keel.decisions (user_id, inbox_item_id, kind, title, who, why, context, draft, model)
         values ($1, $2, $3, $4, $5, $6, $7::jsonb, $8::jsonb, $9)
         on conflict (user_id, inbox_item_id, kind) do nothing
         returning id`,
        [
          userId,
          item.id,
          decision.kind,
          decision.title.slice(0, 200),
          decision.who.slice(0, 400),
          decision.why.slice(0, 1000),
          JSON.stringify(decision.context),
          JSON.stringify(decision.draft),
          decision.model.slice(0, 120),
        ],
      );
      inserted = r.rows.length > 0;
    }
    await markProcessed(tx, item.id, outcome);
    return inserted;
  });
}

/**
 * The sender line on the card: the real address FIRST, the sender-chosen display name after it,
 * so "Name <someone@trusted.example>" can never sit where the address belongs (ultron P2-4).
 */
export function whoLine(addr: string, name: string | null): string {
  return name ? `${addr} (${name})` : addr;
}

function firstNameOf(name: string | null, addr: string): string {
  const n = (name ?? "").split(/[\s,]+/).filter(Boolean)[0];
  return n || addr;
}

function reSubject(subject: string | null): string {
  const s = cleanSingleLine(subject ?? "", 280) || "(no subject)";
  return /^re:/i.test(s) ? s : `Re: ${s}`;
}

function excerpt(text: string | null): string | null {
  if (!text) return null;
  const chars = [...text];
  return chars.length > 600 ? `${chars.slice(0, 597).join("")}...` : text;
}

async function processItem(
  deps: WorkerDeps,
  userId: string,
  user: UserRow,
  item: InboxRow,
  ctx: PromptContext,
  now: Date,
  budget: Budgeted,
  profile: DraftProfile | null,
): Promise<boolean> {
  const { call, reserve } = budget;
  const tz = user.timezone;
  const providerTag = (model: string) => `${deps.provider.name}:${model}`;
  const occurred = new Date(item.occurred_at);

  if (item.kind === "email_in") {
    const addr = item.counterpart_addr ?? "";
    const input = { fromName: item.counterpart_name, fromAddr: addr, subject: item.subject, body: item.body_text };
    // The user's roles ride the EXISTING triage call as a fenced, numbered list: the fallback filing
    // for "Still open in your head" costs no extra model call (lib/loops.ts maps by relation first).
    const roleKeys = (profile?.roles ?? []).map((r) => r.key);
    const triageReq = triageRequest(input, ctx, (profile?.roles ?? []).map((r) => r.label));
    // The user's style and who this sender is to them reach the model fenced, as data.
    const draftReq = replyDraftRequest(input, ctx, hintsFor(profile, addr));
    const replyTo = typeof item.payload.replyTo === "string" ? item.payload.replyTo : null;
    reserve([triageReq, draftReq]);
    const triage = await call(triageReq, TriageOutput);
    if (!triage.ok) return settle(deps, userId, item, `triage_${triage.reason}`);
    if (triage.value.action === "none") return settle(deps, userId, item, "triage_none");

    const draft = await call(draftReq, DraftOutput);
    if (!draft.ok) return settle(deps, userId, item, `draft_${draft.reason}`);
    const name = item.counterpart_name;
    const roleHint = roleFromTriage(triage.value.role, roleKeys);
    return settle(deps, userId, item, "drafted", {
      kind: "reply",
      title: `Reply to ${name ?? addr}`,
      who: whoLine(addr, name),
      why: `${firstNameOf(name, addr)} wrote ${relativeAgo(occurred, now)} ("${cleanSingleLine(item.subject, 160)}") and has not had a reply.`,
      context: {
        excerpt: excerpt(item.body_text),
        occurredAt: occurred.toISOString(),
        suspicious: triage.value.suspicious,
        // A Reply-To that differs from From is shown, never silently preferred (ultron G13).
        ...(replyTo ? { facts: [["Reply-To (not used)", replyTo]] as Array<[string, string]> } : {}),
        ...(roleHint ? { roleHint } : {}),
      },
      // Recipients and threading come from the stored headers, never from model output.
      draft: {
        kind: "reply",
        to: [{ email: addr, name }],
        subject: reSubject(item.subject),
        body: cleanOutbound(draft.value.body, 6000),
        inReplyTo: String(item.payload.threadId ?? item.external_id),
      },
      model: providerTag(draft.completion.model),
    });
  }

  if (item.kind === "email_awaiting_reply") {
    const addr = item.counterpart_addr ?? "";
    const days = Math.floor((now.getTime() - occurred.getTime()) / 86_400_000);
    const sentOn = formatDay(occurred, tz);
    const draft = await call(
      nudgeDraftRequest(
        { toName: item.counterpart_name, toAddr: addr, subject: item.subject, lastMessage: item.body_text, sentOn, daysWaiting: days },
        ctx,
        hintsFor(profile, addr),
      ),
      DraftOutput,
    );
    if (!draft.ok) return settle(deps, userId, item, `draft_${draft.reason}`);
    const shortName = (item.counterpart_name ?? addr).split(",")[0]!.trim();
    return settle(deps, userId, item, "drafted", {
      kind: "nudge",
      title: `Nudge ${shortName} on "${cleanSingleLine(item.subject, 120)}"`,
      who: whoLine(addr, item.counterpart_name),
      why: `You sent "${cleanSingleLine(item.subject, 160)}" on ${sentOn}. That was ${days} days ago and nobody has replied.`,
      context: {
        excerpt: excerpt(item.body_text),
        occurredAt: occurred.toISOString(),
        suspicious: false,
        facts: [
          ["Sent", sentOn],
          ["Waiting", `${days} days`],
        ],
      },
      draft: {
        kind: "nudge",
        to: [{ email: addr, name: item.counterpart_name }],
        subject: reSubject(item.subject),
        body: cleanOutbound(draft.value.body, 6000),
        inReplyTo: String(item.payload.threadId ?? item.external_id),
      },
      model: providerTag(draft.completion.model),
    });
  }

  // calendar_conflict
  const p = item.payload as {
    day: string;
    event: { externalId: string; title: string; start: string; end: string };
    other: { title: string; start: string; end: string };
    proposed: { start: string; end: string };
    attendees: Party[];
    dayEvents: Array<{ title: string; start: string; end: string }>;
  };
  const oldTime = formatClock(new Date(p.event.start), tz);
  const newTime = formatClock(new Date(p.proposed.start), tz);
  const otherTime = formatClock(new Date(p.other.start), tz);
  let body = "";
  let model = "none";
  if (p.attendees.length > 0) {
    // The conflicting event's title is NOT sent: its sender chose it, and this note goes to the
    // user's own attendees (ultron P2-3). The day and the two times are all the note needs.
    const draft = await call(
      calendarNoteRequest(
        {
          eventTitle: p.event.title,
          eventDescription: item.body_text,
          attendees: p.attendees.map((a) => a.name ?? a.email),
          day: p.day,
          oldTime,
          newTime,
        },
        ctx,
      ),
      DraftOutput,
    );
    if (!draft.ok) return settle(deps, userId, item, `draft_${draft.reason}`);
    body = cleanOutbound(draft.value.body, 6000);
    // The note goes to people other than whoever wrote the invite text: no links of any kind.
    if (containsLink(body)) return settle(deps, userId, item, "draft_has_link");
    model = providerTag(draft.completion.model);
  }
  const blocks: DayBlock[] = [
    ...p.dayEvents.map((e) => ({
      label: e.title,
      start: localDecimalHour(new Date(e.start), tz),
      end: localDecimalHour(new Date(e.end), tz),
      role: "other" as const,
    })),
    { label: p.event.title, start: localDecimalHour(new Date(p.event.start), tz), end: localDecimalHour(new Date(p.event.end), tz), role: "before" },
    {
      label: p.event.title,
      start: localDecimalHour(new Date(p.proposed.start), tz),
      end: localDecimalHour(new Date(p.proposed.end), tz),
      role: "after",
    },
  ];
  const names = p.attendees.map((a) => a.name ?? a.email);
  return settle(deps, userId, item, "drafted", {
    kind: "calendar_move",
    title: `Move ${p.event.title}`,
    who: names.length ? `With ${names.length > 1 ? `${names.slice(0, -1).join(", ")} and ${names[names.length - 1]}` : names[0]}` : "Only you",
    why:
      `${p.other.title} at ${otherTime} overlaps ${p.event.title} at ${oldTime} on ${p.day}. ` +
      `${newTime} is the next open slot on your calendar that day. Keel can't see the attendees' calendars, so the note asks them.`,
    context: { excerpt: null, occurredAt: occurred.toISOString(), suspicious: false, day: { label: p.day, blocks } },
    draft: {
      kind: "calendar_move",
      event: { externalId: p.event.externalId, title: p.event.title, from: { start: p.event.start, end: p.event.end }, to: p.proposed },
      notify: { to: p.attendees, subject: `${cleanSingleLine(p.event.title, 160)} moved to ${newTime}`, body },
    },
    model,
  });
}
