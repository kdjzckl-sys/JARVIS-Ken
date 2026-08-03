import * as THREE from 'three/webgpu';
import type { NavMeshManager } from '../pathfinding/NavMeshManager';
import type { PoiManager } from './PoiManager';

/**
 * The office ships five spawn markers because it was built for a five-agent
 * team. JARVIS has thirty-odd agents, and five markers means five stacks of
 * bodies standing inside each other on load.
 *
 * So: keep the authored markers (they're placed with intent), then fill the
 * rest of the walkable floor with generated ones until every character has its
 * own square metre. Candidates are validated against the navmesh, so nothing
 * spawns inside a wall or off the edge of the world.
 *
 * @returns how many markers were generated.
 */
export function ensureSpawnPoints(
  poiManager: PoiManager,
  navMesh: NavMeshManager,
  needed: number,
): number {
  const existing = poiManager.getPoisByPrefix('spawn');
  if (existing.length >= needed || !navMesh.isReady()) return 0;

  // Grow outward from the middle of the authored spawn area so generated
  // markers land in the same part of the room, not scattered into corners.
  const centre = new THREE.Vector3();
  if (existing.length > 0) {
    for (const poi of existing) centre.add(poi.position);
    centre.divideScalar(existing.length);
  }

  /** Metres between neighbours — wide enough that nobody clips. */
  const STEP = 1.1;
  /** Rings of candidates to try before giving up on a cramped floor. */
  const MAX_RING = 12;

  const taken = existing.map((p) => p.position.clone());
  const isClear = (p: THREE.Vector3) => taken.every((t) => t.distanceToSquared(p) > (STEP * 0.8) ** 2);

  let made = 0;
  for (let ring = 1; ring <= MAX_RING && existing.length + made < needed; ring++) {
    // Walk the perimeter of a square ring — a spiral without the bookkeeping.
    for (let dx = -ring; dx <= ring && existing.length + made < needed; dx++) {
      for (let dz = -ring; dz <= ring && existing.length + made < needed; dz++) {
        if (Math.max(Math.abs(dx), Math.abs(dz)) !== ring) continue; // interior already tried

        const candidate = new THREE.Vector3(
          centre.x + dx * STEP,
          centre.y,
          centre.z + dz * STEP,
        );
        if (!navMesh.isPointOnNavMesh(candidate) || !isClear(candidate)) continue;

        // Face the middle of the room, so a fresh floor doesn't read as a
        // crowd of people staring at walls.
        const toCentre = new THREE.Vector3().subVectors(centre, candidate).normalize();
        const quaternion = new THREE.Quaternion().setFromAxisAngle(
          new THREE.Vector3(0, 1, 0),
          Math.atan2(toCentre.x, toCentre.z),
        );

        poiManager.addPoi({
          id: `idle-spawn-gen-${made}`,
          position: candidate,
          quaternion,
          arrivalState: 'idle',
          occupiedBy: null,
        });
        taken.push(candidate);
        made++;
      }
    }
  }

  return made;
}
