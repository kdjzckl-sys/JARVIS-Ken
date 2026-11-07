// Types shared by the server and the client console. This file imports nothing, so a client
// component can use it without pulling a server module across the RSC boundary.

export type DecisionKind = "reply" | "calendar_move" | "nudge";
/**
 * Which executor runs an approval. Phase 1 wires only "fake" (the DB CHECK allows nothing else);
 * the other names exist so every safety string is chosen from the executor actually wired, never
 * from the send flag (ultron P2-5 / G5).
 */
export type ExecutorName = "fake" | "gmail" | "gcal";
/**
 * handed_off: a real-source decision the user approved. Keel opened a pre-filled Gmail compose
 * window (and, for a calendar move, the event in Google Calendar); the user sends or moves it there.
 * Keel never sends.
 */
export type DecisionStatus = "pending" | "held" | "killed" | "approved" | "executed" | "blocked" | "failed" | "handed_off";
export type DecideAction = "approve" | "hold" | "kill";
/** Where the decision's inbox item came from. Only "fixture" ever reaches the (fake) executor. */
export type ItemSource = "fixture" | "gmail" | "gcal";

/** What Approve hands to the user for a real-source decision. Every URL is built by code. */
export interface HandoffLinks {
  /** Gmail compose, pre-filled. null for a calendar move with nobody to tell. */
  composeUrl: string | null;
  /** "copy": the draft didn't fit in a link, so composeUrl carries To and Subject only and the console offers Copy draft. */
  mode: "url" | "copy";
  /** The draft text, only in "copy" mode. */
  copyBody: string | null;
  /** Google Calendar's own page for the event (calendar moves): the user moves it there. */
  eventUrl: string | null;
  /**
   * The phone paths (docs: v1/PHONE.md trap 2). Same recipients as composeUrl, every value encoded,
   * built by the same code from the thread's headers. null where composeUrl is null.
   *   mailtoUrl         RFC 6068 mailto: (the device's mail app; iPhone, any phone)
   *   androidIntentUrl  intent: for the Gmail app's compose (Android Chrome), falling back to composeUrl
   * In "copy" mode both carry To and Subject only, like composeUrl.
   */
  mailtoUrl?: string | null;
  androidIntentUrl?: string | null;
}

export interface Party {
  email: string;
  name: string | null;
}

export interface TimeRange {
  start: string; // ISO instant
  end: string;
}

export type Draft =
  | { kind: "reply"; to: Party[]; subject: string; body: string; inReplyTo: string }
  | { kind: "nudge"; to: Party[]; subject: string; body: string; inReplyTo: string }
  | {
      kind: "calendar_move";
      event: { externalId: string; title: string; from: TimeRange; to: TimeRange };
      notify: { to: Party[]; subject: string; body: string };
    };

export interface DayBlock {
  label: string;
  start: number; // local decimal hour, 10.5 = 10:30
  end: number;
  role: "other" | "before" | "after";
}

export interface DecisionContext {
  /** What the sender wrote, sanitized. Shown so the user judges the reply against the real text. */
  excerpt: string | null;
  occurredAt: string;
  /** Advisory only: the triage model thought the message tries to instruct Keel. Nothing depends on it. */
  suspicious: boolean;
  facts?: Array<[string, string]>;
  day?: { label: string; blocks: DayBlock[] };
  /**
   * The triage step's guess at which of the user's roles this mail belongs to: a role fact KEY,
   * picked from an enum of the user's own keys at triage time. Fallback only: code maps the
   * counterpart's relation first (lib/loops.ts), and a hint that no longer names a role is ignored.
   */
  roleHint?: string;
}

/** One capability a Google grant confers (or doesn't). Derived from the stored scopes, never hardcoded. */
export interface Capability {
  id: "read_mail" | "read_calendar" | "send_mail" | "change_mail" | "forward_mail" | "change_calendar";
  label: string;
  /** The granted scopes that confer this capability; empty = not granted. */
  via: string[];
}

export interface GrantView {
  /** Each granted scope exactly as Google returned it, with plain words. */
  scopes: Array<{ scope: string; label: string; known: boolean }>;
  /** What the grant allows (via non-empty) and what it doesn't (via empty), in one list. */
  capabilities: Capability[];
  canSend: boolean;
  /**
   * The grant carries a scope beyond Keel's read-only set: the same test the OAuth callback and
   * every refresh use to revoke and refuse (scopeViolation === "excess_scopes").
   */
  excess: boolean;
}

/**
 * "Still open in your head": one tab per role from the user's profile, holding the pending
 * decisions (replies, follow-ups, calendar moves) whose counterpart maps to it. Empty roles are
 * not listed, so a tab disappears once it is cleared.
 */
export interface LoopTab {
  /** A role fact key, or "other". */
  key: string;
  label: string;
  count: number;
  /** Whole days since the oldest loop in the tab started (the mail arrived or was sent). */
  oldestDays: number;
  /** Pending decision ids in queue order. */
  ids: string[];
}

export interface DecisionView {
  id: string;
  kind: DecisionKind;
  status: DecisionStatus;
  title: string;
  who: string;
  why: string;
  context: DecisionContext;
  draft: Draft;
  draftVersion: number;
  model: string;
  createdAt: string;
  heldUntil: string | null;
  decidedAt: string | null;
  /** For decided items: what actually happened (from the executions table). */
  outcome: string | null;
  /**
   * Open items only: the whole sanitized source text the model read (the inbound message, the
   * message you sent, or the event description). The card shows a 600-character excerpt; this is
   * "show the full message" (ultron P2-4). null for decided items, and null once the raw body is
   * purged (v1.1 retention: once drafted, at the latest 24 h after ingest).
   */
  fullText: string | null;
  source: ItemSource;
  /** Real sources: the original message in Gmail, for reading it whole after its body was purged here. */
  sourceUrl: string | null;
  /** handed_off items: the links again, rebuilt from the frozen draft, in case the first window was closed. */
  handoff: HandoffLinks | null;
}

export interface AccountView {
  /** "google": a real account, every approval is a hand-off. "fixture": the dev user's invented inbox. */
  kind: "google" | "fixture";
  googleEmail: string | null;
  connection: "active" | "needs_reconsent" | "revoked" | "error" | null;
  onboarded: boolean;
  /**
   * ISO time before which Keel gave up on inbox mail because more had piled up than it could list
   * (ultron R-1), when that happened in the last 7 days; otherwise null.
   */
  skippedMailBefore: string | null;
  /**
   * ISO time Google ends a Testing-mode grant, from day 5 of its 7 until it ends (the re-consent
   * banner); otherwise null.
   */
  reconsentBy: string | null;
  /** What the stored Google grant can do, from its scopes. null: no Google connection. */
  grant: GrantView | null;
  /** Executions by a real executor, all time. The schema allows only 'fake', so this reads 0. */
  sentByKeel: number;
}

export interface RunView {
  startedAt: string;
  finishedAt: string | null;
  status: "running" | "ok" | "paused_budget" | "error";
  decisionsDrafted: number;
  itemsSeen: number;
}

export interface QueueView {
  /** timeZone: the account's IANA zone. Every time on the console is formatted in it, on the server and the device alike. */
  user: { displayName: string | null; email: string; timeZone: string };
  /** lib/queue/sync.ts queueVersion() of the data this view was built from: the poll compares against it. */
  version: string;
  pending: DecisionView[];
  /** The pending decisions grouped by role (lib/loops.ts). */
  loops: LoopTab[];
  recent: DecisionView[];
  lastRun: RunView | null;
  budget: { spentUsd: number; capUsd: number; paused: boolean };
  sendEnabled: boolean;
  /** The executor wired on this server. Every "what happens if you approve" string derives from it. */
  executor: ExecutorName;
  account: AccountView;
  devTools: boolean;
  fetchedAt: string;
}

export interface DecideResponse {
  ok: boolean;
  status: DecisionStatus | null;
  code: string | null;
  message: string;
  /** Set when Approve handed a real-source decision to Gmail. */
  handoff?: HandoffLinks | null;
}

/** "What Keel knows about you": one derived fact, as the profile page shows it. */
export type ProfileKind = "person" | "role" | "style" | "commitment";
export interface ProfileFactView {
  id: string;
  kind: ProfileKind;
  key: string;
  value: Record<string, unknown>;
  sourceKind: "gmail" | "gcal" | "fixture" | "user";
  sourceIds: string[];
  userEdited: boolean;
  observedAt: string;
}

/**
 * A draft that still contains a fill-in can't be approved; the human must finish it. Matches the
 * OPENING of a marker only, so a malformed one still blocks: a space after the brackets, a "]"
 * inside it, no closing brackets, any length, any case. Not global: .test() stays stateless.
 */
export const FILL_IN_RE = /\[\[\s*fill\b/i;

/** For highlighting only (the gate is FILL_IN_RE): a marker from its opening to "]]" or line end. */
export const FILL_IN_SPAN_RE = /(\[\[\s*fill\b[^\n]*?(?:\]\]|$))/gim;

export function draftBody(d: Draft): string {
  return d.kind === "calendar_move" ? d.notify.body : d.body;
}

export function withDraftBody(d: Draft, body: string): Draft {
  return d.kind === "calendar_move" ? { ...d, notify: { ...d.notify, body } } : { ...d, body };
}
