import fs from "node:fs/promises";
import path from "node:path";
import { getVaultPath } from "@/lib/vault";

/**
 * The desk <-> phone handoff pointer for the speed dialer.
 *
 * Kenneth calls from his own handset, not from the box — his number, his caller
 * ID, no telephony vendor in the loop. So the console's job is not to place the
 * call; it is to make sure the NEXT number is already sitting on the phone the
 * moment the last call ends. This file is the one shared fact between the two
 * screens: which lead is current.
 *
 * Both surfaces read it and both may write it. There is exactly one human, so
 * last-write-wins is the correct and complete conflict policy — the desk
 * advancing and the phone advancing are the same person doing the same thing.
 *
 * STORAGE: append-only JSONL, read back from the tail. Deliberately not a
 * rewritten JSON object: this directory is polled, and Windows throws sharing
 * violations when a read races a rename-based atomic write (the deals.json
 * rename-drop incident). Appends never truncate and never rename, so a
 * concurrent reader can only ever see a prefix of valid lines plus, at worst, a
 * torn final line — which is skipped.
 *
 * Lives in repo-root/runtime/ — the Node-owned side of the runtime split
 * (bus + queues here; status.json belongs to jarvis-voice/runtime/).
 */

export interface DialHandoff {
  /** Lead id, or "" when the queue is exhausted / paused. */
  id: string;
  /** 10-digit NANP, already normalized. Empty when id is empty. */
  phone: string;
  title: string;
  /** Cursor position in the ranked queue, so the other screen lands in step. */
  cursor: number;
  /** Which surface last moved the cursor. Display only. */
  source: "desk" | "phone";
  ts: string;
}

/**
 * How long a handoff is treated as live. Past this the phone stops trusting the
 * desk pointer and drives its own cursor, so walking away from the desk
 * mid-session degrades to standalone rather than to a frozen screen.
 */
export const HANDOFF_STALE_MS = 90_000;

function sessionPath(): string {
  return path.join(getVaultPath(), "runtime", "dial-session.jsonl");
}

/** Bytes read from the tail. One record is ~150B; 8KB is ~50 records. */
const TAIL_BYTES = 8192;

/**
 * The most recent handoff, or null. Never throws: a missing file means no
 * session has started, and a torn tail means the last append is still landing —
 * both are "no pointer yet", never an error the caller has to handle.
 */
export async function readHandoff(): Promise<DialHandoff | null> {
  let raw: string;
  try {
    const file = sessionPath();
    const { size } = await fs.stat(file);
    const start = Math.max(0, size - TAIL_BYTES);
    const fh = await fs.open(file, "r");
    try {
      const buf = Buffer.alloc(size - start);
      await fh.read(buf, 0, buf.length, start);
      raw = buf.toString("utf-8");
    } finally {
      await fh.close();
    }
  } catch {
    return null;
  }
  // Walk backwards: the last PARSEABLE line wins, so a half-written final line
  // falls through to the previous good one instead of blanking the phone.
  const lines = raw.split("\n");
  for (let i = lines.length - 1; i >= 0; i--) {
    const trimmed = lines[i].trim();
    if (!trimmed) continue;
    try {
      const entry = JSON.parse(trimmed) as DialHandoff;
      if (typeof entry.cursor === "number" && typeof entry.id === "string") return entry;
    } catch {
      // torn or truncated line — keep walking back
    }
  }
  return null;
}

/** True when a handoff is recent enough for the phone to follow the desk. */
export function isFresh(h: DialHandoff | null, now: number = Date.now()): boolean {
  if (!h) return false;
  const t = Date.parse(h.ts);
  return Number.isFinite(t) && now - t < HANDOFF_STALE_MS;
}

/**
 * Publish the current lead to the other screen. Best-effort by design: the
 * dialer must keep working when this write fails. A dropped handoff costs one
 * manual tap on the phone; a thrown error here would cost the call.
 */
export async function writeHandoff(h: DialHandoff): Promise<void> {
  try {
    const file = sessionPath();
    await fs.mkdir(path.dirname(file), { recursive: true });
    await fs.appendFile(file, JSON.stringify(h) + "\n", "utf-8");
  } catch {
    // swallow — see above
  }
}
