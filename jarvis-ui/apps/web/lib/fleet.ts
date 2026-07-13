import { promises as fs } from "fs";
import path from "path";
import { getVaultPath } from "./vault";
import { cached } from "./cache";
import { AGENTS, type AgentCodename, type Business } from "@/config/agents";

/**
 * The full dispatchable fleet — every agent persona that a goal/loop `owner` can
 * resolve to. The canonical roster is the set of `.claude/agents/*.md` files (the
 * same files the goal-runner resolves an owner against: "Act as the {agent}
 * subagent"), NOT `config/agents.ts` — that config only lists the 16 agents with
 * an orbital UI, and deliberately omits build/ops agents like `stark`, `dyno`,
 * `rolls`, `chairman`, etc. that are still perfectly valid goal owners.
 *
 * So we enumerate the agent files for the authoritative codename set, then enrich
 * each with the display label / business / colour from `config/agents.ts` when it
 * has an orb, and fall back to a title-cased codename otherwise. This is what the
 * dashboard's "assign to agent" dropdown is built from — the whole fleet, stark
 * included.
 */
export type FleetAgent = {
  codename: string;
  label: string;
  business: Business | "other";
  color: string;
};

// Files under .claude/agents/ that aren't dispatchable personas — skip them so
// they never appear as assignable owners.
const NON_AGENT_FILES = new Set(["README", "TEMPLATE"]);

/** Title-case a bare codename for agents that have no config entry (e.g. stark). */
function titleCase(codename: string): string {
  return codename
    .split("-")
    .map((p) => (p ? p[0].toUpperCase() + p.slice(1) : p))
    .join(" ");
}

async function computeFleet(): Promise<FleetAgent[]> {
  const dir = path.join(getVaultPath(), ".claude", "agents");
  let files: string[];
  try {
    files = await fs.readdir(dir);
  } catch {
    // No agents dir reachable — fall back to the config roster so the dropdown
    // is never empty (better a partial list than a broken assign control).
    return Object.values(AGENTS).map((a) => ({
      codename: a.codename,
      label: a.label,
      business: a.business,
      color: a.color,
    }));
  }

  const seen = new Set<string>();
  const fleet: FleetAgent[] = [];
  for (const f of files) {
    if (!f.endsWith(".md")) continue;
    const codename = f.replace(/\.md$/, "").toLowerCase().trim();
    if (!codename || NON_AGENT_FILES.has(codename.toUpperCase())) continue;
    if (seen.has(codename)) continue;
    seen.add(codename);
    const def = AGENTS[codename as AgentCodename];
    fleet.push(
      def
        ? { codename, label: def.label, business: def.business, color: def.color }
        : { codename, label: titleCase(codename), business: "other", color: "#8a8a8a" },
    );
  }
  // Alphabetical by codename — stable, predictable dropdown order.
  fleet.sort((a, b) => a.codename.localeCompare(b.codename));
  return fleet;
}

/** The full fleet, cached briefly (the agents dir changes rarely). */
export async function getFleetAgents(): Promise<FleetAgent[]> {
  return cached("fleet", 30_000, computeFleet);
}

/** Just the codenames — for server-side owner validation on write routes. */
export async function getFleetCodenames(): Promise<Set<string>> {
  const fleet = await getFleetAgents();
  return new Set(fleet.map((a) => a.codename));
}
