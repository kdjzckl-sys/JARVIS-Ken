import { spawn } from "child_process";
import path from "path";
import { getVaultPath } from "./vault";
import { instructsEmail, splitSegments } from "./noteActions.mjs";

/**
 * Kenneth 2026-11-12: "when it says email them, her, him ... figure out which is the best and draft an
 * email" / "it should automatically draft it when the note saves".
 *
 * A pipeline save whose note says to email the lead fires os/auctus/outbound/email-them/run.ps1 for
 * that one lead in the background. The script picks the best address (one given on the call, then the
 * decision-maker's own, never a firstname@ template), writes the draft, and saves it to SHU Outlook
 * Drafts. It never sends. It keeps a ledger, so re-saving the same note drafts nothing new.
 *
 * Spawn shape follows /api/goals/[slug]/run (argument array, shell:false, validated id) minus
 * `detached`, see below. The id is the only value that crosses into the process, and it must be a
 * kebab slug.
 */

// ONE pattern: lib/noteActions.mjs EMAIL_INSTR_SOURCE, which noteActions.test.mjs pins to INSTR in
// os/auctus/outbound/email-them/build.py. Widened 2026-11-16 ("send an email", "Send email to x@y").

const SAFE_ID = /^[a-z0-9][a-z0-9-]{0,120}$/;

export function wantsEmailDraft(notes: string | undefined | null): boolean {
  return splitSegments(notes).some(instructsEmail);
}

/** Fire-and-forget. Returns whether a run was started; the result lands in runtime/email-them.log. */
export function startEmailDraft(id: string): boolean {
  if (!SAFE_ID.test(id)) return false;
  const repo = getVaultPath();
  const runner = path.join(repo, "os", "auctus", "outbound", "email-them", "run.ps1");
  try {
    // NOT detached. On Windows `detached` means "give the child its own new console", and a server
    // started from a sandboxed session can't create one: measured 2026-11-12, a detached powershell.exe
    // exited 0 without running even a one-line -Command, while this same spawn without `detached` ran
    // the script. A Windows child outlives its parent either way, so detached bought nothing here.
    const child = spawn(
      "powershell.exe",
      ["-NoProfile", "-ExecutionPolicy", "Bypass", "-File", runner, "-Id", id],
      { cwd: repo, stdio: "ignore", windowsHide: true, shell: false },
    );
    child.on("error", () => {}); // a failed launch must never fail the save
    child.unref();
    return true;
  } catch {
    return false;
  }
}
