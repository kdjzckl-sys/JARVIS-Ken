/**
 * Agent registry — single source of truth for the orbital agents.
 *
 * Positions are clock-face angles encoded as standard math degrees in the
 * orb's coordinate system (0 = east / 3 o'clock, +90 = south, -90 = north).
 * The UI converts to vmin offsets in AgentStatusRing.
 *
 * Utility agents (researcher / writer / financial-analyst / inbox-processor)
 * are NOT on the orbit — they run inside the central JARVIS sphere. When
 * one is active the center reacts but no orbital sphere lights up. Putting
 * them on the orbit would clutter it without telling the operator anything
 * useful.
 */
export type AgentCodename = "mercedes" | "aston" | "bugatti" | "ferrari" | "bmw";

export type Business = "auctus" | "altego";

export interface AgentDef {
  codename: AgentCodename;
  business: Business;
  role: string;
  /** Body / glow color. Dark-bodied agents (mercedes, bmw) compose a glow override below. */
  color: string;
  /** Override glow color when the body is too dark to register on the HUD. */
  glow?: string;
  /** Override outline color for dark-bodied agents that need a visible silhouette. */
  outline?: string;
  /**
   * Polar angle in degrees from east (standard math convention with screen
   * y-axis flipped so +90 points down). 12 o'clock = -90, 3 = 0, 6 = 90, 9 = 180.
   */
  positionDeg: number;
  voiceCapable: boolean;
  label: string;
}

export const AGENTS: Record<AgentCodename, AgentDef> = {
  // ── Auctus ────────────────────────────────────────────────────────────
  mercedes: {
    codename: "mercedes",
    business: "auctus",
    role: "research / gap-finder",
    color: "#1a1a1a",
    outline: "#d4d4d8",
    glow: "#d4d4d8",
    positionDeg: -90,         // 12 o'clock
    voiceCapable: false,      // off-limits from voice path
    label: "Mercedes",
  },
  bmw: {
    codename: "bmw",
    business: "auctus",
    role: "lead-gen",
    color: "#1a3a8a",
    outline: "#1a1a1a",
    glow: "#4a8cff",
    positionDeg: 180,         // 9 o'clock
    voiceCapable: false,
    label: "BMW",
  },
  aston: {
    codename: "aston",
    business: "auctus",
    role: "marketing / outreach copy",
    color: "#0a7a3f",
    positionDeg: 0,           // 3 o'clock
    voiceCapable: true,
    label: "Aston",
  },
  // ── Alt. Ego ─────────────────────────────────────────────────────────
  bugatti: {
    codename: "bugatti",
    business: "altego",
    role: "research / market intel",
    color: "#2a5cd1",
    positionDeg: 60,          // 5 o'clock (lower right)
    voiceCapable: true,
    label: "Bugatti",
  },
  ferrari: {
    codename: "ferrari",
    business: "altego",
    role: "marketing / multimodal",
    color: "#ff2a2a",
    positionDeg: 120,         // 7 o'clock (lower left)
    voiceCapable: true,
    label: "Ferrari",
  },
};

export const AGENT_CODENAMES: AgentCodename[] = [
  "mercedes",
  "bmw",
  "aston",
  "bugatti",
  "ferrari",
];

/**
 * Convert polar (deg, vmin radius) → cartesian vmin offsets from viewport
 * center. Pulled out of AgentStatusRing so other components (AgentStreams)
 * can use the exact same math without duplicating angle bookkeeping.
 */
export function agentOffsetVmin(codename: AgentCodename, radiusVmin: number): { x: number; y: number } {
  const a = (AGENTS[codename].positionDeg * Math.PI) / 180;
  return { x: Math.cos(a) * radiusVmin, y: Math.sin(a) * radiusVmin };
}
