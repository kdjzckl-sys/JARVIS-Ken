import { createHash } from "node:crypto";
import { type Db, type Queryable, isUuid, withUser } from "../db/client";
import type { DecisionStatus } from "../types";

// Two devices, one account (phone + computer). Server state is the single truth; each device asks
// "has anything changed?" cheaply and reloads the queue only when the answer is yes.
//
// The version is a hash of exactly what the queue view is built from: every decision that is open,
// held or decided in the last 24 hours (id, status, draft version, whether a hold has come due),
// the newest worker run and the Google connection's state. It reads three small indexed queries
// under RLS (withUser, as keel_user), never calls a model, never calls Google, and never returns
// anything but the hash: the poll leaks no mail.

/** Same 24-hour window as listQueue's "recent", so a decision ageing out changes the version too. */
const RECENT = "24 hours";

export async function queueVersionTx(tx: Queryable, userId: string, now: Date): Promise<string> {
  const at = now.toISOString();
  const d = await tx.query<{ id: string; status: string; draft_version: number; due: boolean }>(
    `select d.id, d.status, d.draft_version, (d.status = 'held' and d.held_until <= $2::timestamptz) as due
       from keel.decisions d
      where d.user_id = $1
        and (d.status in ('pending', 'failed', 'held') or d.decided_at > $2::timestamptz - $3::interval)
      order by d.id`,
    [userId, at, RECENT],
  );
  // How many passes, and the newest one's state: a new pass always moves the count, even when two
  // passes share a start time (the console's "Last read at" comes from the newest run).
  const run = await tx.query<{ id: string; status: string; finished_at: Date | string | null }>(
    `select (select count(*) from keel.worker_runs where user_id = $1)::text as id, status, finished_at
       from keel.worker_runs where user_id = $1 order by started_at desc limit 1`,
    [userId],
  );
  const conn = await tx.query<{ status: string | null; scopes: string[] | null }>(
    "select status, scopes from keel.google_connections where user_id = $1",
    [userId],
  );
  const h = createHash("sha256");
  for (const r of d.rows) h.update(`d|${r.id}|${r.status}|${r.draft_version}|${r.due ? 1 : 0}\n`);
  const w = run.rows[0];
  if (w) h.update(`r|${w.id}|${w.status}|${w.finished_at ? new Date(w.finished_at).toISOString() : ""}\n`);
  const c = conn.rows[0];
  if (c) h.update(`c|${c.status ?? ""}|${(c.scopes ?? []).join(" ")}\n`);
  return h.digest("base64url").slice(0, 22);
}

export async function queueVersion(db: Db, userId: string, now: Date = new Date()): Promise<string> {
  return withUser(db, userId, (tx) => queueVersionTx(tx, userId, now));
}

/** The statuses a decision has once it has been decided (no longer open for Approve, Hold or Kill). */
const DECIDED: ReadonlySet<string> = new Set(["handed_off", "executed", "approved", "blocked", "held", "killed"]);

/** What the decision is now, when it is no longer open. null when it is open, missing or not this user's. */
export async function decidedStatus(db: Db, userId: string, decisionId: unknown, now: Date = new Date()): Promise<DecisionStatus | null> {
  if (!isUuid(decisionId)) return null;
  return withUser(db, userId, async (tx) => {
    const r = await tx.query<{ status: DecisionStatus; held_until: Date | string | null }>(
      "select status, held_until from keel.decisions where id = $1 and user_id = $2",
      [decisionId, userId],
    );
    const row = r.rows[0];
    if (!row || !DECIDED.has(row.status)) return null;
    // A hold that has come due is back in the queue, so it is open again.
    if (row.status === "held" && row.held_until && new Date(row.held_until) <= now) return null;
    return row.status;
  });
}

