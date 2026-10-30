import type { Party } from "../types";

// What the worker reads. Phase 1 has exactly one implementation, the fixture. A Gmail/Calendar
// connector (phase 2, after ultron) implements the same interface with the stored OAuth tokens.
// Everything a connector returns is UNTRUSTED except ids and timestamps.

export interface InboundEmail {
  externalId: string;
  threadId: string;
  receivedAt: Date;
  fromAddr: string;
  fromName: string | null;
  subject: string;
  body: string;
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
}

export interface ConnectorSnapshot {
  inbound: InboundEmail[];
  awaiting: AwaitingReply[];
  events: CalendarEvent[];
}

export interface ConnectorUser {
  id: string;
  email: string;
  timezone: string;
}

export interface Connector {
  readonly source: "fixture";
  fetch(user: ConnectorUser, now: Date): Promise<ConnectorSnapshot>;
}
