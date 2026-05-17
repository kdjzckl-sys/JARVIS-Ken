import "server-only";
import fs from "node:fs/promises";
import path from "node:path";

/**
 * Append-only write to a vault file. Never overwrites.
 *   - Creates the file if missing.
 *   - Retries a few times on EBUSY/EPERM/ENOENT race conditions while
 *     Syncthing or another process holds a transient lock.
 *   - Caller is responsible for formatting the entry (timestamp prefix etc).
 *
 * Returns the absolute filepath that was written to.
 */
export async function appendToVaultFile(
  filepath: string,
  entry: string,
  { maxAttempts = 5, retryMs = 200 } = {},
): Promise<{ filepath: string; bytes: number }> {
  let lastErr: unknown = null;
  for (let attempt = 0; attempt < maxAttempts; attempt++) {
    try {
      await fs.mkdir(path.dirname(filepath), { recursive: true });
      // ensure trailing newline before appending; appending to a file that
      // ends mid-line silently joins entries.
      const tail = entry.startsWith("\n") ? entry : "\n" + entry;
      await fs.appendFile(filepath, tail, "utf8");
      return { filepath, bytes: Buffer.byteLength(tail, "utf8") };
    } catch (err) {
      lastErr = err;
      const code = (err as NodeJS.ErrnoException).code;
      if (!retryable(code)) throw err;
      await wait(retryMs * (attempt + 1));
    }
  }
  throw lastErr ?? new Error("Append failed after retries.");
}

function retryable(code: string | undefined): boolean {
  return (
    code === "EBUSY" ||
    code === "EPERM" ||
    code === "ENOENT" ||
    code === "EAGAIN"
  );
}

function wait(ms: number): Promise<void> {
  return new Promise((r) => setTimeout(r, ms));
}
