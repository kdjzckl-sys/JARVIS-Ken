import fs from "node:fs";
import path from "node:path";

// PGlite keeps one process per data directory. Two processes on the same directory (say
// `next dev` and `npm run worker:once`) would corrupt it, so the opener takes a pid lockfile.

const held = new Set<string>();

function alive(pid: number): boolean {
  try {
    process.kill(pid, 0);
    return true;
  } catch (err) {
    return (err as NodeJS.ErrnoException).code === "EPERM";
  }
}

export function acquireDataDirLock(dataDir: string): void {
  const lockPath = path.resolve(`${dataDir}.lock`);
  if (held.has(lockPath)) return;
  fs.mkdirSync(path.dirname(lockPath), { recursive: true });
  for (let attempt = 0; attempt < 2; attempt++) {
    try {
      const fd = fs.openSync(lockPath, "wx");
      fs.writeSync(fd, String(process.pid));
      fs.closeSync(fd);
      held.add(lockPath);
      process.once("exit", () => {
        try {
          if (fs.readFileSync(lockPath, "utf8") === String(process.pid)) fs.unlinkSync(lockPath);
        } catch {
          /* already gone */
        }
      });
      return;
    } catch (err) {
      if ((err as NodeJS.ErrnoException).code !== "EEXIST") throw err;
      const owner = Number.parseInt(fs.readFileSync(lockPath, "utf8"), 10);
      if (Number.isFinite(owner) && owner !== process.pid && alive(owner)) {
        throw new Error(
          `PGlite data dir ${dataDir} is in use by pid ${owner}. Stop that process (is \`next dev\` running?) and retry.`,
        );
      }
      fs.unlinkSync(lockPath); // stale lock from a dead process
    }
  }
  throw new Error(`could not lock PGlite data dir ${dataDir}`);
}
