/**
 * Data layer for the Rate Exposure Diagnostic (`os/auctus/rates`).
 *
 * Shells out to `diagnostic.py --json` rather than porting the exposure math or
 * the differential gate to TypeScript. Same reason lib/fed.ts does: one
 * implementation, so the dashboard and the client deliverable can never
 * disagree about what a client is exposed to -- or about what we are allowed to
 * claim.
 *
 * SERVER ONLY. This imports node:path and @/lib/vault. Anything a client
 * component needs lives in lib/ratesView.ts. (A server-only module reaching a
 * client component through a shared import is what broke `next build` on
 * 2026-09-17 and sat undetected for an hour behind a green tsc.)
 *
 * Class C compute, Class A data: balances and lender names stay on the box.
 */
import path from "node:path";
import { promisify } from "node:util";
import { getVaultPath } from "@/lib/vault";
import type { Diagnostic } from "@/lib/ratesView";

export const RATES_DIR = "os/auctus/rates";

export async function getDiagnostic(client?: string): Promise<Diagnostic> {
  const { execFile } = await import("child_process");
  const execFileAsync = promisify(execFile);
  const repo = getVaultPath();

  // Only a demo flag or a slug-safe client id ever reaches argv, and execFile
  // takes an array so nothing is interpolated into a shell.
  const args = [path.join(repo, RATES_DIR, "diagnostic.py"), "--json"];
  if (client && /^[a-z0-9][a-z0-9-]{0,63}$/.test(client)) {
    args.push("--client", client);
  } else {
    args.push("--demo");
  }

  const { stdout } = await execFileAsync("python", args, {
    cwd: repo,
    timeout: 120_000,
    windowsHide: true,
    maxBuffer: 8 * 1024 * 1024,
  });
  return JSON.parse(stdout) as Diagnostic;
}
