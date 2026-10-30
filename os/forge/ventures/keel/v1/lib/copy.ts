import type { DecisionKind, ExecutorName } from "./types";

// Every sentence that tells the user what approving does, or what already happened, lives here
// and is chosen from the executor actually wired (or, for a past decision, the executor recorded
// on its execution row). Never from the send flag alone: a console that says "nothing actually
// leaves Keel" while a real executor sends would defeat the one human control (ultron P2-5 / G5).
// Client-safe: imports types only.

/** True when approving reaches a real mailbox or calendar. Anything but "fake" is live. */
function isLive(executor: ExecutorName): boolean {
  return executor !== "fake";
}

/** The top-bar chip. */
export function chipText(executor: ExecutorName, sendEnabled: boolean): { text: string; off: boolean } {
  if (!sendEnabled) return { text: "Sending is off", off: true };
  return isLive(executor) ? { text: "Sends are live", off: false } : { text: "Sends are simulated", off: false };
}

/** The second half of "If you approve: ...". */
export function effectSuffix(executor: ExecutorName, sendEnabled: boolean, kind: DecisionKind): string {
  if (!sendEnabled) return "Sending is switched off on this server, so approving records your decision and nothing is sent.";
  if (isLive(executor)) {
    return kind === "calendar_move"
      ? "This is real: approving moves the event on your calendar right away."
      : "This is real: approving sends it right away.";
  }
  return "Phase 1: a fake executor records it, and nothing actually leaves Keel.";
}

/** The approve response after the executor reported success. */
export function executedMessage(executor: ExecutorName, effect: "send_email" | "move_event"): string {
  if (isLive(executor)) return effect === "move_event" ? "Approved. The event was moved." : "Approved and sent.";
  return effect === "move_event"
    ? "Approved. The phase-1 fake executor recorded the move; your real calendar was not touched."
    : "Approved. The phase-1 fake executor recorded it; nothing actually left Keel.";
}

/** The approve response when the executor threw. A live send can fail AFTER it left. */
export function executorFailedMessage(executor: ExecutorName): string {
  return isLive(executor)
    ? "The send failed or timed out, and it may still have gone out. Check before you approve again."
    : "The send failed. Nothing was sent; approve again to retry.";
}

/** The ledger line for a decided item, from the executor on its latest execution row. */
export function executedOutcome(executor: ExecutorName | null, kind: DecisionKind): string {
  if (executor === null) return "Approved.";
  return executedMessage(executor, kind === "calendar_move" ? "move_event" : "send_email");
}

export function failedOutcome(executor: ExecutorName | null): string {
  if (executor === null || isLive(executor)) {
    return "The send failed or timed out, and it may still have gone out. Check before you approve again.";
  }
  return "The send failed, so nothing was sent. Approve again to retry.";
}

/** The notification-style line above the headline. */
export function waitingLine(executor: ExecutorName, pending: number, hasRun: boolean): string {
  if (pending > 0) {
    const head = `${pending} decision${pending === 1 ? " is" : "s are"} drafted and waiting for you.`;
    return isLive(executor) ? `${head} None of ${pending === 1 ? "it" : "them"} has been sent.` : `${head} Nothing has been sent.`;
  }
  if (!hasRun) return "Keel hasn't run a pass for you yet.";
  return isLive(executor) ? "Nothing is waiting for you." : "Nothing is waiting for you. Nothing has been sent.";
}
