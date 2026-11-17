import fs from "node:fs/promises";
import path from "node:path";
import { getVaultPath } from "@/lib/vault";
import { etDay, etToday } from "@/lib/day.mjs";
import { etMinutes } from "@/lib/openToday.mjs";
import { applyNotePatch, readDeals } from "@/lib/deals";
import type { PipelineKey } from "@/config/pipelines";
import {
  callbackLabel,
  callbackStatus,
  planNoteActions,
  type Callback,
  type CallbackStatus,
  type NotePatch,
} from "@/lib/noteActions.mjs";

/**
 * Run side of lib/noteActions.mjs. Kenneth 2026-11-16: "whenever I save the notes ... under certain
 * instructions ... you should be taking care of other things".
 *
 * Three callers, one function, one ledger:
 *   save   POST /api/lambo/deal          the board's editor drawer, right after his save lands
 *   dial   POST /api/dial/disposition    the note typed on a dial disposition
 *   sweep  POST /api/lambo/note-actions  os/auctus/dial/morning.ps1, daily 07:20 / 12:20 / 17:20 ET,
 *                                        for anything the two hooks missed (cockpit down, a note
 *                                        written by another path)
 *
 * The store (areas/auctus/lambo/note-actions.json) holds two things:
 *   applied    every instruction already acted on, keyed id:hash(segment). An instruction is acted on
 *              ONCE, so re-saving "call back tomorrow" never pushes next_touch again and his own edits
 *              after the fact stand.
 *   callbacks  the time or window a callback was asked for. deals.json carries a day (next_touch) and
 *              no time, and "call at 4pm" is worth nothing to the dialer at 9am.
 *
 * Never throws to a caller: a failed note action must never fail the save it rode in on. Writes are
 * serialized in-process (every writer is this one Node server).
 */

const STORE = "areas/auctus/lambo/note-actions.json";
const LOG = "runtime/note-actions.log";

export interface StoredCallback extends Callback {
  set: string;
}

export interface NoteActionsStore {
  version: 1;
  updated: string;
  applied: Record<string, { at: string; id: string; noteDate: string; text: string; did: string[] }>;
  callbacks: Record<string, StoredCallback>;
}

export interface NoteActionResult {
  id: string;
  title: string;
  trigger: string;
  summary: string[];
  patch: NotePatch;
  email: boolean;
}

const empty = (): NoteActionsStore => ({ version: 1, updated: "", applied: {}, callbacks: {} });

export async function readNoteActions(): Promise<NoteActionsStore> {
  try {
    const raw = await fs.readFile(path.join(getVaultPath(), STORE), "utf8");
    const doc = JSON.parse(raw.replace(/^﻿/, "")) as Partial<NoteActionsStore>;
    return {
      version: 1,
      updated: String(doc.updated || ""),
      applied: doc.applied && typeof doc.applied === "object" ? doc.applied : {},
      callbacks: doc.callbacks && typeof doc.callbacks === "object" ? doc.callbacks : {},
    };
  } catch {
    return empty();
  }
}

async function writeStore(store: NoteActionsStore): Promise<void> {
  const abs = path.join(getVaultPath(), STORE);
  const tmp = `${abs}.${process.pid}.tmp`;
  await fs.writeFile(tmp, JSON.stringify(store, null, 1), "utf8");
  // Windows: a reader holding the file makes rename throw EPERM/EBUSY for a moment. Retry briefly.
  for (let i = 0; ; i += 1) {
    try {
      await fs.rename(tmp, abs);
      return;
    } catch (err) {
      if (i >= 6) throw err;
      await new Promise((r) => setTimeout(r, 50 * 2 ** i));
    }
  }
}

async function log(lines: string[]): Promise<void> {
  if (!lines.length) return;
  try {
    const stamp = new Date().toLocaleString("sv-SE", { timeZone: "America/New_York" });
    await fs.appendFile(path.join(getVaultPath(), LOG), lines.map((l) => `${stamp}  ${l}\n`).join(""), "utf8");
  } catch {
    /* the log is a convenience; the store is the record */
  }
}

let chain: Promise<unknown> = Promise.resolve();
function serialize<T>(fn: () => Promise<T>): Promise<T> {
  const run = chain.then(fn, fn);
  chain = run.catch(() => undefined);
  return run;
}

/**
 * Plan and apply for one lead (`id`) or the whole book. `priorNotes` is the note text before this save
 * (save path only): text that isn't in it is new, so his, even without a date stamp. `extraText` is a
 * dial-console note, which lives in the log, not in deals.json; when it carries an instruction it is
 * appended to the deal under his date stamp so the board and the email lane both see it.
 */
export async function runNoteActions(
  key: PipelineKey,
  opts: { id?: string; priorNotes?: string | null; extraText?: string; trigger: "save" | "dial" | "sweep" },
): Promise<NoteActionResult[]> {
  if (key !== "auctus") return [];
  return serialize(async () => {
    try {
      const store = await readNoteActions();
      const file = await readDeals(key);
      const today = etToday();
      const at = new Date().toISOString();
      const results: NoteActionResult[] = [];
      const lines: string[] = [];
      for (const deal of file.deals) {
        if (opts.id && deal.id !== opts.id) continue;
        const stamp = `${+today.slice(5, 7)}/${+today.slice(8, 10)}: `;
        const extra = (opts.extraText || "").trim();
        const subject = extra ? { ...deal, notes: `${deal.notes || ""}\n\n${stamp}${extra}` } : deal;
        const plan = planNoteActions(subject, {
          today,
          priorNotes: opts.id ? (extra ? deal.notes || "" : opts.priorNotes ?? null) : null,
          seen: (k) => k in store.applied,
        });
        if (!plan.items.length) continue;
        const patch: NotePatch & { appendNote?: string } = { ...plan.patch };
        // Copy the dial note into the deal only when the note ITSELF carried an instruction.
        const dialNote = `${stamp}${extra}`;
        const dialActed = Boolean(extra) && plan.items.some((it) => dialNote.includes(it.raw) &&
          (it.actions.email || it.actions.callback || it.actions.notInterested || it.actions.badNumber || it.actions.remove));
        // Keep the plan's own note (a DO NOT CONTACT marker) when the dial note is copied in too.
        if (dialActed) patch.appendNote = plan.patch.appendNote ? `${dialNote}\n\n${plan.patch.appendNote}` : dialNote;
        if (Object.keys(patch).length) await applyNotePatch(key, deal.id, patch, opts.trigger);
        for (const it of plan.items) {
          store.applied[it.key] = { at, id: deal.id, noteDate: it.noteDate, text: it.raw.slice(0, 240), did: plan.summary };
        }
        if (plan.callback) store.callbacks[deal.id] = { ...plan.callback, set: at };
        else if (plan.patch.stage === "lost") delete store.callbacks[deal.id];
        results.push({ id: deal.id, title: deal.title, trigger: opts.trigger, summary: plan.summary, patch: plan.patch, email: plan.email });
        if (plan.summary.length) lines.push(`${opts.trigger.padEnd(5)}  ${deal.id}  ${plan.summary.join("; ")}`);
      }
      // Drop callbacks more than two weeks past: the dialer only ever looks at today's.
      const cutoff = new Date(Date.parse(`${today}T12:00:00Z`) - 14 * 86_400_000).toISOString().slice(0, 10);
      for (const [id, cb] of Object.entries(store.callbacks)) if (cb.date < cutoff) delete store.callbacks[id];
      if (results.length) {
        store.updated = at;
        await writeStore(store);
        await log(lines);
      }
      return results;
    } catch (err) {
      await log([`ERROR ${opts.trigger} ${opts.id || "*"}: ${(err as Error).message}`]);
      return [];
    }
  });
}

export interface LiveCallback {
  date: string;
  time: string | null;
  window: { from: string; to: string; label: string } | null;
  status: CallbackStatus | null;
  label: string;
  from?: string;
}

/** Today's callbacks (and overdue ones) by lead id, with their status against the ET clock now. */
export async function readLiveCallbacks(now: Date = new Date()): Promise<Map<string, LiveCallback>> {
  const store = await readNoteActions();
  const today = etDay(now);
  const nowMin = etMinutes(now);
  const out = new Map<string, LiveCallback>();
  for (const [id, cb] of Object.entries(store.callbacks)) {
    const status = callbackStatus(cb, today, nowMin);
    if (status === "future") continue;
    out.set(id, { date: cb.date, time: cb.time, window: cb.window, status, label: callbackLabel(cb), from: cb.from });
  }
  return out;
}
