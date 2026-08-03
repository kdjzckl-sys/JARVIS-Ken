import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import * as THREE from 'three/webgpu';
import { FLOOR_BOUNDS } from '../../data/zones';
import { SCENE_BACKGROUND_COLOR } from '../constants';

export class Stage {
  public scene: THREE.Scene;
  public camera: THREE.PerspectiveCamera;
  public controls: OrbitControls;

  private followTarget: THREE.Vector3 | null = null;
  private readonly defaultTarget = new THREE.Vector3(0, 0.8, 0);
  /** The opening shot is framed once, from the real canvas size. */
  private hasFramed = false;

  constructor(rendererElement: HTMLElement) {
    this.scene = new THREE.Scene();
    this.scene.background = new THREE.Color(SCENE_BACKGROUND_COLOR);

    this.camera = new THREE.PerspectiveCamera(45, window.innerWidth / window.innerHeight, 0.1, 500);
    // Far enough back to open on the whole floor rather than the commons alone.
    this.camera.position.set(17, 25, 33);

    this.controls = new OrbitControls(this.camera, rendererElement);
    this.controls.enableDamping = true;
    this.controls.dampingFactor = 0.05;
    this.controls.rotateSpeed = 0.8;
    this.controls.enableRotate = true;
    this.controls.enablePan = false;
    this.controls.enableZoom = true;
    this.controls.minPolarAngle = Math.PI / 4.5;
    this.controls.maxPolarAngle = Math.PI / 2.4;
    this.controls.minDistance = 3;
    // Upstream capped this at 10 for a five-agent team in a 10×10 m room. The
    // floor is now 36×37.5 m with six working areas — this is the distance at
    // which all of it is in frame.
    this.controls.maxDistance = 62;
    this.controls.target.set(0, 0.8, 0);

    this.controls.addEventListener('start', () => {
      rendererElement.style.cursor = 'grabbing';
    });
    this.controls.addEventListener('end', () => {
      rendererElement.style.cursor = 'auto';
    });

    this.setupLights();
    // Environment is initialized with a default, but updated via updateDimensions immediately in SceneManager
  }

  private setupLights() {
    // Keep ambient low so directional shadows have visible contrast
    const ambientLight = new THREE.AmbientLight(0xffffff, 1 * Math.PI);
    this.scene.add(ambientLight);

    const dirLight = new THREE.DirectionalLight(0xffffff, 0.5 * Math.PI);
    dirLight.position.set(24, 40, 24);
    dirLight.castShadow = true;
    dirLight.shadow.camera.near = 0.1;
    dirLight.shadow.camera.far = 160;
    // The orthographic shadow frustum has to cover the whole generated floor.
    // Left at ±10 it clipped four of the six areas: their desks cast no shadow
    // at all, which reads as furniture hovering off the ground.
    dirLight.shadow.camera.top = 30;
    dirLight.shadow.camera.bottom = -30;
    dirLight.shadow.camera.right = 30;
    dirLight.shadow.camera.left = -30;
    // Doubled with the frustum: same texels per metre as the small room had.
    dirLight.shadow.mapSize.set(4096, 4096);
    dirLight.shadow.bias = -0.0001;
    dirLight.shadow.radius = 2;
    dirLight.shadow.autoUpdate = true;
    this.scene.add(dirLight);
  }

  public onResize(width: number, height: number) {
    this.camera.aspect = width / height;
    this.camera.updateProjectionMatrix();

    // The constructor guesses the aspect from the window; the canvas is a panel
    // inside it, with the rail beside it and the bus log under it. A fixed
    // opening position that framed the floor in one window left a whole wing
    // off the bottom edge in a shorter one — so frame it from the size that
    // actually exists, once, and then leave the camera to the user.
    if (!this.hasFramed && width > 0 && height > 0) {
      this.hasFramed = true;
      this.frameFloor();
    }
  }

  /**
   * Dolly back along the current view direction until the whole floor fits.
   *
   * Moving along the view axis leaves each corner's x and y in camera space
   * untouched and only pushes its depth away, so the distance each corner needs
   * has a closed form and the largest of them is the answer — no search, and no
   * bounding-sphere fudge that would over-pull on a floor seen at an angle.
   */
  private frameFloor(): void {
    this.camera.updateMatrixWorld();
    this.camera.matrixWorldInverse.copy(this.camera.matrixWorld).invert();

    const tanY = Math.tan((this.camera.fov * Math.PI) / 360);
    const tanX = tanY * this.camera.aspect;

    let needed = 0;
    for (const x of [FLOOR_BOUNDS.minX, FLOOR_BOUNDS.maxX]) {
      for (const z of [FLOOR_BOUNDS.minZ, FLOOR_BOUNDS.maxZ]) {
        // Head height, not floor level — otherwise the people at the far edge
        // are the thing that gets cropped.
        for (const y of [0, 1.8]) {
          const p = new THREE.Vector3(x, y, z).applyMatrix4(this.camera.matrixWorldInverse);
          needed = Math.max(needed, Math.abs(p.x) / tanX + p.z, Math.abs(p.y) / tanY + p.z);
        }
      }
    }
    if (needed <= 0) return;

    const direction = this.camera.position.clone().sub(this.controls.target);
    const distance = THREE.MathUtils.clamp(
      direction.length() + needed,
      this.controls.minDistance,
      this.controls.maxDistance,
    );
    this.camera.position
      .copy(this.controls.target)
      .addScaledVector(direction.normalize(), distance);
    this.controls.update();
  }

  /** Call every frame with the character's world position to follow, or null to return to origin. */
  public setFollowTarget(pos: THREE.Vector3 | null) {
    this.followTarget = pos ? pos.clone() : null;
  }

  public update() {
    const lerpTarget = this.followTarget
      ? new THREE.Vector3(this.followTarget.x, 0.8, this.followTarget.z)
      : this.defaultTarget;
    this.controls.target.lerp(lerpTarget, 0.06);
    this.controls.update();
  }

  /**
   * Drive camera behavior based on chat state.
   * Call every frame from the animation loop.
   *
   * @param isChatting  True while a conversation is active.
   * @param playerMoving True while player is walking toward the NPC (GOTO state).
   */
  public setChatMode(isChatting: boolean, playerMoving: boolean): void {
    if (!this.controls) return;

    if (isChatting) {
      if (playerMoving) {
        // Lock controls and zoom in while walking
        this.controls.enabled = false;
        this.controls.minDistance = THREE.MathUtils.lerp(this.controls.minDistance, 4, 0.05);
        this.controls.maxDistance = THREE.MathUtils.lerp(this.controls.maxDistance, 6, 0.05);
      } else {
        // Arrived — re-enable controls, stay slightly zoomed
        this.controls.enabled = true;
        this.controls.minDistance = THREE.MathUtils.lerp(this.controls.minDistance, 3, 0.05);
        this.controls.maxDistance = THREE.MathUtils.lerp(this.controls.maxDistance, 10, 0.05);
      }
    } else {
      // Free roam
      this.controls.enabled = true;
      this.controls.minDistance = THREE.MathUtils.lerp(this.controls.minDistance, 3, 0.05);
      this.controls.maxDistance = THREE.MathUtils.lerp(this.controls.maxDistance, 62, 0.05);
    }
  }
}
