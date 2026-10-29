import { randomUUID } from "node:crypto";
import type { Party, TimeRange } from "../types";

// What an approved decision does, and the phase-1 executor that does nothing but record it.

export type Effect =
  | { type: "send_email"; to: Party[]; subject: string; body: string; inReplyTo: string }
  | {
      type: "move_event";
      eventId: string;
      title: string;
      from: TimeRange;
      to: TimeRange;
      notify: { to: Party[]; subject: string; body: string } | null;
    };

export interface Executor {
  /** Phase 1 only has "fake". The executions.executor CHECK constraint enforces the same. */
  readonly name: "fake";
  perform(effect: Effect): Promise<{ ref: string }>;
}

const OUTBOX_LIMIT = 200;

/** Records what it would have sent or moved. Touches no network and no account. */
export class FakeExecutor implements Executor {
  readonly name = "fake" as const;
  readonly outbox: Array<{ ref: string; effect: Effect }> = [];

  async perform(effect: Effect): Promise<{ ref: string }> {
    const ref = `fake-${randomUUID()}`;
    this.outbox.push({ ref, effect: structuredClone(effect) });
    if (this.outbox.length > OUTBOX_LIMIT) this.outbox.shift();
    return { ref };
  }
}

let shared: FakeExecutor | undefined;

/** The process-wide executor for route handlers. Phase 1 can only ever return the fake. */
export function getExecutor(): Executor {
  shared ??= new FakeExecutor();
  return shared;
}
