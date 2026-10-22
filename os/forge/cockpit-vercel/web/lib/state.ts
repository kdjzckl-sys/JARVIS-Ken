// Loads the latest snapshot + heartbeat and re-validates both against the
// closed schemas. Anything that fails renders "no valid state", never a partial
// view or a zero-filled default (ruling, Enforcement 2).
//
// Sources (COCKPIT_SOURCE):
//   neon        SELECT from cockpit.latest with the read-only COCKPIT_READER_URL
//   file:<dir>  <dir>/snapshot.json + <dir>/heartbeat.json. Local preview and
//               tests only: refused whenever the app runs on Vercel.
// Only ever called after requireSession().

import heartbeatSchema from "./schema/heartbeat.schema.json";
import snapshotSchema from "./schema/snapshot.schema.json";
import type { Heartbeat, Snapshot } from "./types";
import { Validator } from "./validate";

const snapV = new Validator(snapshotSchema as Record<string, unknown>);
const hbV = new Validator(heartbeatSchema as Record<string, unknown>);
const FUTURE_SKEW_MS = 5 * 60 * 1000;

export type Problem = "not_configured" | "unreachable" | "no_snapshot" | "invalid" | "future" | "seq_mismatch";

export type Loaded = {
  snapshot: Snapshot | null;
  heartbeat: Heartbeat | null;
  problem: Problem | null;          // why snapshot is null (heartbeat may still be valid)
  heartbeatProblem: Problem | null;
};

type Raw = { snapshot: unknown; snapshotSeq: number | null; heartbeat: unknown };

async function readFileSource(dir: string): Promise<Raw> {
  const fs = await import("node:fs/promises");
  const path = await import("node:path");
  const base = path.resolve(process.cwd(), dir);
  const read = async (name: string): Promise<unknown> => {
    try {
      return JSON.parse(await fs.readFile(path.join(base, name), "utf8"));
    } catch {
      return null;
    }
  };
  return { snapshot: await read("snapshot.json"), snapshotSeq: null, heartbeat: await read("heartbeat.json") };
}

async function readNeon(url: string): Promise<Raw> {
  const { neon } = await import("@neondatabase/serverless");
  const sql = neon(url);
  const rows = (await sql`
    select snapshot_seq, snapshot, heartbeat_seq,
           to_char(heartbeat_generated_at at time zone 'UTC', 'YYYY-MM-DD"T"HH24:MI:SS"Z"') as heartbeat_generated_at,
           heartbeat_export_ok, heartbeat_error_code
    from cockpit.latest`) as Record<string, unknown>[];
  const r = rows[0] ?? {};
  const hb = r.heartbeat_seq == null ? null : {
    v: 1,
    seq: Number(r.heartbeat_seq),
    generated_at: r.heartbeat_generated_at,
    export_ok: r.heartbeat_export_ok,
    error_code: r.heartbeat_error_code,
  };
  return { snapshot: r.snapshot ?? null, snapshotSeq: r.snapshot_seq == null ? null : Number(r.snapshot_seq), heartbeat: hb };
}

function future(ts: string, now: number): boolean {
  return Date.parse(ts) > now + FUTURE_SKEW_MS;
}

export async function loadState(now: number = Date.now()): Promise<Loaded> {
  const src = process.env.COCKPIT_SOURCE ?? "";
  let raw: Raw;
  try {
    if (src === "neon") {
      const url = process.env.COCKPIT_READER_URL ?? "";
      if (!url) return { snapshot: null, heartbeat: null, problem: "not_configured", heartbeatProblem: "not_configured" };
      raw = await readNeon(url);
    } else if (src.startsWith("file:") && src.length > 5 && !process.env.VERCEL) {
      raw = await readFileSource(src.slice(5));
    } else {
      return { snapshot: null, heartbeat: null, problem: "not_configured", heartbeatProblem: "not_configured" };
    }
  } catch {
    return { snapshot: null, heartbeat: null, problem: "unreachable", heartbeatProblem: "unreachable" };
  }

  let heartbeat: Heartbeat | null = null;
  let heartbeatProblem: Problem | null = null;
  if (raw.heartbeat == null) heartbeatProblem = "no_snapshot";
  else if (hbV.errors(raw.heartbeat).length) heartbeatProblem = "invalid";
  else if (future((raw.heartbeat as Heartbeat).generated_at, now)) heartbeatProblem = "future";
  else heartbeat = raw.heartbeat as Heartbeat;

  let snapshot: Snapshot | null = null;
  let problem: Problem | null = null;
  if (raw.snapshot == null) problem = "no_snapshot";
  else if (snapV.errors(raw.snapshot).length) problem = "invalid";
  else if (future((raw.snapshot as Snapshot).generated_at, now)) problem = "future";
  else if (raw.snapshotSeq !== null && raw.snapshotSeq !== (raw.snapshot as Snapshot).seq) problem = "seq_mismatch";
  else snapshot = raw.snapshot as Snapshot;

  return { snapshot, heartbeat, problem, heartbeatProblem };
}
