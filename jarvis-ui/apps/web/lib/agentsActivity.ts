import { promises as fs } from "fs";
import path from "path";
import { getVaultPath } from "./vault";
import { cached } from "./cache";
import {
  ALL_AGENT_META,
  AGENT_CODENAMES,
  BUSINESSES,
  BUSINESS_LABELS,
  HIDDEN_FROM_FLEET,
  type Business,
} from "@/config/agents";
import { getFleetAgents } from "./fleet";

// Re-export so existing server-side importers (pages, api routes) keep working.
export { BUSINESSES, BUSINESS_LABELS };

/**
 * Server-side reader for "what each agent has been doing", grouped by business.
 *
 * Two sources, merged:
 *   1. Persistent — `areas/<vaultBiz>/<codename>/state.md`, the append-only
 *      dispatch log Hermes writes (`- YYYY-MM-DD HH:MM | <task> | slug: <slug>`).
 *      This is the durable history that survives restarts.
 *   2. Live — `jarvis-voice/runtime/status.json` (the StatusBus), which carries
 *      the in-flight state / last_error / last_brief for the agents the voice
 *      daemon currently tracks.
 *
 * Agents with no vault folder yet (not dispatched, or not wired) surface as
 * idle with empty history — honest, never fabricated.
 */

const VAULT_BIZ: Record<Business, string> = {
  auctus: "auctus",
  altego: "alt-ego",
  personal: "personal",
  // Kenny's "markets" domain is a UI grouping only — his state/briefs still live
  // under areas/personal/kenny/ (where the cron + commentary route write), so
  // this maps back to the personal folder. No files move when the tile splits out.
  markets: "personal",
  network: "network",
};

export interface AgentRun {
  ts: string; // "YYYY-MM-DD" or "YYYY-MM-DD HH:MM"
  task: string;
  slug: string;
}

/** Normalize a vault-relative path (Windows `\` → `/`), or null. */
function normPath(p: string | null | undefined): string | null {
  if (!p) return null;
  const s = p.replace(/\\/g, "/").replace(/^\/+/, "").trim();
  return s.length ? s : null;
}

export type AgentState = "idle" | "thinking" | "error";

export interface AgentActivity {
  /** Bare codename. A string, not the orb-only `AgentCodename` union — the
   *  roster is every `.claude/agents/*.md` persona, orb agents included. */
  codename: string;
  label: string;
  role: string;
  business: Business;
  /** Identity color for the card accent (glow falls back to body color). */
  color: string;
  state: AgentState;
  lastRun: string | null;
  lastError: string | null;
  lastBrief: string | null;
  recent: AgentRun[]; // newest first, up to 5
}

/**
 * Parse one run-log line into a run, or null if it isn't a run entry.
 *
 * Agents write per-agent formats, all sharing the spine `- <date>[ <time>] |
 * <topic> | ...pipe-separated fields... | slug: <slug>`:
 *   - `- 2026-05-19 | healthcare | top gap: X | slug: healthcare`   (date, no time, 3 fields)
 *   - `- 2026-05-31 14:02 | research office REIT | slug: research`  (date+time, 1 field)
 *   - `- 2026-06-01 | CONSULTANT | PropSignal — ... | slug: ...`
 * The earlier rigid regex (date+time AND exactly one field) dropped most of
 * these. We anchor only on the leading date and a trailing `slug:`, take the
 * first field as the human-meaningful task, and tolerate everything between.
 */
const LINE_RE =
  /^-\s+(\d{4}-\d{2}-\d{2})(?:[ T](\d{2}:\d{2})(?::\d{2})?(?:\.\d+)?)?\s*\|\s*(.+)$/;

function parseRun(line: string): AgentRun | null {
  const m = LINE_RE.exec(line.trim());
  if (!m) return null;
  const ts = m[2] ? `${m[1]} ${m[2]}` : m[1];
  const fields = m[3].split("|").map((f) => f.trim());

  let slug = "";
  const slugIdx = fields.findIndex((f) => /^slug:/i.test(f));
  if (slugIdx !== -1) {
    slug = fields[slugIdx].replace(/^slug:\s*/i, "").trim();
    fields.splice(slugIdx, 1);
  }

  const task = (fields[0] ?? "").trim();
  // Skip garbled voice-dispatch noise — a "null" task/slug carries no signal.
  if (!task || task.toLowerCase() === "null") return null;
  return { ts, task, slug: slug || task };
}

async function readRuns(vaultBiz: string, code: string): Promise<AgentRun[]> {
  const p = path.join(getVaultPath(), "areas", vaultBiz, code, "state.md");
  let text: string;
  try {
    text = await fs.readFile(p, "utf8");
  } catch {
    return [];
  }
  const runs: AgentRun[] = [];
  for (const line of text.split(/\r?\n/)) {
    const run = parseRun(line);
    if (run) runs.push(run);
  }
  return runs.reverse(); // newest first
}

interface StatusAgent {
  state?: string;
  last_run?: string | null;
  last_brief?: string | null;
  last_error?: string | null;
}
interface StatusFile {
  agents?: Record<string, StatusAgent>;
}

async function readStatus(): Promise<StatusFile> {
  // Shared by getAgentsActivity AND /api/status — cache so the two don't each
  // re-read status.json on every 4s poll tick.
  return cached("status.json", 1500, async () => {
    const p = path.join(getVaultPath(), "jarvis-voice", "runtime", "status.json");
    try {
      return JSON.parse(await fs.readFile(p, "utf8")) as StatusFile;
    } catch {
      return {};
    }
  });
}

function normState(raw: string | undefined): AgentState {
  return raw === "thinking" || raw === "error" ? raw : "idle";
}

export async function getAgentsActivity(
  business?: Business,
): Promise<AgentActivity[]> {
  return cached(`agents:${business ?? "all"}`, 2000, () =>
    computeAgentsActivity(business),
  );
}

/** Title-case a bare codename for an agent with no metadata entry. */
function titleCase(codename: string): string {
  return codename
    .split("-")
    .map((p) => (p ? p[0].toUpperCase() + p.slice(1) : p))
    .join(" ");
}

/**
 * The roster the dashboards report on: EVERY dispatchable persona, not just the
 * sixteen with an orbital slot.
 *
 * Source of truth is the agent FILES (`getFleetAgents`, which reads
 * `.claude/agents/*.md`) — the same set the goal-runner resolves an owner
 * against — so a newly added agent shows up in the fleet panel the moment its
 * file lands, with no config edit required. `ALL_AGENT_META` then supplies
 * label / role / business / colour where we have them.
 *
 * Ordering: orb agents first in their canonical AGENT_CODENAMES order (so the
 * panel's first two rows stay stable and familiar), then everything else
 * alphabetically. If the agents dir is unreachable, fall back to the orb roster
 * rather than rendering an empty panel.
 */
async function computeRoster(): Promise<string[]> {
  let codes: string[];
  try {
    codes = (await getFleetAgents()).map((a) => a.codename);
  } catch {
    codes = [...AGENT_CODENAMES];
  }
  if (codes.length === 0) codes = [...AGENT_CODENAMES];

  // Display-only suppression of background plumbing (see HIDDEN_FROM_FLEET).
  // Applied HERE, not in lib/fleet.ts, so these agents stay valid goal owners
  // and valid /dispatch targets — they just don't spend a row in the panel.
  codes = codes.filter((c) => !HIDDEN_FROM_FLEET.has(c));

  const orbOrder = new Map(AGENT_CODENAMES.map((c, i) => [c as string, i]));
  return codes.slice().sort((a, b) => {
    const ia = orbOrder.get(a);
    const ib = orbOrder.get(b);
    if (ia !== undefined && ib !== undefined) return ia - ib;
    if (ia !== undefined) return -1;
    if (ib !== undefined) return 1;
    return a.localeCompare(b);
  });
}

async function computeAgentsActivity(
  business?: Business,
): Promise<AgentActivity[]> {
  const status = await readStatus();
  const roster = await computeRoster();

  const out = await Promise.all(
    roster.map(async (code): Promise<AgentActivity | null> => {
      // Agents with no metadata entry still surface — honest neutral defaults,
      // never dropped. They just can't be filtered by business.
      const meta = ALL_AGENT_META[code];
      const biz: Business | null = meta?.business ?? null;
      if (business && biz !== business) return null;

      const recent = biz ? await readRuns(VAULT_BIZ[biz], code) : [];
      const s: StatusAgent = status.agents?.[code] ?? {};
      return {
        codename: code,
        label: meta?.label ?? titleCase(code),
        role: meta?.role ?? "agent",
        // Unknown agents land in "personal" for grouping purposes only; they are
        // excluded from every per-business filter above, so this never
        // mis-files one into a dashboard it doesn't belong on.
        business: biz ?? "personal",
        color: meta?.color ?? "#8a8a8a",
        state: normState(s.state),
        lastRun: s.last_run ?? recent[0]?.ts ?? null,
        lastError: s.last_error ?? null,
        lastBrief: normPath(s.last_brief),
        recent: recent.slice(0, 5),
      };
    }),
  );
  return out.filter((a): a is AgentActivity => a !== null);
}
