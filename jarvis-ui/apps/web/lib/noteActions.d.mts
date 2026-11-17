/**
 * Types for lib/noteActions.mjs. The implementation is .mjs so `node --test` loads it directly
 * (noteActions.test.mjs); this file lets the route handlers consume it without an implicit `any`.
 */
export interface CallbackWindow {
  from: string;
  to: string;
  label: string;
}

export interface Callback {
  /** The day it is due (never before today: a missed day is due now). */
  date: string;
  /** The day he actually asked for. */
  asked: string;
  time: string | null;
  window: CallbackWindow | null;
  overdue: boolean;
  /** The segment it came from. */
  from?: string;
}

export interface InstructionActions {
  email: boolean;
  callback: Callback | null;
  notInterested: { revisit: string | null } | null;
  badNumber: boolean;
  phoneGiven: string;
  called: boolean;
  /** The prospect asked to be removed: Lost + DO NOT CONTACT, outranks everything. */
  remove: boolean;
}

export interface PlanItem {
  key: string;
  raw: string;
  text: string;
  noteDate: string;
  pos: number;
  actions: InstructionActions;
}

export interface NotePatch {
  stage?: string;
  next_touch?: string;
  phone_verified?: boolean;
  appendNote?: string;
}

export interface NotePlan {
  items: PlanItem[];
  patch: NotePatch;
  callback: Callback | null;
  notInterested: { revisit: string | null; from: string } | null;
  email: boolean;
  remove: { from: string } | null;
  phonesGiven: string[];
  summary: string[];
}

export interface PlannableDeal {
  id: string;
  notes?: string;
  stage?: string;
  next_touch?: string;
  channels?: { phone?: string; phone_verified?: boolean } | null;
}

export type CallbackStatus = "due-now" | "later-today" | "today" | "passed" | "overdue" | "future";

export declare const EMAIL_INSTR_SOURCE: string;
export declare const EMAIL_INSTR: RegExp;
export declare function splitSegments(notes: string | null | undefined): string[];
export declare function instructsEmail(seg: string | null | undefined): boolean;
export declare function addDays(iso: string, n: number): string;
export declare function daysBetween(a: string, b: string): number;
export declare function weekday(iso: string): number;
export declare function datedSegment(seg: string, today: string): { date: string; body: string } | null;
export declare function whenDay(text: string, base: string): string | null;
export declare function whenTime(text: string): { time: string | null; window: CallbackWindow | null };
export declare function fmt12(hhmm: string): string;
export declare function parseInstruction(text: string, noteDate: string, today: string, ownPhone?: string): InstructionActions;
export declare function hashText(s: string): string;
export declare function segmentKey(id: string, seg: string): string;
export declare function planNoteActions(
  deal: PlannableDeal,
  ctx: { today: string; priorNotes?: string | null; seen?: (key: string) => boolean; windowDays?: number },
): NotePlan;
export declare function callbackStatus(
  cb: Pick<Callback, "date" | "time" | "window"> | null | undefined,
  today: string,
  nowMin: number,
): CallbackStatus | null;
export declare function callbackLabel(cb: Pick<Callback, "date" | "time" | "window"> | null | undefined): string;
