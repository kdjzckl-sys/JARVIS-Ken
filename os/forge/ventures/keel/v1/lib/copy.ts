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

// ---------------------------------------------------------------------------- hand-off mode
// A decision from the user's own Gmail or Calendar is never sent or moved by Keel. Approve opens it
// in Gmail (and the event in Google Calendar) and the user presses send there. So no string in
// this block may say it was sent or moved (tests/console-logic.test.ts holds every one of them to
// that).

/** The top-bar Permissions badge for a real account (brand/BRAND.md section 10). It opens the panel. */
export function handoffChip(): { text: string; off: boolean } {
  return { text: "Read-only. Can't send.", off: false };
}

/**
 * Where Approve hands a draft over on this device (components/Console.tsx picks it by feature detection):
 *   gmail-web  Gmail's compose page in the browser (the computer);
 *   gmail-app  the Gmail app's compose screen (Android, through an intent that falls back to gmail-web);
 *   mail-app   the device's mail app through mailto: (iPhone and other phones; Gmail if it is the default).
 * Each path's sentence is true for that path: the user presses send there, never Keel.
 */
export type HandoffPath = "gmail-web" | "gmail-app" | "mail-app";

const PATH_OPENS: Record<HandoffPath, string> = {
  "gmail-web": "Opens in Gmail; you send it.",
  "gmail-app": "Opens in the Gmail app; you send it.",
  "mail-app": "Opens in your mail app; you send it.",
};

/** The consequence under the Approve label, per path (brand/BRAND.md section 10). */
export const APPROVE_SUB_BY_PATH: Record<HandoffPath, string> = {
  "gmail-web": "Opens Gmail. You press send.",
  "gmail-app": "Opens the Gmail app. You press send.",
  "mail-app": "Opens your mail app. You press send.",
};

/** "If you approve: ..." for a real-source decision. */
export function handoffEffect(kind: DecisionKind, to: string, hasNote: boolean, path: HandoffPath = "gmail-web"): string {
  if (kind === "calendar_move") {
    return hasNote
      ? `Opens the event in Google Calendar for you to move, plus a note to ${to}. To: from the event's attendee list. ${PATH_OPENS[path]}`
      : "Opens the event in Google Calendar for you to move. No one else is invited, so there is no note.";
  }
  // The recipient is taken from the thread's own headers in code (lib/send/handoff.ts), never by a model.
  return `Addressed to ${to}. To: from this thread's headers. ${PATH_OPENS[path]}`;
}

const RESULT_WORD: Record<string, string> = {
  handed_off: "In Gmail",
  executed: "Approved",
  approved: "Approved",
  blocked: "Approved",
  held: "Held",
  killed: "Killed",
};

/**
 * The second of two racing taps (two devices, or two windows) gets the result that already exists.
 * It never opens Gmail again: that response carries no hand-off links.
 */
export function alreadyDecidedMessage(status: string): string {
  const word = RESULT_WORD[status] ?? "Decided";
  return status === "handed_off"
    ? `Already decided on another device or window: ${word}. Keel opened nothing new, and nothing was sent.`
    : `Already decided on another device or window: ${word}. Nothing was sent.`;
}

/** The line a device shows when a decision it had open was decided somewhere else. */
export function decidedElsewhereLine(status: string): string {
  return `Decided on another device or window: ${RESULT_WORD[status] ?? "Decided"}. Nothing was sent from here.`;
}

/** The approve response for a hand-off. */
export function handoffMessage(kind: DecisionKind, mode: "url" | "copy", hasCompose: boolean): string {
  if (!hasCompose) return "Opened the event in Google Calendar. Move it there; Keel changes nothing.";
  if (mode === "copy") {
    return "Opens in Gmail; you send it. The draft is too long for a link, so copy it and paste it into the Gmail window.";
  }
  return kind === "calendar_move"
    ? "The event opens in Google Calendar for you to move, and the note opens in Gmail; you send it."
    : "Opens in Gmail; you send it.";
}

/** The ledger line for a handed-off decision. */
export function handoffOutcome(kind: DecisionKind): string {
  return kind === "calendar_move"
    ? "Opened in Google Calendar and Gmail for you. Keel changes nothing itself."
    : "Opened in Gmail for you. Keel doesn't send; you do.";
}

/** The notification-style line for a real account. */
export function handoffWaitingLine(pending: number, hasRun: boolean): string {
  if (pending > 0) return `${pending} draft${pending === 1 ? " is" : "s are"} waiting for you. Keel never sends: you do, from Gmail.`;
  if (!hasRun) return "Keel hasn't read your mail yet.";
  return "Nothing is waiting for you.";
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
