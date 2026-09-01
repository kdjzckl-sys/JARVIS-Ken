import * as THREE from 'three/webgpu';
import {
  COMMONS_BOUNDS,
  FLOOR_BOUNDS,
  ZONES,
  deskStations,
  zoneHub,
  zoneLabelAnchor,
  type ZoneDef,
} from '../../data/zones';
import { agentAtIndex, getZoneRoster } from '../../data/agents';
import type { PoiManager } from './PoiManager';

/**
 * Builds the enlarged floor around the authored room.
 *
 * office.glb is a 10×10 m room with four desks. That was the whole world; here
 * it becomes the commons at the centre of a 36×37.5 m floor with six working
 * areas laid out around it. Everything generated is built from parts already in
 * the model — the desk, chair, monitor and lamp are cloned out of the GLB — so
 * the new wings look like the same office rather than a different one bolted on.
 *
 * The navmesh is generated too, and deliberately replaces the authored one: two
 * disjoint meshes would be two disjoint pathfinding groups, and three-pathfinding
 * cannot route between groups. Instead the whole floor is one grid, holes are
 * punched under the furniture, and a flood fill from the commons guarantees a
 * single connected region — there is no configuration of this file that can
 * produce an area an agent cannot walk to.
 */

const Y_AXIS = new THREE.Vector3(0, 1, 0);
const X_AXIS = new THREE.Vector3(1, 0, 0);

/** Navmesh height, matching the authored mesh in office.glb. */
const NAV_Y = 0.01;
/** Navmesh cell size. Both floor spans are exact multiples of it. */
const CELL = 0.75;
/**
 * Footprint area below which furniture is not worth cutting out of the navmesh.
 * Keeps chairs, monitors, lamps and plants walkable — clipping a plant is
 * invisible, and every hole is a chance to strand a destination.
 */
const MIN_BLOCKER_AREA = 0.6;

export interface FootprintBox {
  minX: number;
  maxX: number;
  minZ: number;
  maxZ: number;
}

export interface ZoneWorld {
  /** Furniture footprints, for cutting the navmesh. */
  blockers: FootprintBox[];
  /** Points that must stay walkable no matter what — every POI. */
  anchors: { x: number; z: number }[];
}

// ── The desk assembly, lifted out of the model ───────────────────────────────

/**
 * Offsets are measured from the SEAT of the authored station whose POI carries
 * no rotation (`poi-sit_work-2`), so the numbers are already in a frame where
 * the character faces +z. A station at yaw θ is the same offsets through Ry(θ).
 */
const DESK_PARTS: { name: string; offset: [number, number, number] }[] = [
  { name: 'static-work-desk.001', offset: [-0.184, 0, 0.529] },
  { name: 'static-work-chair.001', offset: [0, 0, 0] },
  { name: 'static-pc.001', offset: [0.009, 0.504, 0.474] },
  { name: 'static-flexo.001', offset: [-0.689, 0.505, 0.616] },
];

/** Every source part is modelled facing the other way; stations re-apply it. */
const DESK_PART_YAW = Math.PI;

interface DeskPart {
  source: THREE.Mesh;
  offset: THREE.Vector3;
}

/**
 * Find a mesh by its name in the source file.
 *
 * GLTFLoader runs every node name through `PropertyBinding.sanitizeNodeName`,
 * which strips `.` `:` `/` `[` `]` — so `static-work-desk.001` in the GLB is
 * `static-work-desk001` in the scene, and an exact lookup on the authored name
 * finds nothing. That is not a hypothetical: it is what shipped the first time,
 * and the only symptom was six empty zones and the whole fleet standing in the
 * commons, because the caller treated "no parts" as a reason to skip quietly.
 */
function findMesh(office: THREE.Object3D, name: string): THREE.Mesh | undefined {
  const normalise = (n: string) => n.replace(/[\s.:/[\]]/g, '').toLowerCase();
  const target = normalise(name);
  let found: THREE.Mesh | undefined;
  office.traverse((child) => {
    if (found || !(child as any).isMesh) return;
    if (normalise(child.name) === target) found = child as THREE.Mesh;
  });
  return found;
}

function extractDeskTemplate(office: THREE.Object3D): DeskPart[] {
  const parts: DeskPart[] = [];
  for (const { name, offset } of DESK_PARTS) {
    const src = findMesh(office, name);
    if (src) parts.push({ source: src, offset: new THREE.Vector3(...offset) });
    else console.warn(`[office] desk part "${name}" is missing from office.glb`);
  }
  return parts;
}

// ── Helpers ─────────────────────────────────────────────────────────────────

function footprintOf(object: THREE.Object3D): FootprintBox {
  const box = new THREE.Box3().setFromObject(object);
  return { minX: box.min.x, maxX: box.max.x, minZ: box.min.z, maxZ: box.max.z };
}

function isWorthBlocking(box: FootprintBox): boolean {
  return (box.maxX - box.minX) * (box.maxZ - box.minZ) >= MIN_BLOCKER_AREA;
}

/** Flat-on-the-floor orientation for a plane in a zone's local frame. */
function padQuaternion(yaw: number): THREE.Quaternion {
  return new THREE.Quaternion()
    .setFromAxisAngle(Y_AXIS, yaw)
    .multiply(new THREE.Quaternion().setFromAxisAngle(X_AXIS, -Math.PI / 2));
}

/**
 * Which way up a zone's floor sign should read.
 *
 * The sign has to lie along the zone's desk rows, which leaves exactly two
 * choices — `yaw` or `yaw + π` — and they are 180° apart, so one of them is
 * upside down. "Away from the commons" is the wrong rule and shipped that way:
 * it reads correctly for the north and west wings and upside down for the south
 * and east ones, because away-from-the-commons points back at the camera there.
 *
 * The rule that actually works is about the VIEWER: the camera orbits from
 * +x/+z, so the text's up-vector should lean toward -x/-z. Under
 * `padQuaternion(φ)` that up-vector is `(-sin φ, 0, -cos φ)`, so pick whichever
 * of the two candidates minimises `x + z` of it.
 */
function signYaw(zoneYaw: number): number {
  const leansTowardCamera = (phi: number) => -Math.sin(phi) - Math.cos(phi);
  const flipped = zoneYaw + Math.PI;
  return leansTowardCamera(zoneYaw) <= leansTowardCamera(flipped) ? zoneYaw : flipped;
}

function flatPlane(
  width: number,
  depth: number,
  color: string,
  opacity: number,
): THREE.Mesh {
  const mat = new THREE.MeshBasicNodeMaterial({
    color: new THREE.Color(color),
    transparent: true,
    opacity,
    depthWrite: false,
  });
  return new THREE.Mesh(new THREE.PlaneGeometry(width, depth), mat);
}

/**
 * Zone signage, rendered to a canvas and laid flat on the floor.
 *
 * A floor decal rather than a billboard: the camera is a fixed-pitch orbit, so
 * text on the ground stays legible from every angle it can reach, and there is
 * no sprite to fight the WebGPU pipeline over.
 */
function signTexture(zone: ZoneDef): THREE.CanvasTexture | null {
  const W = 1024;
  const H = 256;
  const canvas = document.createElement('canvas');
  canvas.width = W;
  canvas.height = H;
  const ctx = canvas.getContext('2d');
  if (!ctx) return null;

  ctx.clearRect(0, 0, W, H);
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';

  ctx.fillStyle = zone.accent;
  ctx.globalAlpha = 0.95;
  ctx.font = '600 104px ui-sans-serif, system-ui, "Segoe UI", sans-serif';
  ctx.fillText(zone.label.toUpperCase(), W / 2, H * 0.36);

  ctx.fillStyle = '#cbd5e1';
  ctx.globalAlpha = 0.6;
  ctx.font = '400 42px ui-sans-serif, system-ui, "Segoe UI", sans-serif';
  ctx.fillText(zone.sublabel, W / 2, H * 0.74);

  const tex = new THREE.CanvasTexture(canvas);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.anisotropy = 4;
  return tex;
}

// ── Floor ───────────────────────────────────────────────────────────────────

function buildFloorSlab(root: THREE.Object3D, themeColor: THREE.Color): void {
  const w = FLOOR_BOUNDS.maxX - FLOOR_BOUNDS.minX;
  const d = FLOOR_BOUNDS.maxZ - FLOOR_BOUNDS.minZ;
  const cx = (FLOOR_BOUNDS.minX + FLOOR_BOUNDS.maxX) / 2;
  const cz = (FLOOR_BOUNDS.minZ + FLOOR_BOUNDS.maxZ) / 2;

  const slab = new THREE.Mesh(
    new THREE.PlaneGeometry(w, d),
    new THREE.MeshStandardNodeMaterial({ color: 0x16161b, roughness: 1, metalness: 0.08 }),
  );
  slab.name = 'generated-floor';
  slab.quaternion.copy(padQuaternion(0));
  slab.position.set(cx, 0, cz);
  slab.receiveShadow = true;
  root.add(slab);

  // Perimeter trim. Named `colored-` so the existing theme hook keeps working —
  // the authored border it replaces is hidden along with the authored floor.
  const TRIM = 0.4;
  const HEIGHT = 0.1;
  const trimMat = new THREE.MeshStandardNodeMaterial({
    color: themeColor,
    roughness: 0.5,
    metalness: 0.45,
  });
  const edges: [number, number, number, number][] = [
    [w + TRIM * 2, TRIM, cx, FLOOR_BOUNDS.minZ - TRIM / 2],
    [w + TRIM * 2, TRIM, cx, FLOOR_BOUNDS.maxZ + TRIM / 2],
    [TRIM, d, FLOOR_BOUNDS.minX - TRIM / 2, cz],
    [TRIM, d, FLOOR_BOUNDS.maxX + TRIM / 2, cz],
  ];
  edges.forEach(([ew, ed, ex, ez], i) => {
    const bar = new THREE.Mesh(new THREE.BoxGeometry(ew, HEIGHT, ed), trimMat);
    bar.name = `colored-trim-${i}`;
    bar.position.set(ex, HEIGHT / 2, ez);
    bar.receiveShadow = true;
    root.add(bar);
  });

  // The commons reads as a room rather than a gap between wings.
  const commons = flatPlane(
    COMMONS_BOUNDS.maxX - COMMONS_BOUNDS.minX,
    COMMONS_BOUNDS.maxZ - COMMONS_BOUNDS.minZ,
    '#e2e8f0',
    0.05,
  );
  commons.name = 'generated-commons-pad';
  commons.quaternion.copy(padQuaternion(0));
  commons.position.set(0, 0.008, 0);
  root.add(commons);
}

function buildZonePad(root: THREE.Object3D, zone: ZoneDef): void {
  const q = padQuaternion(zone.yaw);

  const outer = flatPlane(zone.size.across, zone.size.deep, zone.accent, 0.17);
  outer.name = `generated-pad-${zone.id}`;
  outer.quaternion.copy(q);
  outer.position.set(zone.center.x, 0.008, zone.center.z);
  root.add(outer);

  const inner = flatPlane(zone.size.across - 0.8, zone.size.deep - 0.8, zone.accent, 0.07);
  inner.name = `generated-pad-inner-${zone.id}`;
  inner.quaternion.copy(q);
  inner.position.set(zone.center.x, 0.012, zone.center.z);
  root.add(inner);

  const tex = signTexture(zone);
  if (!tex) return;

  const signWidth = Math.min(zone.size.across, 9);
  const sign = new THREE.Mesh(
    new THREE.PlaneGeometry(signWidth, signWidth * 0.25),
    new THREE.MeshBasicNodeMaterial({ map: tex, transparent: true, depthWrite: false }),
  );
  sign.name = `generated-sign-${zone.id}`;
  // Rotating a further half-turn puts the text's top edge on the far side of
  // the zone, so it reads right-way-up from the commons.
  sign.quaternion.copy(padQuaternion(zone.yaw + Math.PI));
  const anchor = zoneLabelAnchor(zone);
  sign.position.set(anchor.x, 0.02, anchor.z);
  root.add(sign);
}

// ── Desks ───────────────────────────────────────────────────────────────────

function buildZoneStations(
  root: THREE.Object3D,
  poiManager: PoiManager,
  parts: DeskPart[],
  zone: ZoneDef,
  indices: number[],
): FootprintBox[] {
  const blockers: FootprintBox[] = [];
  const stations = deskStations(zone, indices.length);

  stations.forEach((station, i) => {
    const index = indices[i];
    const facing = new THREE.Quaternion().setFromAxisAngle(Y_AXIS, station.yaw);
    const partSpin = new THREE.Quaternion().setFromAxisAngle(Y_AXIS, DESK_PART_YAW);

    for (const part of parts) {
      const clone = part.source.clone();
      // Generated furniture must not look like an authored POI or a themed mesh
      // to the traversals that read this group by name.
      clone.name = `generated-desk-${zone.id}-${i}`;
      const offset = part.offset.clone().applyQuaternion(facing);
      clone.position.set(station.seat.x + offset.x, offset.y, station.seat.z + offset.z);
      clone.quaternion.copy(facing).multiply(partSpin);
      clone.castShadow = true;
      clone.receiveShadow = true;
      root.add(clone);

      const box = footprintOf(clone);
      if (isWorthBlocking(box)) blockers.push(box);
    }

    const codename = agentAtIndex(index);
    poiManager.addPoi({
      id: `sit_work-${index}`,
      position: new THREE.Vector3(station.seat.x, 0, station.seat.z),
      quaternion: facing.clone(),
      arrivalState: 'sit_work',
      occupiedBy: null,
      label: codename ? `${codename}'s desk` : undefined,
    });
    poiManager.addPoi({
      id: `spawn-${index}`,
      position: new THREE.Vector3(station.stand.x, 0, station.stand.z),
      quaternion: facing.clone(),
      arrivalState: 'idle',
      occupiedBy: null,
    });
  });

  const hub = zoneHub(zone);
  poiManager.addPoi({
    id: `area-zone-${zone.id}`,
    position: new THREE.Vector3(hub.x, 0, hub.z),
    quaternion: new THREE.Quaternion().setFromAxisAngle(Y_AXIS, zone.yaw),
    arrivalState: 'idle',
    occupiedBy: null,
    label: `${zone.label} floor`,
  });

  return blockers;
}

// ── Entry point ─────────────────────────────────────────────────────────────

export function buildZoneWorld(
  office: THREE.Object3D,
  poiManager: PoiManager,
  themeColor: THREE.Color,
): ZoneWorld {
  const blockers: FootprintBox[] = [];

  // Authored furniture already in the commons — cut it out of the navmesh too,
  // so the enlarged floor doesn't regress on the one thing the authored navmesh
  // got right.
  office.traverse((child) => {
    if (!(child as any).isMesh) return;
    const name = child.name.toLowerCase();
    if (!name.startsWith('static-') || name.includes('floor')) return;
    const box = footprintOf(child);
    if (isWorthBlocking(box)) blockers.push(box);
  });

  buildFloorSlab(office, themeColor);

  const parts = extractDeskTemplate(office);
  const roster = getZoneRoster();

  for (const zone of ZONES) {
    buildZonePad(office, zone);
    const indices = roster.get(zone.id) ?? [];
    // Note the order: stations are laid out even with no furniture to clone.
    // The POIs are what put agents in their own area — dropping them because
    // the model changed would silently pile the whole fleet into the commons.
    if (indices.length === 0) continue;
    blockers.push(...buildZoneStations(office, poiManager, parts, zone, indices));
  }

  const anchors = poiManager.getAllPois().map((p) => ({ x: p.position.x, z: p.position.z }));
  return { blockers, anchors };
}

// ── Navmesh ─────────────────────────────────────────────────────────────────

/**
 * Generate the walkable surface as one connected grid.
 *
 * Three rules, in order, and the order is the point:
 *   1. block cells that furniture meaningfully covers,
 *   2. un-block any cell holding a POI — a destination outside the mesh makes
 *      `findPath` return null and the agent silently never goes there,
 *   3. keep only what a flood fill from the commons reaches, so the result is
 *      always a single pathfinding group.
 */
export function buildNavMeshGeometry(world: ZoneWorld): THREE.BufferGeometry {
  const cols = Math.round((FLOOR_BOUNDS.maxX - FLOOR_BOUNDS.minX) / CELL);
  const rows = Math.round((FLOOR_BOUNDS.maxZ - FLOOR_BOUNDS.minZ) / CELL);
  const cellArea = CELL * CELL;
  const blocked = new Uint8Array(cols * rows);

  const cellX = (c: number) => FLOOR_BOUNDS.minX + c * CELL;
  const cellZ = (r: number) => FLOOR_BOUNDS.minZ + r * CELL;

  for (let r = 0; r < rows; r++) {
    const z0 = cellZ(r);
    const z1 = z0 + CELL;
    for (let c = 0; c < cols; c++) {
      const x0 = cellX(c);
      const x1 = x0 + CELL;
      for (const b of world.blockers) {
        const ox = Math.min(b.maxX, x1) - Math.max(b.minX, x0);
        if (ox <= 0) continue;
        const oz = Math.min(b.maxZ, z1) - Math.max(b.minZ, z0);
        if (oz <= 0) continue;
        // A blocker that merely grazes a cell shouldn't cost the whole cell.
        if (ox * oz > cellArea * 0.25) {
          blocked[r * cols + c] = 1;
          break;
        }
      }
    }
  }

  const cellOf = (x: number, z: number): number => {
    const c = Math.min(cols - 1, Math.max(0, Math.floor((x - FLOOR_BOUNDS.minX) / CELL)));
    const r = Math.min(rows - 1, Math.max(0, Math.floor((z - FLOOR_BOUNDS.minZ) / CELL)));
    return r * cols + c;
  };

  for (const a of world.anchors) blocked[cellOf(a.x, a.z)] = 0;

  // Flood fill, 4-connected — which is exactly the connectivity rule the
  // pathfinder uses, since only edge-sharing cells share two vertices.
  const reachable = new Uint8Array(cols * rows);
  let start = cellOf(0, 0);
  if (blocked[start]) {
    start = blocked.findIndex((v) => v === 0);
    if (start < 0) return new THREE.BufferGeometry();
  }
  const stack = [start];
  reachable[start] = 1;
  while (stack.length > 0) {
    const cur = stack.pop()!;
    const r = Math.floor(cur / cols);
    const c = cur - r * cols;
    const push = (nc: number, nr: number) => {
      if (nc < 0 || nr < 0 || nc >= cols || nr >= rows) return;
      const id = nr * cols + nc;
      if (blocked[id] || reachable[id]) return;
      reachable[id] = 1;
      stack.push(id);
    };
    push(c - 1, r);
    push(c + 1, r);
    push(c, r - 1);
    push(c, r + 1);
  }

  const verts: number[] = [];
  for (let r = 0; r < rows; r++) {
    for (let c = 0; c < cols; c++) {
      if (!reachable[r * cols + c]) continue;
      const x0 = cellX(c);
      const x1 = x0 + CELL;
      const z0 = cellZ(r);
      const z1 = z0 + CELL;
      verts.push(x0, NAV_Y, z0, x0, NAV_Y, z1, x1, NAV_Y, z1);
      verts.push(x0, NAV_Y, z0, x1, NAV_Y, z1, x1, NAV_Y, z0);
    }
  }

  const geometry = new THREE.BufferGeometry();
  geometry.setAttribute('position', new THREE.Float32BufferAttribute(verts, 3));
  return geometry;
}
