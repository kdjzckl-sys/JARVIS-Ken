import { promises as fs } from "fs";
import path from "path";
import { getVaultPath } from "./vault";
import {
  AGENTS,
  AGENT_CODENAMES,
  type AgentCodename,
  type Business,
} from "@/config/agents";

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
  network: "network",
};

export const BUSINESS_LABELS: Record<Business, string> = {
  auctus: "Auctus",
  altego: "Alt. Ego",
  personal: "Personal",
  network: "Network",
};

export const BUSINESSES: Business[] = ["auctus", "altego", "personal", "network"];

export interface AgentRun {
  ts: string; // "YYYY-MM-DD HH:MM"
  task: string;
  slug: string;
}

export type AgentState = "idle" | "thinking" | "error";

export interface AgentActivity {
  codename: AgentCodename;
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

// `- 2026-05-31 14:02 | research office REIT vacancies | slug: research-office-reit`
const RUN_RE = /^- (\d{4}-\d{2}-\d{2} \d{2}:\d{2})\s*\|\s*(.+?)\s*\|\s*slug:\s*(.+)$/;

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
    const m = RUN_RE.exec(line.trim());
    if (m) runs.push({ ts: m[1], task: m[2], slug: m[3] });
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
  const p = path.join(getVaultPath(), "jarvis-voice", "runtime", "status.json");
  try {
    return JSON.parse(await fs.readFile(p, "utf8")) as StatusFile;
  } catch {
    return {};
  }
}

function normState(raw: string | undefined): AgentState {
  return raw === "thinking" || raw === "error" ? raw : "idle";
}

export async function getAgentsActivity(
  business?: Business,
): Promise<AgentActivity[]> {
  const status = await readStatus();
  const codes = AGENT_CODENAMES.filter(
    (c) => !business || AGENTS[c].business === business,
  );

  const out = await Promise.all(
    codes.map(async (code): Promise<AgentActivity> => {
      const def = AGENTS[code];
      const recent = await readRuns(VAULT_BIZ[def.business], code);
      const s: StatusAgent = status.agents?.[code] ?? {};
      return {
        codename: code,
        label: def.label,
        role: def.role,
        business: def.business,
        color: def.glow ?? def.color,
        state: normState(s.state),
        lastRun: s.last_run ?? recent[0]?.ts ?? null,
        lastError: s.last_error ?? null,
        lastBrief: s.last_brief ?? null,
        recent: recent.slice(0, 5),
      };
    }),
  );
  return out;
}
