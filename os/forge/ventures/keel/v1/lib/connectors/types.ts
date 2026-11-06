import type { Party } from "../types";

// What the worker reads. Two implementations: the fixture (the dev user's invented inbox) and
// GoogleConnector (a user's own Gmail and Calendar, read-only). Everything a connector returns is
// UNTRUSTED except ids and timestamps, and all of it goes through snapshotToItems (the sanitizer)
// before it is stored or shown to a model.

export interface InboundEmail {
  externalId: string;
  threadId: string;
  receivedAt: Date;
  fromAddr: string;
  fromName: string | null;
  subject: string;
  body: string;
  /**
   * Every address in this message's From / To / Cc headers. The hand-off recipient rule: a reply
   * may only go to an address that is already in the thread, whatever a model or the mail says.
   * Reply-To is deliberately not in it. Optional: the fixture leaves it out and gets the sender.
   */
  participants?: string[];
  /** A Reply-To that differs from From: shown on the card, never silently preferred. */
  replyTo?: string | null;
}

/** A message the user sent that has had no reply. */
export interface AwaitingReply {
  externalId: string;
  threadId: string;
  sentAt: Date;
  toAddr: string;
  toName: string | null;
  subject: string;
  lastBody: string;
  /** Every address in the thread's headers (see InboundEmail.participants). */
  participants?: string[];
}

/** The user's own response to an event (Google: the `self` attendee's responseStatus). */
export type SelfResponse = "accepted" | "tentative" | "needsAction" | "declined";

export interface CalendarEvent {
  externalId: string;
  title: string;
  description: string | null;
  start: Date;
  end: Date;
  organizerSelf: boolean;
  /**
   * Anyone can put an invite on the user's calendar (Gmail adds them by default), so an event is
   * a real commitment only if the user organizes it or accepted it. needsAction and declined
   * events never count as conflicts (ultron P2-3).
   */
  selfResponse: SelfResponse;
  attendees: Party[];
  /** Set on an instance of a recurring event: the series id ("standing commitments"). */
  recurringEventId?: string | null;
  /** Google's own link to the event. The hand-off opens it; Keel never moves an event. */
  htmlLink?: string | null;
}

/** One message the user sent, for the writing-style profile. Read in memory, never stored. */
export interface SentSample {
  externalId: string;
  sentAt: Date;
  /** The user's own text, with quoted replies removed. */
  body: string;
}

/** Metadata of a message the user sent (no body), for "key people". */
export interface SentMeta {
  externalId: string;
  sentAt: Date;
  to: Party[];
  subject: string;
}

export interface ConnectorSnapshot {
  inbound: InboundEmail[];
  awaiting: AwaitingReply[];
  events: CalendarEvent[];
  sentSamples?: SentSample[];
  sentMeta?: SentMeta[];
  /**
   * Set when this pass gave up on inbox mail received before this time, because more had piled up
   * than one pass can list (ultron R-1). Recorded on commit and shown on the console.
   */
  skippedBefore?: Date;
  /**
   * Called once the snapshot is safely ingested (Google: advances the read cursor). A pass that
   * fails before that leaves the cursor where it was, so nothing is skipped.
   */
  commit?: () => Promise<void>;
}

export interface ConnectorUser {
  id: string;
  email: string;
  timezone: string;
}

export interface FetchOptions {
  /** Wall-clock ms after which no upstream call may still be running (ultron P3-4). */
  deadlineAt?: number;
  /** Read a few of the user's own sent messages for the writing-style profile (only when it is due). */
  withStyleSamples?: boolean;
}

export interface Connector {
  /** "fixture" ingests as source 'fixture'; "google" ingests mail as 'gmail' and calendar as 'gcal'. */
  readonly source: "fixture" | "google";
  fetch(user: ConnectorUser, now: Date, opts?: FetchOptions): Promise<ConnectorSnapshot>;
}

/** The connection needs the user to sign in with Google again (a dead refresh token). */
export class ReconsentRequired extends Error {
  constructor() {
    super("google: needs re-consent");
    this.name = "ReconsentRequired";
  }
}

/** Google was unreachable or busy (429, 5xx, timeout). No retry inside the pass: the next pass tries again. */
export class TransientConnectorError extends Error {
  constructor(what: string) {
    super(`google: ${what}`);
    this.name = "TransientConnectorError";
  }
}

/** The stored connection can't be used (unknown key id, tampered blob, not active). Never retried. */
export class ConnectionUnusable extends Error {
  constructor(reason: string) {
    super(`google: connection unusable (${reason})`);
    this.name = "ConnectionUnusable";
  }
}
