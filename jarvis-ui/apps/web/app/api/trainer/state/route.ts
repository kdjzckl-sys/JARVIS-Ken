/**
 * GET /api/trainer/state — the sales-trainer learning layer + the persona deck.
 *
 * Delegates to `bin/trainer/learn.py --json` rather than reimplementing the
 * maths in TS, for the same reason /api/dial/stats does: one implementation, one
 * set of priors, one definition of "connected". A second copy in TypeScript
 * drifts from the Python inside a week and then the cockpit and the CLI quietly
 * disagree about what Kenneth is bad at.
 *
 * The persona deck is read straight off disk — it is a static artifact built by
 * `bin/trainer/personas.py`, and re-deriving it per request would make the
 * persona a rep ran against unreproducible.
 *
 * Class C — no model, no key, no cost. Read-only, so unguarded like the other
 * board reads.
 */
import fs from "node:fs/promises";
import path from "node:path";
import { getVaultPath } from "@/lib/vault";

export const dynamic = "force-dynamic";

async function readJsonFile<T>(repo: string, rel: string): Promise<T | null> {
  try {
    return JSON.parse(await fs.readFile(path.join(repo, rel), "utf8")) as T;
  } catch {
    // A missing artifact is a real state ("never built"), not an error the
    // caller has to handle. The UI renders the gap rather than a crash.
    return null;
  }
}

export async function GET() {
  const { execFile } = await import("child_process");
  const { promisify } = await import("util");
  const execFileAsync = promisify(execFile);

  const repo = getVaultPath();

  const [learn, personas, plan] = await Promise.all([
    execFileAsync("python", [path.join(repo, "bin/trainer/learn.py"), "--json"], {
      cwd: repo,
      timeout: 15_000,
      maxBuffer: 4 * 1024 * 1024,
    })
      .then((r) => {
        try {
          return JSON.parse(r.stdout) as Record<string, unknown>;
        } catch {
          return null;
        }
      })
      .catch(() => null),
    readJsonFile<{ personas: unknown[]; class?: string; class_reason?: string }>(
      repo,
      "areas/sales-trainer/library/personas.json",
    ),
    readJsonFile<Record<string, unknown>>(repo, "areas/sales-trainer/plan.json"),
  ]);

  if (!learn) {
    return Response.json(
      {
        ok: false,
        error:
          "learning layer did not run — check `python bin/trainer/learn.py` from the repo root.",
      },
      { status: 503 },
    );
  }

  return Response.json(
    {
      ok: true,
      learn,
      personas: personas?.personas ?? [],
      personaClass: personas?.class ?? null,
      plan,
    },
    { headers: { "cache-control": "no-store" } },
  );
}
