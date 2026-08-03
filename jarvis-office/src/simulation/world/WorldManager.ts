
import { DRACOLoader } from 'three/addons/loaders/DRACOLoader.js';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import * as THREE from 'three/webgpu';
import { getAgentSet } from '../../data/agents';

import { DRACO_LIB_PATH } from '../constants';
import { NavMeshManager } from '../pathfinding/NavMeshManager';
import { PoiManager } from './PoiManager';
import { buildNavMeshGeometry, buildZoneWorld } from './zoneBuilder';

/**
 * Meshes from the authored model that the enlarged floor replaces.
 *
 * `static-floor` is a 10×10 slab with a half-metre knee wall around it. Left
 * visible it would run straight through the middle of the new floor and every
 * agent crossing between the commons and a wing would clip through it, so the
 * generated slab takes over and the authored one (plus its border trim) is
 * hidden. Everything else in the model — counter, sofa, board, plants, desks —
 * stays exactly where it was authored and becomes the commons.
 */
const REPLACED_BY_GENERATED_FLOOR = ['static-floor', 'colored-border'];

export class WorldManager {
  private office: THREE.Group | null = null;

  constructor(
    private scene: THREE.Scene,
    private navMesh: NavMeshManager,
    private poiManager: PoiManager
  ) {}

  public async load(): Promise<void> {
    const loader = new GLTFLoader();
    const dracoLoader = new DRACOLoader();
    dracoLoader.setDecoderPath(DRACO_LIB_PATH);
    loader.setDRACOLoader(dracoLoader);
    const officeGltf = await loader.loadAsync(`${import.meta.env.BASE_URL}models/office.glb`);
    this.office = officeGltf.scene;
    this.scene.add(this.office);

    // Accent colour of the floor itself.
    const themeColor = new THREE.Color(getAgentSet().color);

    this.office.traverse((child) => {
      if (!(child as any).isMesh) return;
      const mesh = child as THREE.Mesh;
      const name = mesh.name.toLowerCase();

      // The authored navmesh is deliberately dropped, not merged. Two separate
      // meshes are two separate pathfinding groups and three-pathfinding cannot
      // route between groups, so the commons would be an island — the generated
      // grid below covers the whole floor including this footprint.
      if (name.includes('navmesh') || REPLACED_BY_GENERATED_FLOOR.includes(name)) {
        mesh.visible = false;
        return;
      }

      mesh.receiveShadow = true;
      mesh.castShadow = true;

      // Apply specific material for WebGPU shadow compatibility as requested
      if (mesh.material) {
        const oldMat = mesh.material as THREE.MeshStandardMaterial;

        // Check if mesh name starts with "colored" to apply thematic color
        const isColoredMesh = name.startsWith('colored');

        mesh.material = new THREE.MeshStandardNodeMaterial({
          color: isColoredMesh ? themeColor : oldMat.color,
          map: oldMat.map,
          roughness: 1,
          metalness: 0.35,
        });
      }
    });

    // Authored POIs first — the zone builder reads every registered POI back
    // out to protect their cells when it cuts the navmesh.
    this.poiManager.loadFromGlb(this.office);

    const world = buildZoneWorld(this.office, this.poiManager, themeColor);
    this.navMesh.loadFromGeometry(buildNavMeshGeometry(world));
  }

  public updateThemeColor(color: string): void {
    if (!this.office) return;

    const themeColor = new THREE.Color(color);

    this.office.traverse((child) => {
      if ((child as any).isMesh) {
        const mesh = child as THREE.Mesh;
        const name = mesh.name.toLowerCase();

        if (name.startsWith('colored') && mesh.material) {
          // Update existing material color if it's a NodeMaterial
          // or replace it if needed. Since we already replaced them in load(),
          // we can just update the color property.
          if ((mesh.material as any).color) {
            (mesh.material as any).color.copy(themeColor);
          }
        }
      }
    });
  }

  public getOffice(): THREE.Group | null {
    return this.office;
  }
}
