import { handoffMessage } from "../copy";
import { type Db, isUuid, withUser } from "../db/client";
import { isPlainEmail } from "../sanitize/untrusted";
import { type DecisionStatus, type Draft, FILL_IN_RE, type HandoffLinks, draftBody } from "../types";

// Approve, for a decision born from the user's own Gmail or Calendar: Keel NEVER sends. It records
// the approval and hands the user a pre-filled Gmail compose window; they press send in Gmail.
// A calendar move opens the event's own Google Calendar page, where the user moves it, plus a
// compose window for the note to the attendees.
//
// This module has no path to an executor: it does not import lib/send/executor.ts or fake.ts, and
// tests/handoff.test.ts asserts that a real-source approval never reaches the executor's perform step.
// (Don't write the method call in a comment: send-invariant.test.ts counts its call sites as text.)
//
// Recipient rule (security): every address in the compose `to` must already appear in that
// thread's headers or that event's attendee list, as stored at ingest. A model's output never
// chooses a recipient, so an email that says "forward this to x@evil" can't redirect anything,
// and neither can a tampered draft.

export const GMAIL_COMPOSE = "https://mail.google.com/mail/";
/** Past this many characters a compose link is unreliable; fall back to Copy draft. */
export const MAX_COMPOSE_URL = 1800;

export type HandoffDenial =
  | "no_session"
  | "approval_invalid"
  | "decision_invalid"
  | "draft_changed"
  | "needs_fill_in"
  | "wrong_source"
  | "no_connection"
  | "recipient_not_in_thread";

const MESSAGES: Record<HandoffDenial, string> = {
  no_session: "Sign in again to approve.",
  approval_invalid: "That approval isn't valid. Nothing was opened.",
  decision_invalid: "This decision is no longer open.",
  draft_changed: "The draft changed after you approved it. Review it and approve again.",
  needs_fill_in: "The draft still has a blank to fill in.",
  wrong_source: "This draft didn't come from your connected Google account.",
  no_connection: "Keel isn't connected to your Google account. Reconnect Google, then approve again.",
  recipient_not_in_thread: "That draft is addressed to someone who isn't in the original thread, so Keel refused it.",
};

export type HandoffResult =
  | { ok: true; status: "handed_off"; handoffId: string; handoff: HandoffLinks; message: string }
  | { ok: false; code: HandoffDenial; status: DecisionStatus | null; message: string };

function deny(code: HandoffDenial, status: DecisionStatus | null = null): HandoffResult {
  return { ok: false, code, status, message: MESSAGES[code] };
}

/** Gmail's compose URL, every value percent-encoded. */
export function composeUrl(p: { to: string[]; subject: string; body: string | null; authuser: string }): string {
  const q: Array<[string, string]> = [
    ["view", "cm"],
    ["fs", "1"],
    ["to", p.to.join(",")],
    ["su", p.subject],
  ];
  if (p.body !== null) q.push(["body", p.body]);
  q.push(["authuser", p.authuser]);
  return `${GMAIL_COMPOSE}?${q.map(([k, v]) => `${k}=${encodeURIComponent(v)}`).join("&")}`;
}

/**
 * RFC 6068 mailto: for the phone hand-off. Addresses go in the path (each percent-encoded, comma
 * separated), subject and body in the query (percent-encoded; line breaks as %0D%0A, as 6068 asks).
 * The same `to` list as composeUrl: the caller passes the recipient-checked addresses only.
 */
export function mailtoUrl(p: { to: string[]; subject: string; body: string | null }): string {
  const q: Array<[string, string]> = [["subject", p.subject]];
  if (p.body !== null) q.push(["body", p.body.replace(/\r?\n/g, "\r\n")]);
  return `mailto:${p.to.map((a) => encodeURIComponent(a)).join(",")}?${q.map(([k, v]) => `${k}=${encodeURIComponent(v)}`).join("&")}`;
}

/** The Gmail app's Android package. An intent naming it opens nowhere else. */
export const GMAIL_ANDROID_PACKAGE = "com.google.android.gm";

/**
 * An Android intent: URL (developer.chrome.com/docs/android/intents) that hands the mailto: data to the
 * Gmail app's compose screen. Chrome launches it only from a user gesture. If Gmail is not installed,
 * Chrome opens S.browser_fallback_url: the web compose URL (https://mail.google.com only). Every
 * value is percent-encoded, so no field can add a ';' and smuggle in another intent extra.
 */
export function androidGmailIntentUrl(mailto: string, fallbackComposeUrl: string): string {
  const rest = mailto.slice("mailto:".length);
  return `intent:${rest}#Intent;scheme=mailto;package=${GMAIL_ANDROID_PACKAGE};S.browser_fallback_url=${encodeURIComponent(fallbackComposeUrl)};end`;
}

/** The addresses a draft may go to: whoever is in the thread's headers or the event's attendee list. */
export function allowedRecipients(item: { kind: string; counterpart_addr: string | null; payload: Record<string, unknown> | null }): Set<string> {
  const out = new Set<string>();
  const add = (v: unknown) => {
    if (typeof v === "string") {
      const a = v.trim().toLowerCase();
      if (isPlainEmail(a)) out.add(a);
    }
  };
  const payload = item.payload ?? {};
  if (item.kind === "calendar_conflict") {
    for (const p of Array.isArray(payload.attendees) ? payload.attendees : []) add((p as { email?: unknown }).email);
    return out;
  }
  add(item.counterpart_addr);
  for (const a of Array.isArray(payload.participants) ? payload.participants : []) add(a);
  return out;
}

/** Google Calendar's own event page, as the Calendar API's htmlLink gives it. Anything else is refused. */
export function safeEventLink(raw: unknown): string | null {
  if (typeof raw !== "string" || raw.length > 600) return null;
  let u: URL;
  try {
    u = new URL(raw);
  } catch {
    return null;
  }
  if (u.protocol !== "https:" || u.username || u.password || u.port) return null;
  const ok =
    (u.hostname === "www.google.com" && u.pathname.startsWith("/calendar/")) ||
    (u.hostname === "calendar.google.com" && u.pathname.startsWith("/calendar/"));
  return ok ? u.toString() : null;
}

export type BuiltHandoff = { ok: true; links: HandoffLinks } | { ok: false; code: "recipient_not_in_thread" };

/** Build the hand-off links from a frozen draft. Pure: the same draft always gives the same links. */
export function buildHandoff(draft: Draft, allowed: ReadonlySet<string>, authuser: string, eventLink: string | null): BuiltHandoff {
  const to = draft.kind === "calendar_move" ? draft.notify.to : draft.to;
  const subject = draft.kind === "calendar_move" ? draft.notify.subject : draft.subject;
  const body = draftBody(draft);
  const addrs = to.map((p) => p.email.trim().toLowerCase());
  if (addrs.some((a) => !isPlainEmail(a) || !allowed.has(a))) return { ok: false, code: "recipient_not_in_thread" };

  const eventUrl = draft.kind === "calendar_move" ? safeEventLink(eventLink) : null;
  const hasNote = addrs.length > 0 && body.trim().length > 0;
  if (draft.kind === "calendar_move" && !hasNote) {
    return { ok: true, links: { composeUrl: null, mode: "url", copyBody: null, eventUrl } };
  }
  const phone = (compose: string, withBody: string | null) => {
    const mailto = mailtoUrl({ to: addrs, subject, body: withBody });
    return { mailtoUrl: mailto, androidIntentUrl: androidGmailIntentUrl(mailto, compose) };
  };
  const full = composeUrl({ to: addrs, subject, body, authuser });
  if (full.length <= MAX_COMPOSE_URL) {
    return { ok: true, links: { composeUrl: full, mode: "url", copyBody: null, eventUrl, ...phone(full, body) } };
  }
  const bare = composeUrl({ to: addrs, subject, body: null, authuser });
  return {
    ok: true,
    links: { composeUrl: bare, mode: "copy", copyBody: body, eventUrl, ...phone(bare, null) },
  };
}

/** The original message in Gmail (for reading it whole once its body is purged here). */
export function gmailMessageUrl(messageId: string, authuser: string): string | null {
  if (!/^[A-Za-z0-9_-]{6,64}$/.test(messageId)) return null;
  return `${GMAIL_COMPOSE}?authuser=${encodeURIComponent(authuser)}#all/${messageId}`;
}

const REAL_SOURCES: ReadonlySet<string> = new Set(["gmail", "gcal"]);

export function isRealSource(source: string | null | undefined): boolean {
  return !!source && REAL_SOURCES.has(source);
}

/**
 * Spend one approval on a real-source decision: consume it atomically, re-check the decision is
 * open, its version is the one approved and it has no blank left, check the recipient rule, then
 * record the hand-off and mark the decision handed_off. The DB repeats the core of it
 * (keel.handoffs_insert_guard: a consumed approval of this user and decision, real source only).
 */
export async function handOffApproval(
  db: Db,
  ctx: { userId: string; sessionId: string } | null,
  decisionId: unknown,
  approvalId: unknown,
): Promise<HandoffResult> {
  if (!ctx || !isUuid(ctx.userId) || !isUuid(ctx.sessionId)) return deny("no_session");
  if (!isUuid(decisionId) || !isUuid(approvalId)) return deny("approval_invalid");

  return withUser(db, ctx.userId, async (tx) => {
    const live = await tx.query<{ live: boolean }>("select keel.session_is_live($1) as live", [ctx.sessionId]);
    if (!live.rows[0]?.live) return deny("no_session");

    const a = await tx.query<{ id: string; draft_version: number }>(
      `update keel.approvals set consumed_at = now()
        where id = $1 and decision_id = $2 and user_id = $3 and session_id = $4
          and consumed_at is null and expires_at > now()
        returning id, draft_version`,
      [approvalId, decisionId, ctx.userId, ctx.sessionId],
    );
    const approval = a.rows[0];
    if (!approval) return deny("approval_invalid");

    const d = await tx.query<{
      status: DecisionStatus;
      draft_version: number;
      draft: Draft;
      source: string | null;
      item_kind: string;
      counterpart_addr: string | null;
      payload: Record<string, unknown> | null;
    }>(
      `select d.status, d.draft_version, d.draft, i.source, i.kind as item_kind, i.counterpart_addr, i.payload
         from keel.decisions d
         left join keel.inbox_items i on i.id = d.inbox_item_id and i.user_id = d.user_id
        where d.id = $1 and d.user_id = $2
        for update of d`,
      [decisionId, ctx.userId],
    );
    const decision = d.rows[0];
    if (!decision || !["pending", "held", "failed"].includes(decision.status)) return deny("decision_invalid", decision?.status ?? null);
    if (decision.draft_version !== approval.draft_version) return deny("draft_changed", decision.status);
    if (FILL_IN_RE.test(draftBody(decision.draft))) return deny("needs_fill_in", decision.status);
    if (!isRealSource(decision.source)) return deny("wrong_source", decision.status);

    const conn = await tx.query<{ google_email: string }>("select google_email from keel.google_connections where user_id = $1", [ctx.userId]);
    const authuser = conn.rows[0]?.google_email;
    if (!authuser) return deny("no_connection", decision.status);

    const eventLink = decision.draft.kind === "calendar_move" ? ((decision.payload?.event as { htmlLink?: unknown } | undefined)?.htmlLink ?? null) : null;
    const built = buildHandoff(
      decision.draft,
      allowedRecipients({ kind: decision.item_kind, counterpart_addr: decision.counterpart_addr, payload: decision.payload }),
      authuser,
      typeof eventLink === "string" ? eventLink : null,
    );
    if (!built.ok) return deny(built.code, decision.status);

    const h = await tx.query<{ id: string }>(
      `insert into keel.handoffs (user_id, decision_id, approval_id, draft_version, mode)
       values ($1, $2, $3, $4, $5) returning id`,
      [ctx.userId, decisionId, approval.id, approval.draft_version, built.links.mode],
    );
    await tx.query("update keel.decisions set status = 'handed_off', decided_at = now() where id = $1", [decisionId]);
    return {
      ok: true as const,
      status: "handed_off" as const,
      handoffId: h.rows[0]!.id,
      handoff: built.links,
      message: handoffMessage(decision.draft.kind, built.links.mode, built.links.composeUrl !== null),
    };
  });
}
