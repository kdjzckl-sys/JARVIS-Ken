/**
 * NOT IN USE - DO NOT WIRE THIS UP. Kept only as a reference.
 *
 * The cockpit is supervised by the JarvisCockpit scheduled task ->
 * install/cockpit-launch.ps1 (source fingerprint, port reclaim, build lock,
 * liveness probe), with bin/jarvis-watchdog.ps1 re-probing /api/status every
 * 5 minutes. Starting PM2 alongside that gives the box TWO supervisors for one
 * port: each would see the other's server as a stale listener to kill, and they
 * would trade restarts indefinitely. PM2 also needs its own daemon kept alive,
 * which is the problem the scheduled task already solves.
 *
 * If you ever do migrate to PM2, retire the JarvisCockpit task in the same
 * change - never run both.
 *
 * PM2 config for local production-style runs of JARVIS UI.
 *
 * Usage:
 *   npm install -g pm2
 *   pm2 start ecosystem.config.js
 *   pm2 logs jarvis-events     # event bus stdout
 *   pm2 logs jarvis-web        # next stdout
 *   pm2 save                   # persist across reboots
 *   pm2 startup                # one-time: register pm2 with windows task scheduler
 *
 * Stop everything: pm2 stop ecosystem.config.js
 * Tear down:      pm2 delete ecosystem.config.js
 */
module.exports = {
  apps: [
    {
      name: "jarvis-events",
      cwd: "./apps/events",
      script: "node",
      args: "--import tsx/esm server.ts",
      env: {
        PORT: "8300",
      },
      max_restarts: 5,
      restart_delay: 1000,
    },
    {
      name: "jarvis-web",
      cwd: "./apps/web",
      script: "npm",
      args: "run start",
      env: {
        NODE_ENV: "production",
        PORT: "3001",
      },
      max_restarts: 5,
      restart_delay: 1000,
    },
  ],
};
