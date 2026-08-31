import type { NextConfig } from "next";
import { PHASE_DEVELOPMENT_SERVER } from "next/constants";
import CopyPlugin from "copy-webpack-plugin";
import path from "node:path";

/**
 * DEV AND PROD GET SEPARATE BUILD TREES.
 *
 * The bug this exists for: `next dev` and `next build` both default to `.next`,
 * and they overwrite each other. Running `npm run dev` filled `.next` with dev
 * artifacts (no BUILD_ID) and evicted the prod webpack cache; the cockpit
 * launcher then saw BUILD_ID missing on the next boot, concluded no build
 * existed, and burned a full cold `next build` — ~6 minutes of every startup —
 * only for the next dev run to undo it again. Measured 2026-07-30: boot at
 * 10:17:41, serving at 10:24:09, of which 5m52s was the rebuild.
 *
 * One line of config ends the ping-pong: dev writes `.next-dev`, prod keeps
 * `.next`. Each keeps its own warm webpack cache, so dev compiles faster too,
 * and a prod build survives any number of dev sessions.
 *
 * `next start` runs under PHASE_PRODUCTION_SERVER, so it reads `.next` — the
 * same tree `next build` (PHASE_PRODUCTION_BUILD) writes. Do not "simplify"
 * this to a NODE_ENV check: `next build` runs with NODE_ENV=production and
 * `next dev` sets development, but so do other phases, and the phase constant
 * is the value Next itself keys on.
 *
 * JARVIS_DIST_DIR overrides the PROD tree only, and exists for one caller:
 * install/cockpit-launch.ps1, which keeps two prod build slots so it can build
 * a new one while the live cockpit keeps serving the old one (see the slot
 * comment there). Because both `next build` and `next start` read it from the
 * same place, the tree that was built and the tree that is served cannot
 * disagree. Dev is checked FIRST and deliberately ignores it — a stray
 * JARVIS_DIST_DIR in the environment must never redirect `next dev` onto a
 * prod slot and clobber a build the cockpit is serving.
 */
export default function nextConfig(phase: string): NextConfig {
  const distDir =
    phase === PHASE_DEVELOPMENT_SERVER
      ? ".next-dev"
      : process.env.JARVIS_DIST_DIR || ".next";

  return {
    distDir,
    reactStrictMode: true,
    // Pin file-tracing root to the jarvis-ui workspace so Next doesn't latch
    // onto a stray package-lock.json higher up (e.g. C:\Users\<you>\).
    outputFileTracingRoot: path.resolve(__dirname, "../.."),
    webpack(config, { isServer }) {
      // onnxruntime-web (used by @ricky0123/vad-web) dynamically imports its
      // ort-wasm-*.mjs loaders at runtime. Webpack resolves those imports to
      // /_next/static/chunks/, which doesn't contain them — so they 404 and
      // VAD fails to initialize. CopyPlugin lifts them from node_modules into
      // the chunks dir at build/dev time so the dynamic imports resolve.
      // Skip on server-side builds — onnxruntime-web isn't loaded there.
      // The destination tracks distDir: in dev the chunks live under
      // .next-dev, and a hardcoded `.next` would drop them into the prod tree
      // where nothing serves them.
      if (!isServer) {
        config.plugins.push(
          new CopyPlugin({
            patterns: [
              {
                from: path.resolve(
                  __dirname,
                  "../../node_modules/onnxruntime-web/dist",
                ),
                to: path.resolve(__dirname, distDir, "static/chunks"),
                globOptions: { ignore: ["**/*.map", "**/*.d.ts"] },
                filter: (resource) =>
                  /ort-wasm-.*\.(mjs|wasm)$/.test(resource),
              },
            ],
          }),
        );
      }
      return config;
    },
  };
}
