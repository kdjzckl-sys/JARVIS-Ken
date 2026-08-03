/**
 * Agent registry — single source of truth for the orbital agents.
 *
 * Positions are clock-face angles encoded as standard math degrees with the
 * screen y-axis flipped: 12 o'clock = -90, 3 = 0, 6 = 90, 9 = 180.
 *
 * Two-tone agents define both `orbPalette.primary` and `orbPalette.secondary`;
 * the central canvas orb alternates dots between the two via `mod(gl_VertexID, 2)`
 * when the agent is dispatched. Single-tone agents leave `secondary` undefined.
 *
 * `color` / `glow` / `outline` are used by the satellite ring rendering
 * (`OrbitalAgents.tsx`). `orbPalette` is used by the central canvas orb's
 * shader uniforms when an agent is dispatched. They're kept aligned but not
 * collapsed — the satellite CSS pipeline expects single hex strings, and the
 * shader pipeline expects an explicit two-tone signal.
 */
export type AgentCodename =
  | "mercedes"
  | "aston"
  | "bugatti"
  | "ferrari"
  | "bmw"
  | "extro"
  | "ford"
  | "kenny"
  | "midas"
  | "nissan"
  | "ultron"
  | "vision"
  | "pagani"
  | "structuro"
  | "bolt"
  | "lambo";

export type Business = "auctus" | "altego" | "personal" | "markets" | "network";

/** Business order + display labels. Client-safe (no fs) so client components
 * and the rollup can import them without pulling in server-only readers.
 * "markets" is Kenny's own domain — a one-agent dashboard (his Bloomberg
 * Intelligence terminal), deliberately split out from the Personal fleet. */
export const BUSINESSES: Business[] = ["auctus", "altego", "personal", "markets", "network"];

export const BUSINESS_LABELS: Record<Business, string> = {
  auctus: "Auctus",
  altego: "Alt. Ego",
  personal: "Personal",
  markets: "Markets",
  network: "Network",
};

export interface OrbPalette {
  primary: string;
  secondary?: string;
  /** Optional third particle tone — agents with one render as three-tone orbs. */
  tertiary?: string;
}

export interface AgentDef {
  codename: AgentCodename;
  business: Business;
  role: string;
  /** Body / glow color for satellite render. Dark-bodied agents override with `glow`. */
  color: string;
  glow?: string;
  outline?: string;
  /** Polar angle in degrees. 12 = -90, 3 = 0, 6 = 90, 9 = 180. */
  positionDeg: number;
  voiceCapable: boolean;
  label: string;
  /** Central-orb shader palette when this agent is dispatched. */
  orbPalette: OrbPalette;
}

export const AGENTS: Record<AgentCodename, AgentDef> = {
  // ── Auctus ────────────────────────────────────────────────────────────
  mercedes: {
    codename: "mercedes",
    business: "auctus",
    role: "research / gap-finder",
    color: "#0a0a0a",
    outline: "#d4d4d8",
    glow: "#d4d4d8",
    positionDeg: -90, // 12 o'clock
    voiceCapable: false,
    label: "Mercedes",
    orbPalette: { primary: "#0a0a0a" },
  },
  bmw: {
    codename: "bmw",
    business: "auctus",
    role: "lead-gen",
    color: "#0047ab",
    outline: "#0a0a0a",
    glow: "#4a8cff",
    positionDeg: 180, // 9 o'clock
    voiceCapable: false,
    label: "BMW",
    orbPalette: { primary: "#0047ab", secondary: "#000000" },
  },
  aston: {
    codename: "aston",
    business: "auctus",
    role: "marketing / outreach copy",
    color: "#0a4d2e",
    positionDeg: 0, // 3 o'clock
    voiceCapable: true,
    label: "Aston",
    orbPalette: { primary: "#0a4d2e" },
  },
  lambo: {
    codename: "lambo",
    business: "auctus",
    role: "sales pipeline / KPIs",
    color: "#f7c600",
    outline: "#0a0a0a",
    glow: "#ffe04d",
    positionDeg: 165, // 8:30 — beside BMW (9 o'clock), the lead-gen it tracks downstream of
    voiceCapable: true,
    label: "Lambo",
    // Giallo + black — closer's scoreboard.
    orbPalette: { primary: "#f7c600", secondary: "#0a0a0a" },
  },
  // ── Alt. Ego ─────────────────────────────────────────────────────────
  bugatti: {
    codename: "bugatti",
    business: "altego",
    role: "research / market intel",
    color: "#ff6a00",
    outline: "#0a0a0a",
    glow: "#ff8a33",
    positionDeg: 60, // 5 o'clock
    voiceCapable: true,
    label: "Bugatti",
    orbPalette: { primary: "#0a0a0a", secondary: "#ff6a00" },
  },
  ferrari: {
    codename: "ferrari",
    business: "altego",
    role: "marketing / multimodal",
    color: "#d40000",
    positionDeg: 120, // 7 o'clock
    voiceCapable: true,
    label: "Ferrari",
    // Scuderia three-tone: race red + corsa yellow + black (renders as a
    // white-hot accent on the orb).
    orbPalette: { primary: "#d40000", secondary: "#ffcc00", tertiary: "#1a1a1a" },
  },
  midas: {
    codename: "midas",
    business: "altego",
    role: "marketing execution",
    color: "#d4af37",
    positionDeg: 90, // 6 o'clock
    voiceCapable: true,
    label: "Midas",
    orbPalette: { primary: "#d4af37" },
  },
  pagani: {
    codename: "pagani",
    business: "altego",
    role: "video editing / production",
    color: "#b88c0c",
    outline: "#1a1a1a",
    glow: "#d4a72c",
    positionDeg: 150, // 8 o'clock
    voiceCapable: true,
    label: "Pagani",
    orbPalette: { primary: "#1a1a1a", secondary: "#b88c0c" },
  },
  // ── Network ──────────────────────────────────────────────────────────
  extro: {
    codename: "extro",
    business: "network",
    role: "linkedin / 1:1 outreach",
    color: "#1e90ff",
    outline: "#f7f9ff",
    glow: "#aed6ff",
    positionDeg: -120, // 11 o'clock
    voiceCapable: true,
    label: "Extro",
    orbPalette: { primary: "#1e90ff", secondary: "#f7f9ff" },
  },
  // ── Personal ─────────────────────────────────────────────────────────
  ford: {
    codename: "ford",
    business: "personal",
    role: "researcher",
    color: "#b87333",
    outline: "#8b0000",
    glow: "#d29462",
    positionDeg: -150, // 10 o'clock
    voiceCapable: true,
    label: "Ford",
    // Copper + dark red + a warm-white highlight.
    orbPalette: { primary: "#b87333", secondary: "#8b0000", tertiary: "#f0ece6" },
  },
  kenny: {
    codename: "kenny",
    business: "markets",
    role: "markets intelligence",
    color: "#0d8a3e",
    outline: "#a02020",
    glow: "#3cb371",
    positionDeg: -30, // 2 o'clock
    voiceCapable: true,
    label: "Kenny",
    // P&L green + red + silver (numbers on a screen).
    orbPalette: { primary: "#0d8a3e", secondary: "#a02020", tertiary: "#dcdcdc" },
  },
  nissan: {
    codename: "nissan",
    business: "personal",
    role: "writer",
    color: "#c0c0c0",
    outline: "#111111",
    glow: "#e5e5e5",
    positionDeg: -60, // 1 o'clock
    voiceCapable: true,
    label: "Nissan",
    orbPalette: { primary: "#c0c0c0", secondary: "#111111" },
  },
  ultron: {
    codename: "ultron",
    business: "personal",
    role: "security + coding",
    color: "#bfbfbf",
    outline: "#c91414",
    glow: "#e74c4c",
    positionDeg: 30, // 4 o'clock
    voiceCapable: false,
    label: "Ultron",
    // Silver + threat red + amber warning.
    orbPalette: { primary: "#bfbfbf", secondary: "#c91414", tertiary: "#ff8c1a" },
  },
  vision: {
    codename: "vision",
    business: "personal",
    role: "security + coding learning",
    color: "#ffe600", // bright yellow
    positionDeg: 45, // 4:30 — sits beside Ultron, its reactive counterpart
    voiceCapable: true,
    label: "Vision",
    orbPalette: { primary: "#ffe600" },
  },
  structuro: {
    codename: "structuro",
    business: "personal",
    role: "habit architecture",
    color: "#4f46e5",
    outline: "#8a94a6",
    glow: "#8b83f0",
    positionDeg: -45, // 1:30 — between Nissan (1) and Kenny (2), the personal cluster
    voiceCapable: true,
    label: "Structuro",
    // Blueprint indigo + scaffold steel — structure/architecture, not a car brand.
    orbPalette: { primary: "#4f46e5", secondary: "#8a94a6" },
  },
  bolt: {
    codename: "bolt",
    business: "personal",
    role: "athletic performance coach",
    color: "#aaff00",
    outline: "#111111",
    glow: "#c2ff4d",
    positionDeg: -15, // 2:30 — personal cluster, between Aston (3) and Kenny (2)
    voiceCapable: true,
    label: "Bolt",
    // Volt green + track black — speed/athletics, not a car brand.
    orbPalette: { primary: "#aaff00", secondary: "#111111" },
  },
};

/**
 * SUPPORT AGENTS — every dispatchable `.claude/agents/*.md` persona that does
 * NOT have an orbital slot.
 *
 * `AGENTS` / `AGENT_CODENAMES` above are the SIXTEEN agents rendered in the 3D
 * orb scene (OrbitalAgents, useAgentScene, AgentNetwork, Orb). That set is
 * deliberately capped — the ring is a fixed clock-face layout and adding ~16
 * more satellites would make it unreadable. So the orb roster stays frozen and
 * the rest of the fleet lives here.
 *
 * Everything that reads "the whole fleet" — the AI Ops - Fleet panel, the
 * per-business dashboards, /api/agents — merges both maps via `ALL_AGENT_META`.
 * The authoritative roster is still the agent FILES (see lib/fleet.ts); this map
 * only supplies display metadata. An agent file with no entry in either map
 * still surfaces, with a title-cased label and a neutral colour.
 *
 * Business assignment keeps every support agent inside an EXISTING business so
 * no new dashboard tab appears; `readRuns` then looks for their state log under
 * `areas/<vaultBiz>/<codename>/state.md` exactly as it does for orb agents.
 */
export interface SupportAgentDef {
  codename: string;
  business: Business;
  role: string;
  color: string;
  label: string;
}

export const SUPPORT_AGENTS: Record<string, SupportAgentDef> = {
  // ── Auctus ────────────────────────────────────────────────────────────
  dyno:      { codename: "dyno",      business: "auctus",   role: "outbound router / verifier", color: "#ff4d00", label: "Dyno" },
  cruise:    { codename: "cruise",    business: "auctus",   role: "email outbound",             color: "#2e8b9a", label: "Cruise" },
  apex:      { codename: "apex",      business: "auctus",   role: "social outbound",            color: "#7b5cff", label: "Apex" },
  paddock:   { codename: "paddock",   business: "auctus",   role: "referrals / warm intros",    color: "#c47f3d", label: "Paddock" },
  spark:     { codename: "spark",     business: "auctus",   role: "text follow-up",             color: "#ff9f1c", label: "Spark" },
  rolls:     { codename: "rolls",     business: "auctus",   role: "chief of staff",             color: "#e8e4d9", label: "Rolls" },
  spotter:   { codename: "spotter",   business: "auctus",   role: "competitive intel",          color: "#5fa8d3", label: "Spotter" },
  // ── Alt. Ego ─────────────────────────────────────────────────────────
  maybach:   { codename: "maybach",   business: "altego",   role: "chief of staff",             color: "#9b8579", label: "Maybach" },
  // ── Network ──────────────────────────────────────────────────────────
  // pirate — Seton Hall alumni relations for the Hall Street Fund. Sits beside
  // extro in the Network business: extro works Kenneth's personal 1:1 layer,
  // pirate works the institutional ask on behalf of the fund.
  pirate:    { codename: "pirate",    business: "network",  role: "alumni relations / events",  color: "#0057b8", label: "Pirate" },
  // hunter — the jobs/internships lane, extro's sibling. Network rather than
  // Personal because the work is the same shape as extro's: source people and
  // openings, verify them, draft the approach, never submit or send.
  hunter:    { codename: "hunter",    business: "network",  role: "opportunity monitor / packets", color: "#5f8d5a", label: "Hunter" },
  // ── Markets ──────────────────────────────────────────────────────────
  berkshire: { codename: "berkshire", business: "markets",  role: "investment scout",           color: "#1b5e3f", label: "Berkshire" },
  belfort:   { codename: "belfort",   business: "markets",  role: "IB interview prep",          color: "#8b1a1a", label: "Belfort" },
  // ── Personal / ops ───────────────────────────────────────────────────
  chairman:  { codename: "chairman",  business: "personal", role: "executive layer",            color: "#d9c27e", label: "Chairman" },
  stark:     { codename: "stark",     business: "personal", role: "full-stack builder",         color: "#e63946", label: "Stark" },
  clipper:   { codename: "clipper",   business: "personal", role: "wiki ingestion",             color: "#6fb3a0", label: "Clipper" },
  "hermes-mail": { codename: "hermes-mail", business: "personal", role: "email triage",         color: "#a8b8d8", label: "Hermes" },
  "inbox-processor": { codename: "inbox-processor", business: "personal", role: "inbox routing", color: "#8a8f98", label: "Inbox" },
};

/**
 * HIDDEN FROM THE FLEET UI — agents that stay fully dispatchable but do not
 * render in the AI Ops · Fleet panel or the per-business dashboard cards.
 *
 * These are background plumbing, not agents Kenneth steers: they fire on their
 * own cron/watcher and there is never a decision to make from seeing their dot.
 * Showing them just costs rows in a bounded, scrolling grid.
 *
 * This is DISPLAY-ONLY. It deliberately does NOT touch `lib/fleet.ts`, which
 * feeds the goal-owner dropdown and server-side owner validation — every agent
 * here remains a valid goal owner and a valid `/dispatch` target. To bring one
 * back into the panel, delete its line.
 */
export const HIDDEN_FROM_FLEET: ReadonlySet<string> = new Set([
  "spotter",          // competitive intel — weekly cron, output is a brief
  "clipper",          // wiki ingestion — fires on clipping arrival
  "hermes-mail",      // email triage — scheduled, draft-only
  "inbox-processor",  // inbox routing — scheduled
]);

/** Display metadata for EVERY agent — orb roster + support roster, one lookup. */
export const ALL_AGENT_META: Record<string, SupportAgentDef> = {
  ...Object.fromEntries(
    Object.values(AGENTS).map((a) => [
      a.codename,
      {
        codename: a.codename as string,
        business: a.business,
        role: a.role,
        // Mirror the satellite rule (`glow ?? color`) so dark-bodied agents
        // (Mercedes #0a0a0a, Pagani #1a1a1a) show a visible dot in the panel.
        color: a.glow ?? a.color,
        label: a.label,
      } satisfies SupportAgentDef,
    ]),
  ),
  ...SUPPORT_AGENTS,
};

export const AGENT_CODENAMES: AgentCodename[] = [
  "mercedes",
  "bmw",
  "aston",
  "lambo",
  "bugatti",
  "ferrari",
  "midas",
  "pagani",
  "extro",
  "ford",
  "kenny",
  "nissan",
  "ultron",
  "vision",
  "structuro",
  "bolt",
];

/** Idle palette for the central orb (Jarvis at rest — no agent dispatched). */
export const IDLE_ORB_PALETTE: OrbPalette = { primary: "#7ec4ff" };

/**
 * Convert polar (deg, vmin radius) → cartesian vmin offsets from viewport
 * center. Used by both AgentStatusRing and OrbitalAgents.
 */
export function agentOffsetVmin(
  codename: AgentCodename,
  radiusVmin: number,
): { x: number; y: number } {
  const a = (AGENTS[codename].positionDeg * Math.PI) / 180;
  return { x: Math.cos(a) * radiusVmin, y: Math.sin(a) * radiusVmin };
}

/**
 * Cycling task text by agent (and the idle/Jarvis-default set).
 * Each list is rendered as a 5-phrase × 2.4s crossfade carousel beneath the orb.
 */
export const ORB_TASK_PHRASES: Record<AgentCodename | "idle", string[]> = {
  idle: [
    "awaiting input",
    "watching the wiki",
    "compass holds",
    "agents idle",
    "system green",
  ],
  mercedes: [
    "scanning industry verticals",
    "surfacing AI gaps",
    "tagging make-more / save-time",
    "flagging Auctus fits",
    "drafting the brief",
  ],
  bmw: [
    "building target lists",
    "enriching accounts",
    "finding decision-makers",
    "surfacing buying signals",
    "writing the CSV",
  ],
  aston: [
    "loading buyer persona",
    "drafting LinkedIn copy",
    "tuning for ops execs",
    "stripping AI tells",
    "checking the hook",
  ],
  bugatti: [
    "mapping consumer AI",
    "sorting threat / data point / insight",
    "scanning the VC layer",
    "flagging breakouts",
    "drafting the brief",
  ],
  ferrari: [
    "live-ingesting competitor",
    "decoding the hook",
    "naming the growth loop",
    "refreshing reference list",
    "drafting concepts",
  ],
  midas: [
    "reading Ferrari brief",
    "drafting five platform cuts",
    "running voice gate",
    "marking placeholders",
    "shipping the artifact",
  ],
  pagani: [
    "reading Midas shot list",
    "uploading assets to Canva",
    "retargeting aspect ratio",
    "laying captions and audio cues",
    "exporting per platform",
  ],
  extro: [
    "scanning relationship CRM",
    "surfacing who's gone quiet",
    "drafting connection requests",
    "tuning for Kenneth's voice",
    "queuing for manual send",
  ],
  ford: [
    "pulling primary sources",
    "triangulating claims",
    "structuring the brief",
    "flagging speculation",
    "linking the wiki graph",
  ],
  kenny: [
    "pulling live market data",
    "running the model",
    "naming assumptions",
    "flagging sensitivities",
    "writing the analysis",
  ],
  nissan: [
    "loading rough notes",
    "rewriting in founder voice",
    "removing AI tells",
    "drafting two variants",
    "shipping inline",
  ],
  ultron: [
    "scanning the surface",
    "checking RLS and middleware",
    "auditing secrets hygiene",
    "ranking findings by severity",
    "writing the report",
  ],
  vision: [
    "scanning CVEs and advisories",
    "reading the RFCs and docs",
    "triangulating primary sources",
    "tying it back to the stack",
    "writing the brief",
  ],
  structuro: [
    "grounding in real routines",
    "naming the identity",
    "stacking the habits",
    "shrinking to two minutes",
    "designing the environment",
  ],
  bolt: [
    "reading the training log",
    "programming the split",
    "balancing CNS load",
    "setting macro targets",
    "checking recovery",
  ],
  lambo: [
    "logging the day's doors",
    "recomputing the funnel",
    "contact / appt / close rates",
    "flagging overdue follow-ups",
    "feeding close-rate back to BMW",
  ],
};
