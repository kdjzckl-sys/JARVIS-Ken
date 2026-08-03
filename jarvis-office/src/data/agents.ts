/**
 * The cast on the floor.
 *
 * Upstream this file was a hand-authored roster of fictional teams. Here it is
 * built once, at boot, from the live fleet the feed reports — so the people in
 * the office ARE `.claude/agents/*.md`, in the cockpit's colours. The simulation
 * layer is untouched: it still asks for an `AgenticSystem` and gets one.
 *
 * Character index is the join key between the 3D layer (which addresses agents
 * by integer slot in a GPU buffer) and JARVIS (which addresses them by
 * codename). Index 0 is always Kenneth. It is assigned once and never
 * renumbered while the app is mounted — a character that changed identity
 * mid-session would make every animation a lie.
 */

import { USER_COLOR } from "../theme/brand";
import type { FleetAgent } from "../jarvis/types";
import { zoneIdFor, type ZoneId } from "./zones";

export const USER_ID = "user";
export const USER_NAME = "Kenneth";
export { USER_COLOR };
export const DEFAULT_AGENTIC_SET_ID = "jarvis-fleet";

/** The agent that stands as the floor's lead — it never sits at a desk. */
const LEAD_CODENAME = "chairman";

export interface AgentNode {
  id: string;
  index: number;
  name: string;
  description: string;
  color: string;
  /** Kept for shape-compatibility with the simulation layer. */
  model: string;
  humanInTheLoop?: boolean;
  position?: { x: number; y: number };
  subagents?: AgentNode[];
}

export interface AgenticSystem {
  id: string;
  teamName: string;
  teamType: string;
  teamDescription: string;
  color: string;
  user: { index: number; model: string };
  /** Absent only in the pre-roster empty system; the scene never sees that. */
  leadAgent?: AgentNode;
}

/** The floor's accent colour — JARVIS blue, not a team colour. */
const FLEET_COLOR = "#4a8cff";

let activeSystem: AgenticSystem | null = null;
let indexByCodename = new Map<string, number>();
let codenameByIndex = new Map<number, string>();
/** Which working area each character index belongs to. Index 0 (Kenneth) has none. */
let zoneByIndex = new Map<number, ZoneId>();
/** Character indices per area, in roster order — the desk-assignment order. */
let indicesByZone = new Map<ZoneId, number[]>();

function toNode(agent: FleetAgent, index: number): AgentNode {
  return {
    id: agent.codename,
    index,
    name: agent.label,
    description: agent.description || agent.role || "",
    color: agent.color,
    model: "claude",
  };
}

/**
 * Build the system from a roster. Called once per mount, before the scene
 * exists — the 3D layer reads instance count off this at construction time, so
 * rebuilding it later would desync the GPU buffers.
 */
export function buildFleetSystem(agents: FleetAgent[]): AgenticSystem {
  const sorted = [...agents].sort((a, b) => a.codename.localeCompare(b.codename));

  indexByCodename = new Map();
  codenameByIndex = new Map();
  zoneByIndex = new Map();
  indicesByZone = new Map();

  // No roster yet. Modules that touch the system at import time (the view store
  // sizing itself) land here before the first fetch resolves, and must get a
  // valid empty system rather than a half-built one.
  if (sorted.length === 0) {
    activeSystem = emptySystem();
    return activeSystem;
  }

  const lead = sorted.find((a) => a.codename === LEAD_CODENAME) ?? sorted[0];
  const rest = sorted.filter((a) => a !== lead);

  const assignZone = (agent: FleetAgent, index: number) => {
    const zone = zoneIdFor(agent.codename, agent.business);
    zoneByIndex.set(index, zone);
    const list = indicesByZone.get(zone);
    if (list) list.push(index);
    else indicesByZone.set(zone, [index]);
  };

  // Index 1 is the lead; the rest follow in roster order from 2.
  const leadNode = toNode(lead, 1);
  indexByCodename.set(lead.codename, 1);
  codenameByIndex.set(1, lead.codename);
  assignZone(lead, 1);

  leadNode.subagents = rest.map((agent, i) => {
    const index = i + 2;
    indexByCodename.set(agent.codename, index);
    codenameByIndex.set(index, agent.codename);
    assignZone(agent, index);
    return toNode(agent, index);
  });

  activeSystem = {
    id: DEFAULT_AGENTIC_SET_ID,
    teamName: "JARVIS",
    teamType: "Fleet",
    teamDescription: "Kenneth's agent fleet — Auctus, Alt. Ego, personal, network.",
    color: FLEET_COLOR,
    user: { index: 0, model: "Human" },
    leadAgent: leadNode,
  };
  return activeSystem;
}

function emptySystem(): AgenticSystem {
  return {
    id: DEFAULT_AGENTIC_SET_ID,
    teamName: "JARVIS",
    teamType: "Fleet",
    teamDescription: "",
    color: FLEET_COLOR,
    user: { index: 0, model: "Human" },
  };
}

export function getActiveAgentSet(): AgenticSystem {
  return activeSystem ?? emptySystem();
}

/** Compatibility shim for the simulation layer's single-team world. */
export function getAgentSet(): AgenticSystem {
  return getActiveAgentSet();
}

export function getAllAgents(system: AgenticSystem): AgentNode[] {
  const agents: AgentNode[] = [];
  const traverse = (node: AgentNode) => {
    agents.push(node);
    node.subagents?.forEach(traverse);
  };
  if (system.leadAgent) traverse(system.leadAgent);
  return agents;
}

export function getAllCharacters(system: AgenticSystem): AgentNode[] {
  const userNode: AgentNode = {
    id: USER_ID,
    index: system.user.index,
    name: USER_NAME,
    color: USER_COLOR,
    model: system.user.model,
    description: "You.",
  };
  return [userNode, ...getAllAgents(system)];
}

/** Total characters on the floor, including Kenneth. */
export function getFleetSize(): number {
  return getAllAgents(getActiveAgentSet()).length + 1;
}

export function indexOfAgent(codename: string): number | undefined {
  return indexByCodename.get(codename);
}

export function agentAtIndex(index: number): string | undefined {
  return codenameByIndex.get(index);
}

/** Which working area a character belongs to. Undefined for Kenneth (index 0). */
export function zoneOfIndex(index: number): ZoneId | undefined {
  return zoneByIndex.get(index);
}

/**
 * Character indices per area, in roster order.
 *
 * This ordering IS the desk assignment: the world builder walks it once to
 * place stations, and every later lookup goes through the POI id it wrote. So
 * an agent keeps the same desk for the life of the session, the same way it
 * keeps the same character index.
 */
export function getZoneRoster(): ReadonlyMap<ZoneId, number[]> {
  return indicesByZone;
}
