/**
 * GET /api/dial/stats — the dial learning layer.
 *
 * Delegates to `bin/dial/learn.py` rather than reimplementing the maths in TS.
 * One implementation, one definition of "connect", one set of priors: a second
 * copy in TypeScript would drift from the Python within a week and the two would
 * quietly disagree about what a good calling hour is.
 *
 * Class C — the script runs no model and holds no key, so this route is free and
 * safe to poll. Read-only, therefore unguarded like the other board reads.
 */
import path from "node:path";
import { getVaultPath } from "@/lib/vault";

export const dynamic = "force-dynamic";

export async function GET() {
  const { execFile } = await import("child_process");
  const { promisify } = await import("util");
  const execFileAsync = promisify(execFile);

  const repo = getVaultPath();
  const script = path.join(repo, "bin/dial/learn.py");

  try {
    const { stdout } = await execFileAsync(
      "python",
      [script, "--json"],
      { cwd: repo, timeout: 15_000, maxBuffer: 4 * 1024 * 1024 },
    );
    return Response.json({ ok: true, stats: JSON.parse(stdout) });
  } catch (err) {
    // The console must still dial if the learning layer is unavailable —
    // coaching is an enhancement, not a dependency. Fail soft, say why.
    return Response.json(
      { ok: false, error: `learning layer unavailable: ${(err as Error).message}` },
      { status: 200 },
    );
  }
}
