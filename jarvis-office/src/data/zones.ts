/**
 * The floor plan.
 *
 * Upstream shipped one 10×10 m room for a five-agent team. Thirty-three agents
 * in that room is a crowd, not an office — you cannot tell who works on what,
 * which is the only reason to render the fleet as people in the first place.
 *
 * So the floor is six working areas around the authored room, which becomes the
 * central commons (its counter, sofa, board and cafe table are the only
 * furniture in the model that reads as shared space). An agent's area is
 * decided by the business it belongs to in the cockpit registry, with a short
 * list of deliberate overrides below — the registry is a dashboard taxonomy,
 * and two of its groupings don't survive contact with a floor.
 *
 * ── Frames ──────────────────────────────────────────────────────────────────
 * Every zone has a local frame: local +z is the direction its seated agents
 * FACE (into their desks), local x runs across the desk rows. `yaw` is the
 * rotation that takes local +z to that world direction, so:
 *
 *   world = center + Ry(yaw) · (lx, 0, lz)
 *
 * Zones face outward, away from the commons. Desks line the outer edge and the
 * circulation space — where dispatched and blocked agents gather — sits on the
 * commons side. That's how real floors are laid out, and it means the camera
 * orbiting the commons sees people at work rather than a wall of monitors.
 */

export type ZoneId = "auctus" | "altego" | "markets" | "network" | "build" | "personal";

export interface ZoneDef {
  id: ZoneId;
  label: string;
  /** One line under the label — what the area is for. */
  sublabel: string;
  /** Floor-pad accent. Six deliberately distinct hues, readable from above. */
  accent: string;
  /** Pad centre in world space. */
  center: { x: number; z: number };
  /** Pad size in the zone's LOCAL frame: `across` = lateral, `deep` = toward the desks. */
  size: { across: number; deep: number };
  /** Rotation taking local +z to the direction seated agents face. */
  yaw: number;
  /** Desk stations per row. Rows grow back toward the commons. */
  deskCols: number;
}

const N = Math.PI; // faces -z  (north wing, looking away from the commons)
const S = 0; // faces +z  (south wing)
const W = -Math.PI / 2; // faces -x  (west wing)
const E = Math.PI / 2; // faces +x  (east wing)

export const ZONES: ZoneDef[] = [
  {
    id: "auctus",
    label: "Auctus",
    sublabel: "research · lead-gen · outbound · pipeline",
    accent: "#3b82f6",
    center: { x: -7, z: -11 },
    size: { across: 12, deep: 11 },
    yaw: N,
    deskCols: 4,
  },
  {
    id: "altego",
    label: "Alt. Ego",
    sublabel: "market intel · marketing · production",
    accent: "#ef4444",
    center: { x: 8.5, z: -11 },
    size: { across: 9, deep: 9 },
    yaw: N,
    deskCols: 3,
  },
  {
    id: "markets",
    label: "Markets",
    sublabel: "quant · investment scouting · the desk",
    accent: "#10b981",
    center: { x: -11.5, z: 0 },
    size: { across: 9, deep: 8 },
    yaw: W,
    deskCols: 3,
  },
  {
    id: "build",
    label: "Build & Security",
    sublabel: "ship it · audit it · learn it",
    accent: "#a855f7",
    center: { x: 11.5, z: 0 },
    size: { across: 9, deep: 8 },
    yaw: E,
    deskCols: 3,
  },
  {
    id: "network",
    label: "Network",
    sublabel: "relationships · alumni · opportunities",
    accent: "#f59e0b",
    center: { x: -7.5, z: 11 },
    size: { across: 9, deep: 8 },
    yaw: S,
    deskCols: 3,
  },
  {
    id: "personal",
    label: "Personal",
    sublabel: "chairman · research · writing · training",
    accent: "#94a3b8",
    center: { x: 7, z: 11 },
    size: { across: 12, deep: 9 },
    yaw: S,
    deskCols: 4,
  },
];

export const ZONE_BY_ID: Record<ZoneId, ZoneDef> = Object.fromEntries(
  ZONES.map((z) => [z.id, z]),
) as Record<ZoneId, ZoneDef>;

/**
 * Overrides where the registry's business is the wrong answer for a floor.
 *
 * The registry files Ultron, Vision and Stark under "personal" so they land on
 * the personal dashboard, but they are the build bench — the auditor, the
 * learner and the builder work as a unit and belong at adjacent desks.
 * Everything else follows its business.
 */
const ZONE_OVERRIDES: Record<string, ZoneId> = {
  ultron: "build",
  vision: "build",
  stark: "build",
};

/** Registry business → zone, for everything not overridden above. */
const ZONE_FOR_BUSINESS: Record<string, ZoneId> = {
  auctus: "auctus",
  altego: "altego",
  markets: "markets",
  network: "network",
  personal: "personal",
};

/** Which area an agent works in. Unknown businesses land in Personal. */
export function zoneIdFor(codename: string, business: string): ZoneId {
  return ZONE_OVERRIDES[codename] ?? ZONE_FOR_BUSINESS[business] ?? "personal";
}

// ── Geometry ────────────────────────────────────────────────────────────────

/**
 * The generated floor slab — wide enough to hold every pad with a walking
 * margin. Both spans are exact multiples of the navmesh cell size (0.75 m) so
 * the generated grid tiles them without a ragged final row.
 */
export const FLOOR_BOUNDS = { minX: -18, maxX: 18, minZ: -19.5, maxZ: 18 };

/** The authored GLB room, kept as the commons. Nothing generated goes inside it. */
export const COMMONS_BOUNDS = { minX: -5, maxX: 5, minZ: -5, maxZ: 5 };

/** Metres between desk stations, across a row and between rows. */
const PITCH_ACROSS = 2.2;
const PITCH_BACK = 2.6;
/** Clearance from the outer pad edge to the front row's seat. */
const FRONT_MARGIN = 1.5;

export interface Vec2 {
  x: number;
  z: number;
}

/** Local (lx, lz) in a zone's frame → world (x, z). */
export function zoneToWorld(zone: ZoneDef, lx: number, lz: number): Vec2 {
  const c = Math.cos(zone.yaw);
  const s = Math.sin(zone.yaw);
  return {
    x: zone.center.x + lx * c + lz * s,
    z: zone.center.z - lx * s + lz * c,
  };
}

/** The zone's world-space axis-aligned footprint. */
export function zoneFootprint(zone: ZoneDef): {
  minX: number;
  maxX: number;
  minZ: number;
  maxZ: number;
} {
  const half = { across: zone.size.across / 2, deep: zone.size.deep / 2 };
  const corners = [
    zoneToWorld(zone, -half.across, -half.deep),
    zoneToWorld(zone, half.across, -half.deep),
    zoneToWorld(zone, -half.across, half.deep),
    zoneToWorld(zone, half.across, half.deep),
  ];
  return {
    minX: Math.min(...corners.map((c) => c.x)),
    maxX: Math.max(...corners.map((c) => c.x)),
    minZ: Math.min(...corners.map((c) => c.z)),
    maxZ: Math.max(...corners.map((c) => c.z)),
  };
}

export interface DeskStation {
  /** Where the character sits. The desk assembly is built around this point. */
  seat: Vec2;
  /** Where the character stands when it has no work — one step behind the chair. */
  stand: Vec2;
  /** Facing for both, in world space. */
  yaw: number;
}

/**
 * Lay out `count` desk stations in the zone, front row first.
 *
 * Rows grow backward (toward the commons) so the front row always hugs the
 * outer edge no matter how many agents the zone holds.
 */
export function deskStations(zone: ZoneDef, count: number): DeskStation[] {
  const cols = Math.max(1, zone.deskCols);
  const frontLz = zone.size.deep / 2 - FRONT_MARGIN;
  const out: DeskStation[] = [];

  for (let i = 0; i < count; i++) {
    const col = i % cols;
    const row = Math.floor(i / cols);
    // Short final rows stay centred rather than left-aligned.
    const inRow = Math.min(cols, count - row * cols);
    const lx = (col - (inRow - 1) / 2) * PITCH_ACROSS;
    const lz = frontLz - row * PITCH_BACK;
    out.push({
      seat: zoneToWorld(zone, lx, lz),
      stand: zoneToWorld(zone, lx, lz - 1.1),
      yaw: zone.yaw,
    });
  }
  return out;
}

/** Where a zone's agents gather when dispatched, blocked or stalled. */
export function zoneHub(zone: ZoneDef): Vec2 {
  return zoneToWorld(zone, 0, -zone.size.deep / 2 + 1.2);
}

/**
 * Where the zone's floor sign sits — just past the outer edge, behind the front
 * desk row. That's where signage goes on a real floor, and it's the one band of
 * the pad that no desk, spawn spot or hub ring ever occupies.
 */
export function zoneLabelAnchor(zone: ZoneDef): Vec2 {
  return zoneToWorld(zone, 0, zone.size.deep / 2 + 1.0);
}
