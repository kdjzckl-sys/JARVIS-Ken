// Types shared by the server and the client console. This file imports nothing, so a client
// component can use it without pulling a server module across the RSC boundary.

export type DecisionKind = "reply" | "calendar_move" | "nudge";
export type DecisionStatus = "pending" | "held" | "killed" | "approved" | "executed" | "blocked" | "failed";
export type DecideAction = "approve" | "hold" | "kill";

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
}

export interface RunView {
  startedAt: string;
  finishedAt: string | null;
  status: "running" | "ok" | "paused_budget" | "error";
  decisionsDrafted: number;
  itemsSeen: number;
}

export interface QueueView {
  user: { displayName: string | null; email: string };
  pending: DecisionView[];
  recent: DecisionView[];
  lastRun: RunView | null;
  budget: { spentUsd: number; capUsd: number; paused: boolean };
  sendEnabled: boolean;
  devTools: boolean;
  fetchedAt: string;
}

export interface DecideResponse {
  ok: boolean;
  status: DecisionStatus | null;
  code: string | null;
  message: string;
}

/** A draft that still contains a fill-in can't be approved; the human must finish it. */
export const FILL_IN_RE = /\[\[fill:[^\]]{0,200}\]\]/i;

export function draftBody(d: Draft): string {
  return d.kind === "calendar_move" ? d.notify.body : d.body;
}

export function withDraftBody(d: Draft, body: string): Draft {
  return d.kind === "calendar_move" ? { ...d, notify: { ...d.notify, body } } : { ...d, body };
}
