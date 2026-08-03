import fs from "node:fs/promises";
import path from "node:path";
import { getVaultPath } from "@/lib/vault";

/**
 * Durable record of which Chairman flags Kenneth has already answered.
 *
 * Why this exists: `status.json` keeps the last 10 escalations regardless of
 * whether they were acted on — the daemon never prunes an answered one. The
 * cockpit used to hide answered flags with component state (`answeredIds`),
 * which resets on every refresh, navigation, or dev-server restart. The flag
 * would reappear and get answered a second time. This moves "answered" from
 * React memory to disk so the card stays gone.
 *
 * Storage is append-only JSONL, deliberately: the daemon polls this directory
 * and Windows throws sharing violations when a read races a rename-based
 * atomic write (see the deals.json rename-drop incident). Appends never
 * truncate and never rename, so a concurrent reader can only ever see a
 * prefix of valid lines.
 *
 * Lives in repo-root/runtime/ — the Node-owned side of the runtime split
 * (bus + reply queues here; status.json belongs to jarvis-voice/runtime/).
 */

export interface AnsweredFlag {
  id: string;
  ts: string;
  text: string;
  relayed: string[];
}

function answeredPath(): string {
  return path.join(getVaultPath(), "runtime", "answered-flags.jsonl");
}

/**
 * Every flag id answered so far. Never throws — a missing or partially written
 * file yields whatever valid lines exist, because failing open here would
 * resurface answered flags, which is the exact bug this prevents.
 */
export async function readAnsweredIds(): Promise<Set<string>> {
  const ids = new Set<string>();
  let raw: string;
  try {
    raw = await fs.readFile(answeredPath(), "utf-8");
  } catch {
    return ids; // no file yet — nothing answered
  }
  for (const line of raw.split("\n")) {
    const trimmed = line.trim();
    if (!trimmed) continue;
    try {
      const entry = JSON.parse(trimmed) as { id?: string };
      if (entry.id) ids.add(entry.id);
    } catch {
      // torn final line from a concurrent append — skip it
    }
  }
  return ids;
}

/**
 * Mark a flag answered. Best-effort: the relay has already landed by the time
 * this runs, so a failure here must not fail the request — it only costs the
 * card reappearing, which is strictly better than losing the dispatch.
 */
export async function markAnswered(entry: AnsweredFlag): Promise<void> {
  try {
    const file = answeredPath();
    await fs.mkdir(path.dirname(file), { recursive: true });
    // UTF-8, no BOM, newline-terminated — same contract as agent-bus.jsonl.
    await fs.appendFile(file, JSON.stringify(entry) + "\n", "utf-8");
  } catch {
    /* best-effort */
  }
}
