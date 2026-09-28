/**
 * Data layer for the OS consoles (`/os`, `/os/[id]`).
 *
 * Two sources, both already Class C:
 *   - os/<id>/os.json         -- the manifest: who is SUPPOSED to do what.
 *   - os/health.py --json     -- runtime/agent-usage.log: who actually did it.
 *
 * Shells out to health.py rather than re-parsing the usage log in TypeScript,
 * same reason lib/nonneg.ts does: one implementation, so the cockpit and
 * `/os health` can never disagree. execFile with an argv array, fixed args --
 * nothing from the request reaches the command line.
 *
 * Spend is returned as a SHARE of the fleet, never dollars. The figure is
 * imputed list price, not money (.claude/commands/os.md).
 */
import fs from "node:fs/promises";
import path from "node:path";
import { promisify } from "node:util";
import { getVaultPath } from "@/lib/vault";
import { cached } from "@/lib/cache";

export const OS_IDS = ["auctus", "altego", "career", "forge", "self"] as const;
export type OsId = (typeof OS_IDS)[number];

export function isOsId(v: string): v is OsId {
  return (OS_IDS as readonly string[]).includes(v);
}

export interface OsIdentity {
  codename: string;
  tagline: string;
  why: string;
  accent: string;
  console: string;
}

type Entry = string | { path?: string; id?: string; note?: string; what?: string };

export interface OsManifest {
  id: OsId;
  name: string;
  identity: OsIdentity;
  mission: string;
  north_star: {
    metric: string;
    target?: string | number;
    current?: string;
    why?: string | string[];
    source?: string;
  };
  chief_of_staff: string;
  chief_of_staff_acting?: boolean;
  chief_of_staff_note?: string;
  class: string;
  class_reason?: string;
  agents: { id: string; role: string; interactive?: boolean }[];
  areas: Entry[];
  bins: { path: string; what: string }[];
  loops: { id: string; operator: string; config: string; note?: string }[];
  loops_note?: string;
  goals: string[];
  commands: string[];
  dashboards: string[];
  scheduled_tasks?: string[];
  hard_rules: string[];
  products?: { id: string; what: string; status?: string; front_door?: string }[];
  products_incubating?: { id: string; what: string; graduates_when?: string }[];
  systems?: { id: string; what: string; front_door?: string; honest_limit?: string }[];
}

export interface RosterRow {
  agent: string;
  runs: number;
  error: number;
  error_recent: number;
  last_run: string | null;
  last_run_days: number | null;
  last_brief: string | null;
  spend: number;
}

export interface OsHealth {
  runs: number;
  runs_recent: number;
  error_rate: number;
  error_rate_recent: number;
  silent: string[];
  never_run: string[];
  roster: RosterRow[];
  /** This OS's fraction of 30-day imputed fleet spend. */
  spend_share: number;
}

export interface OsView {
  manifest: OsManifest;
  health: OsHealth | null;
  healthError: string | null;
  generated: string | null;
}

async function readManifest(id: OsId): Promise<OsManifest> {
  const raw = await fs.readFile(path.join(getVaultPath(), "os", id, "os.json"), "utf8");
  const m = JSON.parse(raw.replace(/^﻿/, "")) as OsManifest;
  // The manifest is the source of truth for identity. If a block goes missing
  // (a stash, a hand edit), render the plain name in the kernel gold rather
  // than 500ing the console.
  if (!m.identity?.codename) {
    m.identity = {
      codename: m.name.replace(/\s*OS$/, "").toUpperCase(),
      tagline: m.mission,
      why: "No identity block in this manifest.",
      accent: "#e8b34a",
      console: `/os/${id}`,
    };
  }
  return m;
}

interface HealthJson {
  generated: string;
  os: Record<string, {
    runs: number;
    runs_recent: number;
    error_rate: number;
    error_rate_recent: number;
    spend: number;
    silent: string[] | Record<string, unknown>;
    never_run: string[];
    roster: RosterRow[];
  }>;
}

// health.py walks the whole usage log; a minute of staleness is fine for a
// console that answers "is this OS running", and it keeps 2 tabs from forking
// 2 Pythons.
function readHealth(): Promise<HealthJson> {
  return cached("os:health:30", 60_000, async () => {
    const { execFile } = await import("child_process");
    const run = promisify(execFile);
    const repo = getVaultPath();
    const { stdout } = await run(
      "python",
      [path.join(repo, "os", "health.py"), "--days", "30", "--json"],
      { cwd: repo, timeout: 30_000, windowsHide: true, maxBuffer: 8 * 1024 * 1024 },
    );
    return JSON.parse(stdout) as HealthJson;
  });
}

function toList(v: string[] | Record<string, unknown> | undefined): string[] {
  if (!v) return [];
  return Array.isArray(v) ? v : Object.keys(v);
}

function shapeHealth(h: HealthJson, id: OsId): OsHealth | null {
  const o = h.os[id];
  if (!o) return null;
  const fleet = Object.values(h.os).reduce((s, x) => s + (x.spend || 0), 0);
  return {
    runs: o.runs,
    runs_recent: o.runs_recent,
    error_rate: o.error_rate,
    error_rate_recent: o.error_rate_recent,
    silent: toList(o.silent),
    never_run: toList(o.never_run),
    roster: o.roster ?? [],
    spend_share: fleet > 0 ? o.spend / fleet : 0,
  };
}

async function healthOrError(): Promise<{ h: HealthJson | null; err: string | null }> {
  try {
    return { h: await readHealth(), err: null };
  } catch (e) {
    return { h: null, err: e instanceof Error ? e.message.split("\n")[0] : "health.py failed" };
  }
}

export async function getOs(id: OsId): Promise<OsView> {
  const [manifest, { h, err }] = await Promise.all([readManifest(id), healthOrError()]);
  return {
    manifest,
    health: h ? shapeHealth(h, id) : null,
    healthError: err,
    generated: h?.generated ?? null,
  };
}

export async function getAllOs(): Promise<OsView[]> {
  const [manifests, { h, err }] = await Promise.all([
    Promise.all(OS_IDS.map(readManifest)),
    healthOrError(),
  ]);
  return manifests.map((manifest) => ({
    manifest,
    health: h ? shapeHealth(h, manifest.id) : null,
    healthError: err,
    generated: h?.generated ?? null,
  }));
}

/**
 * The north star's current reading. Self's is live from os/self/nonneg.py;
 * the rest come from the manifest's hand-updated `current`, since no other OS
 * has an instrument that produces its number yet.
 */
export async function northStarNow(m: OsManifest): Promise<string | null> {
  if (m.id !== "self") return m.north_star.current ?? null;
  try {
    const { getWeek } = await import("@/lib/nonneg");
    const w = await getWeek();
    if (!w.known_slots) return `${w.week}: no check-ins logged`;
    return `${w.nonneg_held}/${w.n_nonneg} held in ${w.week}, ${Math.round(w.coverage * 100)}% of days logged`;
  } catch {
    return m.north_star.current ?? null;
  }
}

export async function getCodenames(): Promise<Record<OsId, string>> {
  const ms = await Promise.all(OS_IDS.map(readManifest));
  return Object.fromEntries(ms.map((m) => [m.id, m.identity.codename])) as Record<OsId, string>;
}

/** Resolve `/os/torque` as well as `/os/auctus`. */
export async function resolveOsSlug(slug: string): Promise<OsId | null> {
  const s = slug.toLowerCase();
  if (isOsId(s)) return s;
  for (const id of OS_IDS) {
    const m = await readManifest(id);
    if (m.identity?.codename.toLowerCase() === s) return id;
  }
  return null;
}

export function entryLabel(e: Entry): string {
  return typeof e === "string" ? e : e.path ?? e.id ?? "";
}
