/**
 * Back-compat shim. The composition is now `Reel` (a template dispatcher);
 * this re-export keeps the old import path alive. New code should import
 * `Reel` from "./Reel".
 */
export { Reel as PointsReel } from "./Reel";
