import { NextResponse } from "next/server";
import { spawn } from "child_process";
import { promises as fs } from "fs";
import path from "path";
import { getVaultPath } from "@/lib/vault";
import { isValidSlug } from "@/lib/goalsWrite";
import { requireCockpitRequest } from "@/lib/cockpitGuard";

export const dynamic = "force-dynamic";

/**
 * Run one goal's loop NOW, instead of waiting for the nightly 02:00 goal-runner.
 * Fires `goal-runner.ps1 -Live -Only <slug>` detached and returns immediately —
 * the loop runs in the background and its progress shows up on the board as the
 * owner agent checks boxes / the gate turns green.
 *
 * SECURITY — this is the one route that starts a process, so the input funnels
 * hard:
 *   - `slug` must pass `isValidSlug` (kebab token only) AND correspond to a real
 *     `goals/<slug>.md` — no arbitrary value reaches the runner.
 *   - the runner is invoked via `spawn` with an ARGUMENT ARRAY and `shell:false`,
 *     so the slug is a literal argv entry, never interpolated into a command
 *     string — command injection is structurally impossible here.
 *   - guarded by `requireCockpitRequest` like every other mutating route.
 * [Hand to Ultron before this ships — process-spawn surface.]
 */
export async function POST(req: Request, { params }: { params: Promise<{ slug: string }> }) {
  const blocked = requireCockpitRequest(req);
  if (blocked) return blocked;

  const { slug } = await params;
  if (!isValidSlug(slug)) {
    return NextResponse.json({ ok: false, error: "invalid slug" }, { status: 400 });
  }

  const repo = getVaultPath();
  // The goal must actually exist as an active goal file before we run it.
  const goalFile = path.join(repo, "goals", `${slug}.md`);
  try {
    await fs.access(goalFile);
  } catch {
    return NextResponse.json({ ok: false, error: `goal "${slug}" not found` }, { status: 404 });
  }

  // Per-slug spawn debounce — every run-now fires a fresh detached runner that
  // drives a PAID `claude -p` loop, and nothing downstream dedupes them, so N
  // clicks = N concurrent runners on one goal (N× spend + racing writes). A
  // short-TTL lockfile caps it to one spawn per goal per window; a real re-run
  // after the window still works. [Ultron audit 2026-07-11 P2-2]
  const LOCK_TTL_MS = 30 * 60 * 1000;
  const lockDir = path.join(repo, "runtime", "goal-locks");
  const lockFile = path.join(lockDir, `${slug}.lock`);
  try {
    const st = await fs.stat(lockFile);
    if (Date.now() - st.mtimeMs < LOCK_TTL_MS) {
      return NextResponse.json(
        { ok: false, error: "that loop was started recently — it's already running" },
        { status: 409 },
      );
    }
  } catch {
    /* no lock yet — first run */
  }
  try {
    await fs.mkdir(lockDir, { recursive: true });
    await fs.writeFile(lockFile, String(Date.now()), "utf8");
  } catch {
    /* lock is best-effort; never block a run because the lock write failed */
  }

  const runner = path.join(repo, "bin", "loops", "goal-runner.ps1");
  try {
    const child = spawn(
      "powershell.exe",
      [
        "-NoProfile",
        "-ExecutionPolicy",
        "Bypass",
        "-File",
        runner,
        "-Live",
        "-Only",
        slug, // literal argv entry — validated kebab token, never a shell string
      ],
      // NOT detached. On Windows `detached` = DETACHED_PROCESS (no console), and when the cockpit was
      // started from a Claude session a console child launched that way never runs: powershell exits 0
      // having done nothing, cmd exits 1 (measured 2026-11-12 by JARVIS and ANVIL; a detached node
      // child is fine). So "run now" was a silent no-op. A plain child still outlives this request
      // and a server restart: Stop-Process kills one pid, never the tree.
      { cwd: repo, stdio: "ignore", windowsHide: true, shell: false },
    );
    child.unref(); // let it outlive this request
  } catch (e) {
    return NextResponse.json(
      { ok: false, error: e instanceof Error ? e.message : "failed to start runner" },
      { status: 500 },
    );
  }

  return NextResponse.json({ ok: true, slug, started: true });
}
