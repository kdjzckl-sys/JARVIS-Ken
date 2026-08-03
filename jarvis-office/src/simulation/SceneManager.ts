import * as THREE from 'three/webgpu';
import {
  getActiveAgentSet,
  getAllAgents,
  getFleetSize,
  agentAtIndex,
  getZoneRoster,
  zoneOfIndex,
} from '../data/agents';
import { CharacterController } from './CharacterController';
import { Engine } from './core/Engine';
import { Stage } from './core/Stage';
import { DriverManager } from './drivers/DriverManager';
import { CharacterManager } from './entities/CharacterManager';
import { InputManager } from './input/InputManager';
import { NavMeshManager } from './pathfinding/NavMeshManager';
import { PoiManager } from './world/PoiManager';
import { WorldManager } from './world/WorldManager';
import { ensureSpawnPoints } from './world/spawnGrid';

import { ZONE_BY_ID, type ZoneId } from '../data/zones';
import { useFleetStore } from '../jarvis/fleetStore';
import type { FleetState } from '../jarvis/types';
import { useUiStore } from '../integration/store/uiStore';
import { AgentBehavior } from '../types';
import { BUBBLE_Y_OFFSET } from './constants';

/**
 * SceneManager — the bridge between JARVIS's runtime state and the floor.
 *
 * DESIGN PRINCIPLE, inherited from upstream and worth keeping: the 3D layer is
 * a *reflex* of state, never a source of it. Nothing here decides that an agent
 * is working; it reads that the agent is working and walks it to a desk. If the
 * feed goes quiet, the floor freezes rather than inventing activity.
 *
 * The rule that follows: every visible behaviour traces back to a file on disk.
 * A character sits at a desk because a process holds its lock. It stands in the
 * boardroom because there is a real question waiting on Kenneth.
 */

/** Where each state puts an agent, and what it does when it gets there. */
type Placement =
  | { kind: 'desk' }
  | { kind: 'zone'; state: 'look_around' } // the agent's own area floor
  | { kind: 'area'; poi: string; state: 'look_around' | 'listen' | 'sad' }
  | { kind: 'spawn'; state: 'happy' | 'idle' }
  | { kind: 'free' }; // hand back to the autonomous driver

/**
 * POI ids come from the GLB as `<type>-<id>`, so the authored areas are
 * `idle-area-hub`, `idle-area-boardroom` and so on. The names without the
 * `idle-` prefix look right but are exact-match lookups that never hit: every
 * dispatched, blocked and stalled agent silently played its arrival animation
 * where it stood instead of walking anywhere.
 */
const BOARDROOM = 'idle-area-boardroom';

const PLACEMENT: Record<FleetState, Placement> = {
  // Live work: sit down at its own desk, in its own area.
  running: { kind: 'desk' },
  // Sent work, hasn't started: waiting on its area's floor.
  dispatched: { kind: 'zone', state: 'look_around' },
  // Waiting on Kenneth: standing in the boardroom, listening. Deliberately the
  // shared commons room and not the home area — everything that needs Kenneth
  // gathers in one place, so one glance says how much is waiting on him.
  blocked: { kind: 'area', poi: BOARDROOM, state: 'listen' },
  // Died holding its lock: in the boardroom, and not happy about it.
  stalled: { kind: 'area', poi: BOARDROOM, state: 'sad' },
  // Just delivered: back to its own desk, pleased with itself.
  done: { kind: 'spawn', state: 'happy' },
  // Nothing to show — the driver takes over and the agent mills about.
  cached: { kind: 'free' },
  skipped: { kind: 'free' },
  error: { kind: 'area', poi: BOARDROOM, state: 'sad' },
  idle: { kind: 'free' },
};

export class SceneManager {
  private engine: Engine;
  private stage: Stage;
  private characterManager: CharacterManager;
  private controller: CharacterController | null = null;
  private navMesh: NavMeshManager;
  private poiManager: PoiManager;
  private worldManager: WorldManager;
  private driverManager: DriverManager | null = null;

  private selectedIndex: number | null = null;
  /** Camera parking spot when an area is focused instead of a character. */
  private focusPoint: THREE.Vector3 | null = null;
  /** Last state we acted on, per character index — the diff key. */
  private lastState = new Map<number, FleetState>();
  private ready = false;

  private unsubs: (() => void)[] = [];
  private isDisposed = false;
  private container: HTMLElement;
  private resizeObserver: ResizeObserver;

  constructor(container: HTMLElement) {
    this.container = container;
    this.engine = new Engine(container);
    this.stage = new Stage(this.engine.renderer.domElement);
    this.characterManager = new CharacterManager(this.stage.scene);
    this.navMesh = new NavMeshManager();
    this.poiManager = new PoiManager();
    this.characterManager.setPoiManager(this.poiManager);
    this.worldManager = new WorldManager(this.stage.scene, this.navMesh, this.poiManager);

    this.resizeObserver = new ResizeObserver(() => this.onResize());
    this.resizeObserver.observe(container);

    this.init();
  }

  private async init() {
    await this.engine.init();
    if (this.isDisposed) return;

    await this.worldManager.load();
    // Must run between the world load (which registers the authored POIs) and
    // the character load (which reads them to place everyone). One agent per
    // spawn marker, or the fleet loads as a pile.
    ensureSpawnPoints(this.poiManager, this.navMesh, getFleetSize());

    await this.characterManager.load();
    if (this.isDisposed) return;

    const activeSet = getActiveAgentSet();
    this.characterManager.setInstanceCount(getFleetSize());
    this.controller = new CharacterController(this.characterManager, this.navMesh, this.poiManager);
    this.driverManager = new DriverManager(this.controller);

    const playerIndex = activeSet.user.index;
    this.driverManager.registerPlayer(playerIndex);
    getAllAgents(activeSet).forEach((agent) => {
      if (agent.index !== playerIndex) this.driverManager!.registerNpc(agent.index, agent);
    });

    new InputManager(
      this.engine.renderer.domElement, this.stage.camera,
      () => this.controller!.getCPUPositions(), () => this.controller!.getCount(),
      (idx) => this.onPick(idx, playerIndex),
      (x, z) => this.driverManager?.getPlayerDriver().onFloorClick(x, z),
      (idx, pos) => useUiStore.getState().setHoveredNpc(idx, pos),
      () => this.poiManager.getAllPois(),
      (id, label, pos) => useUiStore.getState().setHoveredPoi(id, label, pos),
      (id) => this.driverManager?.getPlayerDriver().onPoiClick(id),
      this.worldManager.getOffice() ?? undefined, (p) => this.navMesh.isPointOnNavMesh(p)
    );

    this.engine.renderer.setAnimationLoop(this.animate.bind(this));
    this.ready = true;

    // Catch up on whatever the feed already knows, then follow it.
    this.applyFleet();
    this.unsubs.push(useFleetStore.subscribe(() => this.applyFleet()));
    this.unsubs.push(useUiStore.subscribe((s, prev) => {
      if (s.selectedNpcIndex !== prev.selectedNpcIndex) {
        if (prev.selectedNpcIndex !== null) {
          this.driverManager?.getNpcDriver(prev.selectedNpcIndex)?.setChatting(false);
        }
        this.selectedIndex = s.selectedNpcIndex;
      }
      if (s.focusedZone !== prev.focusedZone) {
        const zone = s.focusedZone ? ZONE_BY_ID[s.focusedZone as ZoneId] : undefined;
        this.focusPoint = zone ? new THREE.Vector3(zone.center.x, 0.8, zone.center.z) : null;
      }
    }));
  }

  private onPick(idx: number | null, playerIndex: number) {
    const next = idx !== null && idx !== playerIndex ? idx : null;
    this.selectedIndex = next;
    useUiStore.getState().setSelectedNpc(next);
  }

  // ── State → floor ────────────────────────────────────────────

  /**
   * Walk every agent whose state changed to where that state belongs.
   *
   * Only transitions move anyone. Re-issuing a walk order on every poll would
   * restart the path each tick and the whole floor would moonwalk in place.
   */
  private applyFleet(): void {
    if (!this.ready || !this.controller) return;
    const { byIndex } = useFleetStore.getState();

    for (const [key, agent] of Object.entries(byIndex)) {
      const index = Number(key);
      if (this.lastState.get(index) === agent.state) continue;
      this.lastState.set(index, agent.state);
      this.place(index, agent.state);
    }
  }

  private place(index: number, state: FleetState): void {
    const controller = this.controller;
    if (!controller) return;
    const placement = PLACEMENT[state] ?? ({ kind: 'free' } as Placement);

    switch (placement.kind) {
      case 'desk': {
        const desk = this.claimDesk(index);
        if (desk) {
          controller.walkToPoi(index, desk);
        } else {
          // Every seat taken — more agents running than the floor has desks.
          // Stand on the home floor rather than evict someone from their chair.
          this.walkToZone(index, 'look_around');
        }
        break;
      }
      case 'zone':
        this.walkToZone(index, placement.state);
        break;
      case 'area':
        this.walkToArea(index, placement.poi, placement.state, index);
        break;
      case 'spawn': {
        controller.poiManager.releaseAll(index);
        const poi =
          this.poiManager.getPoi(`spawn-${index}`) ?? this.poiManager.getPoi(`idle-spawn-${index}`);
        if (poi) {
          controller.moveTo(index, poi.position, placement.state, undefined, undefined, poi.quaternion);
        } else {
          controller.play(index, placement.state);
        }
        break;
      }
      case 'free':
        // Releasing the desk is what lets the driver's next tick pick a new
        // destination; without it the agent stays parked on a claimed POI.
        controller.poiManager.releaseAll(index);
        break;
    }
  }

  /**
   * Claim a work desk.
   *
   * Every agent owns one, built for it by the world builder and keyed to its
   * character index, so "bmw is working" always puts bmw in the same chair in
   * the Auctus wing. The pooled search below is pure insurance for a roster
   * that grew after the floor was built.
   */
  private claimDesk(index: number): string | null {
    const own = this.poiManager.getPoi(`sit_work-${index}`);
    if (own && (own.occupiedBy === null || own.occupiedBy === index)) return own.id;

    const held = this.poiManager.getPoisByPrefix('sit_work').find((p) => p.occupiedBy === index);
    if (held) return held.id;

    const free = this.poiManager.getFreePois('sit_work', index);
    if (free.length === 0) return null;
    // Deterministic pick: the same agent tends to land on the same desk.
    return free[index % free.length].id;
  }

  /** Send an agent to stand on its own area's floor. */
  private walkToZone(index: number, arrival: 'look_around' | 'listen' | 'sad'): void {
    const zone = zoneOfIndex(index);
    if (!zone) {
      this.controller?.play(index, arrival);
      return;
    }
    // Fan out by position WITHIN the area, not by global character index — a
    // zone of three would otherwise scatter its people across three rings.
    const slot = getZoneRoster().get(zone)?.indexOf(index) ?? 0;
    this.walkToArea(index, `area-zone-${zone}`, arrival, Math.max(0, slot));
  }

  private walkToArea(
    index: number,
    poiId: string,
    arrival: 'look_around' | 'listen' | 'sad',
    slot: number,
  ): void {
    const controller = this.controller;
    if (!controller) return;
    const poi = this.poiManager.getPoi(poiId);
    if (!poi) {
      controller.play(index, arrival);
      return;
    }

    controller.poiManager.releaseAll(index);

    // Fan out around the marker so a crowded boardroom doesn't stack bodies.
    const PER_RING = 8;
    const ring = Math.min(Math.floor(slot / PER_RING), 3);
    const angle = ((slot % PER_RING) * (Math.PI * 2)) / PER_RING + ring * 0.4;
    const radius = 0.9 + ring * 0.7;
    const target = poi.position.clone();
    target.x += Math.cos(angle) * radius;
    target.z += Math.sin(angle) * radius;

    // Face the middle of the group.
    const dir = new THREE.Vector3().subVectors(poi.position, target).normalize();
    const facing = new THREE.Quaternion().setFromAxisAngle(
      new THREE.Vector3(0, 1, 0),
      Math.atan2(dir.x, dir.z),
    );

    if (!controller.moveTo(index, target, arrival, undefined, undefined, facing)) {
      // Off-navmesh (a ring pushed through a wall) — play the arrival state
      // where the agent stands instead of dropping the signal entirely.
      controller.play(index, arrival);
    }
  }

  /** Which agent a character index belongs to — used by the inspector. */
  public codenameAt(index: number): string | undefined {
    return agentAtIndex(index);
  }

  public resetScene() {
    if (!this.controller) return;
    const set = getActiveAgentSet();
    this.controller.warpAllToSpawn(set.user.index, getAllAgents(set).map((a) => a.index));
    this.lastState.clear();
    this.stage.setFollowTarget(null);
    this.applyFleet();
  }

  // ── Frame loop ───────────────────────────────────────────────

  private onResize() {
    const w = this.container.clientWidth, h = this.container.clientHeight;
    if (w === 0 || h === 0) return;
    this.stage.onResize(w, h);
    this.engine.onResize(w, h);
  }

  private animate() {
    this.engine.timer.update();
    const delta = this.engine.timer.getDelta();
    this.stage.update();
    this.controller?.update(delta, this.engine.renderer);
    this.controller?.syncFromGPU(this.engine.renderer).then((pos) => {
      if (!pos || !this.controller) return;
      this.controller.updatePaths(pos);
      this.driverManager?.update(pos, delta);
      this.updateTransparency(pos, delta);
    });

    const player = getActiveAgentSet().user.index;
    this.stage.setFollowTarget(
      this.focusPoint ?? this.controller?.getCPUPosition(this.selectedIndex ?? player) ?? null,
    );

    // Project every character to screen space so the DOM name tags can track
    // them. One pass per frame, read by the overlay.
    const { selectedNpcIndex, setSelectedPosition, selectedPosition } = useUiStore.getState();
    const npcScreenPositions: Record<number, { x: number; y: number }> = {};
    const rect = this.container.getBoundingClientRect();
    if (this.controller) {
      for (let i = 0; i < this.controller.getCount(); i++) {
        const p = this.controller.getCPUPosition(i);
        if (!p) continue;
        const s = p.clone();
        s.y += BUBBLE_Y_OFFSET;
        s.project(this.stage.camera);
        npcScreenPositions[i] = {
          x: (s.x * 0.5 + 0.5) * rect.width,
          y: (s.y * -0.5 + 0.5) * rect.height,
        };
      }
      useUiStore.setState({ npcScreenPositions });
    }

    if (selectedNpcIndex !== null && npcScreenPositions[selectedNpcIndex]) {
      const p = npcScreenPositions[selectedNpcIndex];
      if (
        Math.abs(p.x - (selectedPosition?.x ?? 0)) > 0.5 ||
        Math.abs(p.y - (selectedPosition?.y ?? 0)) > 0.5
      ) {
        setSelectedPosition(p);
      }
    } else if (selectedPosition !== null) {
      setSelectedPosition(null);
    }

    this.stage.setChatMode(false, this.controller?.getAgentState(player) === AgentBehavior.GOTO);
    this.engine.render(this.stage.scene, this.stage.camera);
  }

  /** Fade characters that overlap on screen so neither vanishes into the other. */
  private updateTransparency(pos: Float32Array, delta: number) {
    if (!this.controller) return;
    const count = this.controller.getCount(), buffer = this.controller.getAgentStateBuffer();
    if (!buffer) return;
    for (let i = 0; i < count; i++) {
      let overlap = false;
      for (let j = 0; j < count; j++) {
        if (i === j) continue;
        if ((pos[i * 4] - pos[j * 4]) ** 2 + (pos[i * 4 + 2] - pos[j * 4 + 2]) ** 2 < 0.36) {
          overlap = true;
          break;
        }
      }
      const cur = buffer.getAlpha(i), tar = overlap ? 0.4 : 1.0;
      if (Math.abs(cur - tar) > 0.01) {
        buffer.setAlpha(i, THREE.MathUtils.lerp(cur, tar, Math.min(delta * 2.0, 1.0)));
      }
    }
  }

  public dispose() {
    this.isDisposed = true;
    this.resizeObserver.disconnect();
    this.unsubs.forEach((u) => u());
    this.driverManager?.dispose();
    this.engine.dispose();
  }
}
