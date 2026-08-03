import * as THREE from 'three/webgpu';
import { AgentNode, getZoneRoster, zoneOfIndex } from '../../data/agents';
import type { ZoneId } from '../../data/zones';
import { isBusy } from '../../jarvis/fleetStore';
import { IAgentDriver } from '../../types';
import { CharacterController } from '../CharacterController';


/**
 * NpcAgentDriver — drives a single NPC autonomously.
 *
 * Each NPC in the scene has its own instance of this class.
 * The update() method is the entry point for all NPC autonomous behavior.
 *
 * It respects the global Core phase and individual task status to determine behavior.
 */
export class NpcAgentDriver implements IAgentDriver {
  public readonly agentIndex: number;
  private behaviorTimer: number = Math.random() * 5 + 2; // Initial wait before moving
  private wasBusy: boolean = false;

  /**
   * External state injected by the pilar 'Integration' or 'Simulation' loop.
   * This removes the direct dependency on useUiStore (Interface).
   */
  private isChattingWithMe: boolean = false;

  /** The working area this agent belongs to, and its slot within it. */
  private readonly homeZone: ZoneId | undefined;
  private readonly zoneSlot: number;

  constructor(
    agentIndex: number,
    protected readonly controller: CharacterController,
    protected readonly data: AgentNode,
  ) {
    this.agentIndex = agentIndex;
    this.homeZone = zoneOfIndex(agentIndex);
    const roster = this.homeZone ? getZoneRoster().get(this.homeZone) : undefined;
    this.zoneSlot = Math.max(0, roster?.indexOf(agentIndex) ?? 0);
  }

  /** Sets whether the agent is currently engaged in a chat, suspending autonomy. */
  public setChatting(isChatting: boolean): void {
    this.isChattingWithMe = isChatting;
  }

  // ── IAgentDriver ─────────────────────────────────────────────

  public update(positions: Float32Array, delta: number): void {
    const currentState = this.controller.getState(this.agentIndex);

    // While the inspector is open on this agent, hold still to be looked at.
    if (this.isChattingWithMe) {
      return;
    }

    // An agent holding real work is not free to wander. The SceneManager owns
    // where it goes (desk, boardroom); the driver only fills the silence when
    // JARVIS has nothing for it.
    const busyNow = isBusy(this.agentIndex);

    // Work just ended — cut the idle timer so it gets up immediately instead of
    // sitting at a desk it no longer has a reason to occupy.
    if (this.wasBusy && !busyNow) {
      this.behaviorTimer = 0;
    }
    this.wasBusy = busyNow;

    if (busyNow) return;

    // 2. AUTONOMOUS BEHAVIOR: Only decide new actions if we are currently resting in a stable state
    if (currentState === 'idle' || currentState === 'sit_idle' || currentState === 'look_around') {
      this.behaviorTimer -= delta;

      if (this.behaviorTimer <= 0) {
        this._decideNextAction(positions, currentState);
      }
    }
  }

  /**
   * What an agent with no work does with itself.
   *
   * Zoning only holds if idle behaviour respects it. Upstream let every agent
   * wander to any `area-` marker and sit in any free lounge chair, which for a
   * five-agent team was charm and for thirty-three is a slow drift of the whole
   * fleet into the commons — the areas would empty out within a minute of the
   * floor going quiet. So the default is to mill about the home area, and a
   * trip to the commons is a rare, explicit break.
   */
  private _decideNextAction(positions: Float32Array, currentState: string): void {
    const rand = Math.random();
    const isSeated = currentState === 'sit_idle';

    // 1. Behavior when SEATED
    if (isSeated) {
      // 10% chance to just stay seated and play an expression
      if (rand < 0.1) {
        const expressions: ('sit_idle')[] = ['sit_idle'];
        const randomAnim = expressions[Math.floor(Math.random() * expressions.length)];
        this.controller.play(this.agentIndex, randomAnim);
        this.behaviorTimer = Math.random() * 15 + 15;
        return;
      }

      // 90% chance to stand up: fall through to movement logic below,
      // but only to move/wander, not to sit again immediately.
    }

    // Capture current position
    const currentPos = new THREE.Vector3(
      positions[this.agentIndex * 4],
      positions[this.agentIndex * 4 + 1],
      positions[this.agentIndex * 4 + 2]
    );

    // 2. Behavior when STANDING (or if decided to get up)

    // A. Take a break in the commons. The Chairman never sits idle — it paces,
    // which is about right for the executive layer.
    const isLead = this.agentIndex === 1;
    if (!isSeated && rand < 0.15 && !isLead) {
      const lounge = this.controller.poiManager.getFreePois('sit_idle', this.agentIndex);
      if (lounge.length > 0) {
        const poi = lounge[Math.floor(Math.random() * lounge.length)];
        this.controller.walkToPoi(this.agentIndex, poi.id, undefined, currentPos);
        this.behaviorTimer = Math.random() * 20 + 20;
        return;
      }
    }

    // B. Mill about the home area — either back to its own spot at its desk, or
    // out onto the area's floor.
    if (rand < 0.75 && this._wanderHome(currentPos)) return;

    // C. Fallback: play a short reaction animation (only if standing)
    if (!isSeated) {
      const expressions: ('look_around' | 'wave' | 'happy')[] = ['look_around', 'wave', 'happy'];
      const randomAnim = expressions[Math.floor(Math.random() * expressions.length)];
      this.controller.play(this.agentIndex, randomAnim);
      this.behaviorTimer = Math.random() * 5 + 5;
    } else {
      // If we were seated and decided to get up (10%) but found no place to go, stay seated.
      this.behaviorTimer = 5;
    }
  }

  /** Walk somewhere inside the home area. Returns false if it couldn't. */
  private _wanderHome(currentPos: THREE.Vector3): boolean {
    const poiManager = this.controller.poiManager;

    // Half the time, just go stand at its own desk.
    if (Math.random() < 0.5) {
      const home = poiManager.getPoi(`spawn-${this.agentIndex}`);
      if (home) {
        const moved = this.controller.moveTo(
          this.agentIndex, home.position, 'idle', undefined, currentPos, home.quaternion,
        );
        if (moved) {
          poiManager.releaseAll(this.agentIndex);
          this.behaviorTimer = Math.random() * 10 + 12;
          return true;
        }
      }
    }

    const hub = this.homeZone ? poiManager.getPoi(`area-zone-${this.homeZone}`) : undefined;
    if (!hub) return false;

    // Spread out in concentric rings around the marker, keyed to the agent's
    // slot in its own area — a three-agent area shouldn't scatter its people
    // across three rings because their global character indices are far apart.
    const PER_RING = 8;
    const ring = Math.min(Math.floor(this.zoneSlot / PER_RING), 3);
    const angle = ((this.zoneSlot % PER_RING) * (Math.PI * 2)) / PER_RING + ring * 0.4;
    const radius = 1 + ring * 0.7;
    const target = hub.position.clone();
    target.x += Math.cos(angle) * radius;
    target.z += Math.sin(angle) * radius;

    // Face the middle of the group.
    const direction = new THREE.Vector3().subVectors(hub.position, target).normalize();
    const facing = new THREE.Quaternion().setFromAxisAngle(
      new THREE.Vector3(0, 1, 0),
      Math.atan2(direction.x, direction.z),
    );

    if (!this.controller.moveTo(this.agentIndex, target, 'look_around', undefined, currentPos, facing)) {
      return false;
    }
    poiManager.releaseAll(this.agentIndex);
    this.behaviorTimer = Math.random() * 5 + 10;
    return true;
  }

  public dispose(): void { }
}
