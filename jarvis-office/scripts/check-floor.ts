/**
 * Headless check of the generated floor.
 *
 * Runs the REAL zone maths and the REAL navmesh generator through
 * three-pathfinding and asserts the three properties the floor depends on:
 *
 *   1. the walkable surface is ONE pathfinding group (three-pathfinding cannot
 *      route between groups, so two groups = an area nobody can reach),
 *   2. every POI sits inside a polygon (findPath returns null for an endpoint
 *      that doesn't, and the agent silently never goes there),
 *   3. a path actually exists from the commons to every desk.
 */
import * as THREE from "three";
import { Pathfinding } from "three-pathfinding";
import { buildFleetSystem, getZoneRoster, agentAtIndex } from "../src/data/agents";
import { ZONES, deskStations, zoneHub, type ZoneDef } from "../src/data/zones";
import { buildNavMeshGeometry, type FootprintBox } from "../src/simulation/world/zoneBuilder";

// ── the real roster, read the way the feed reads it ─────────────────────────
import { readFileSync, readdirSync } from "node:fs";

const ROOT = "C:/Users/lionelke/Downloads/JARVIS";

function extractObjectLiteral(src: string, mapName: string): string {
  const decl = src.indexOf(`export const ${mapName}`);
  if (decl === -1) return "";
  const open = src.indexOf("{", decl);
  let depth = 0;
  for (let i = open; i < src.length; i++) {
    if (src[i] === "{") depth++;
    else if (src[i] === "}" && --depth === 0) return src.slice(open + 1, i);
  }
  return "";
}
function splitRegistryEntries(body: string): Record<string, string> {
  const out: Record<string, string> = {};
  const KEY = /(?:"([^"]+)"|([A-Za-z_$][\w$-]*))\s*:\s*\{/g;
  let m: RegExpExecArray | null;
  while ((m = KEY.exec(body))) {
    const codename = (m[1] || m[2]).toLowerCase();
    const open = m.index + m[0].length - 1;
    let depth = 0;
    let end = -1;
    for (let i = open; i < body.length; i++) {
      if (body[i] === "{") depth++;
      else if (body[i] === "}" && --depth === 0) { end = i; break; }
    }
    if (end === -1) break;
    out[codename] = body.slice(open + 1, end);
    KEY.lastIndex = end;
  }
  return out;
}

const regSrc = readFileSync(`${ROOT}/jarvis-ui/apps/web/config/agents.ts`, "utf8");
const entries = {
  ...splitRegistryEntries(extractObjectLiteral(regSrc, "AGENTS")),
  ...splitRegistryEntries(extractObjectLiteral(regSrc, "SUPPORT_AGENTS")),
};
const files = readdirSync(`${ROOT}/.claude/agents`)
  .filter((f) => f.endsWith(".md"))
  .map((f) => f.replace(/\.md$/, ""))
  .filter((f) => !["readme", "template"].includes(f));

const roster = files.map((codename) => {
  const block = entries[codename] ?? "";
  const pick = (k: string) => (block.match(new RegExp(`\\b${k}: "([^"]*)"`)) || [])[1];
  return {
    codename,
    label: pick("label") || codename,
    business: pick("business") || "other",
    color: pick("glow") || pick("color") || "#8a8a8a",
    role: "",
    description: "",
    state: "idle",
    detail: "",
    since: null,
    lastRun: null,
    lastStatus: null,
    lastBrief: null,
    lastCost: 0,
    lastTurns: 0,
    lastDurationMs: 0,
    spendToday: 0,
    runsToday: 0,
  } as any;
});

buildFleetSystem(roster);

// ── blockers: the same boxes zoneBuilder derives from the GLB ───────────────
// Desk AABB in its own local frame, straight out of office.glb, with the part
// offset already applied relative to the seat.
const DESK_LOCAL = { minX: -0.75, maxX: 0.61, minZ: 0.16, maxZ: 0.89 };

function rotatedBox(seatX: number, seatZ: number, yaw: number): FootprintBox {
  const corners: [number, number][] = [
    [DESK_LOCAL.minX, DESK_LOCAL.minZ],
    [DESK_LOCAL.maxX, DESK_LOCAL.minZ],
    [DESK_LOCAL.minX, DESK_LOCAL.maxZ],
    [DESK_LOCAL.maxX, DESK_LOCAL.maxZ],
  ];
  const c = Math.cos(yaw);
  const s = Math.sin(yaw);
  const xs = corners.map(([x, z]) => seatX + x * c + z * s);
  const zs = corners.map(([x, z]) => seatZ - x * s + z * c);
  return { minX: Math.min(...xs), maxX: Math.max(...xs), minZ: Math.min(...zs), maxZ: Math.max(...zs) };
}

// Commons furniture worth blocking, world-space, measured from office.glb.
const COMMONS_BLOCKERS: FootprintBox[] = [
  { minX: -4.505, maxX: -2.505, minZ: 3.652, maxZ: 4.232 }, // counter
  { minX: -3.413, maxX: -2.513, minZ: -3.907, maxZ: -3.007 }, // cafe table
  { minX: -5.271, maxX: -4.751, minZ: -4.769, maxZ: -2.509 }, // cabinet (rotated)
  { minX: 2.014, maxX: 3.994, minZ: 2.282, maxZ: 2.662 }, // board
  { minX: -4.964, maxX: -3.112, minZ: 0.945, maxZ: 1.407 }, // sofa
  // The four authored commons desks.
  { minX: 0.944, maxX: 2.304, minZ: -3.547, maxZ: -2.817 },
  { minX: 2.716, maxX: 4.076, minZ: -3.547, maxZ: -2.817 },
  { minX: 2.226, maxX: 2.956, minZ: -1.881, maxZ: -0.521 },
  { minX: 1.246, maxX: 1.976, minZ: -1.985, maxZ: -0.625 },
];

const blockers: FootprintBox[] = [...COMMONS_BLOCKERS];
const anchors: { x: number; z: number; what: string }[] = [];

// Authored POIs in the commons.
const AUTHORED: [string, number, number][] = [
  ["idle-area-hub", -2.045, 2.361],
  ["idle-area-boardroom", 1.269, 3.54],
  ["idle-area-canteen", -3.227, -1.088],
  ["idle-area-workspace", 3.145, 0.522],
  ["sit_idle-1", -3.175, -4.463],
  ["sit_idle-2", -3.743, -2.86],
  ["sit_idle-3", -4.461, 1.304],
  ["sit_idle-4", -3.62, 1.308],
  ["sit_work-1", -4.135, 4.49],
  ["sit_work-2", 1.579, -3.671],
  ["sit_work-3", 3.351, -3.671],
  ["sit_work-4", 3.092, -1.271],
  ["sit_work-5", 1.1, -1.235],
  ["idle-spawn-1", -3.142, 4.466],
  ["idle-spawn-2", -3.568, -1.294],
  ["idle-spawn-3", 4.062, 3.35],
  ["idle-spawn-4", 3.769, -0.072],
  ["idle-spawn-5", 2.575, 3.946],
];
for (const [id, x, z] of AUTHORED) anchors.push({ x, z, what: id });

const zoneSeats: { zone: ZoneDef; index: number; x: number; z: number }[] = [];
for (const zone of ZONES) {
  const indices = getZoneRoster().get(zone.id) ?? [];
  const stations = deskStations(zone, indices.length);
  stations.forEach((st, i) => {
    blockers.push(rotatedBox(st.seat.x, st.seat.z, st.yaw));
    anchors.push({ x: st.seat.x, z: st.seat.z, what: `sit_work-${indices[i]} (${agentAtIndex(indices[i])})` });
    anchors.push({ x: st.stand.x, z: st.stand.z, what: `spawn-${indices[i]}` });
    zoneSeats.push({ zone, index: indices[i], x: st.seat.x, z: st.seat.z });
  });
  const hub = zoneHub(zone);
  anchors.push({ x: hub.x, z: hub.z, what: `area-zone-${zone.id}` });
}

// ── build + assert ──────────────────────────────────────────────────────────
const geometry = buildNavMeshGeometry({
  blockers,
  anchors: anchors.map((a) => ({ x: a.x, z: a.z })),
});
const tris = geometry.getAttribute("position").count / 3;
const zoneData: any = Pathfinding.createZone(geometry as any);

let failures = 0;
const fail = (msg: string) => {
  console.log(`  FAIL  ${msg}`);
  failures++;
};

console.log(`navmesh: ${tris} triangles, ${zoneData.groups.length} group(s)`);
if (zoneData.groups.length !== 1) fail(`expected exactly 1 pathfinding group, got ${zoneData.groups.length}`);

const pf = new Pathfinding();
pf.setZoneData("level", zoneData);

console.log(`\n[1] every POI inside a polygon (${anchors.length} checked)`);
for (const a of anchors) {
  const g = (pf as any).getGroup("level", new THREE.Vector3(a.x, 0.01, a.z), true);
  if (g === null) fail(`${a.what} at (${a.x.toFixed(2)}, ${a.z.toFixed(2)}) is off the navmesh`);
}
if (failures === 0) console.log("  ok");

console.log(`\n[2] commons -> every desk is walkable (${zoneSeats.length} routes)`);
const from = new THREE.Vector3(0, 0.01, 0);
const before = failures;
for (const seat of zoneSeats) {
  const to = new THREE.Vector3(seat.x, 0.01, seat.z);
  const group = pf.getGroup("level", from);
  const path = group === null ? null : pf.findPath(from, to, "level", group);
  if (!path || path.length === 0) {
    fail(`no path to ${agentAtIndex(seat.index)}'s desk in ${seat.zone.label} (${seat.x.toFixed(1)}, ${seat.z.toFixed(1)})`);
  }
}
if (failures === before) console.log("  ok");

console.log(`\n[3] zone occupancy`);
for (const zone of ZONES) {
  const indices = getZoneRoster().get(zone.id) ?? [];
  console.log(
    `  ${zone.label.padEnd(18)} ${String(indices.length).padStart(2)}  ${indices.map((i) => agentAtIndex(i)).join(" ")}`,
  );
}

console.log(failures === 0 ? "\nALL CHECKS PASSED" : `\n${failures} FAILURE(S)`);
process.exit(failures === 0 ? 0 : 1);
