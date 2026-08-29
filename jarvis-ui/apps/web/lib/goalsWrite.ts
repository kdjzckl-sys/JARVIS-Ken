import { promises as fs } from "fs";
import path from "path";
import { getVaultPath } from "./vault";
import { getFleetCodenames } from "./fleet";
import { etToday } from "./day.mjs";

/**
 * Write side of the repo-root `goals/` layer — the create / assign / status /
 * remove operations the cockpit (and voice) drive. The READ side and the parse
 * contract live in `lib/goals.ts`; the *authoritative* reader is the PowerShell
 * harness (`bin/loops/lib/goals-lib.ps1`), which the nightly goal-runner and the
 * reaper share. So everything here writes the exact plain-text shape that harness
 * expects (documented in `goals/README.md`):
 *
 *   # Goal: <one line outcome>
 *   owner: <agent codename>
 *   verify: <agent codename>        (optional)
 *   gate: checklist                 OR   gate: cmd `<command>` exits 0
 *   status: active | paused | blocked | done
 *   review: once | weekly
 *   <blank line + prose>
 *   - [ ] objective
 *
 * Frontmatter is NOT fenced YAML — it's line-oriented `key: value` lines mixed
 * into the markdown. We edit it line-by-line to match `goals-lib.ps1`'s regexes
 * (`(?m)^key:\s*(.+)$`); a divergent writer would make the runner disagree with
 * the board about "done". Writes are atomic (temp + rename-with-retry) because
 * `goals/` is under concurrent access — the board polls every 4s and the runner
 * writes these files at night.
 */

export type GoalGate = { mode: "checklist" } | { mode: "cmd"; command: string };
export type NewGoal = {
  title: string;
  owner: string;
  verify?: string;
  gate?: GoalGate;
  checklist?: string[];
  review?: "once" | "weekly";
};

const GOALS_DIR = "goals";
const DONE_DIR = "goals/done";
const VALID_STATUS = new Set(["active", "paused", "blocked", "done"]);

export class GoalWriteError extends Error {}

/** ET, not UTC: a goal touched at 21:00 ET was being stamped tomorrow. */
function today(): string {
  return etToday();
}

/**
 * Collapse any CR/LF (and runs of whitespace) to a single space. Goal files are
 * hand-serialized LINE-oriented frontmatter, not YAML/JSON — so an interpolated
 * value containing a newline would write extra frontmatter lines. Left unchecked,
 * a `title` like "x\nowner: not-a-real-agent" injects an `owner:` line that
 * shadows the fleet-validated one (the runner reads the first `owner:` match),
 * defeating the owner allowlist. Every single-line value we interpolate into the
 * file (title, checklist items, gate command) MUST pass through this.
 * [Ultron audit 2026-07-11 P2-1]
 */
function oneLine(s: string): string {
  return (s || "").replace(/\s+/g, " ").trim();
}

/** kebab-case a title into a filesystem-safe slug. */
export function slugify(title: string): string {
  return title
    .toLowerCase()
    .replace(/[^a-z0-9\s-]/g, "")
    .replace(/\s+/g, "-")
    .replace(/-+/g, "-")
    .replace(/^-|-$/g, "")
    .slice(0, 60);
}

/** A slug is a bare kebab token — the only thing we ever interpolate into a path
 * or a spawned command, so it is validated hard everywhere it enters. */
export function isValidSlug(slug: string): boolean {
  return /^[a-z0-9][a-z0-9-]*$/.test(slug) && slug.length <= 60 && !slug.includes("..");
}

function goalPath(slug: string): string {
  return path.join(getVaultPath(), GOALS_DIR, `${slug}.md`);
}

// ── atomic write (mirrors deals.ts writeDeals: temp + rename, Windows retry) ──
const RENAME_RETRY_CODES = new Set(["EPERM", "EACCES", "EBUSY", "EEXIST", "ENOTEMPTY"]);
let writeSeq = 0;

async function renameWithRetry(tmp: string, target: string): Promise<void> {
  let lastErr: unknown;
  for (let attempt = 0; attempt < 10; attempt++) {
    try {
      await fs.rename(tmp, target);
      return;
    } catch (e) {
      const code = (e as NodeJS.ErrnoException).code || "";
      if (!RENAME_RETRY_CODES.has(code)) throw e;
      lastErr = e;
      await new Promise((r) => setTimeout(r, 20 * (attempt + 1)));
    }
  }
  throw lastErr;
}

async function atomicWrite(target: string, body: string): Promise<void> {
  const tmp = `${target}.tmp-${process.pid}-${writeSeq++}`;
  await fs.writeFile(tmp, body, "utf8");
  try {
    await renameWithRetry(tmp, target);
  } catch (e) {
    await fs.unlink(tmp).catch(() => {});
    throw e;
  }
}

// ── frontmatter line editing ────────────────────────────────────────────────

/** Read a goal file (BOM-stripped), or throw a GoalWriteError if it's missing. */
async function readGoalFile(slug: string): Promise<string> {
  if (!isValidSlug(slug)) throw new GoalWriteError("invalid slug");
  let text: string;
  try {
    text = await fs.readFile(goalPath(slug), "utf8");
  } catch {
    throw new GoalWriteError(`goal "${slug}" not found`);
  }
  return text.charCodeAt(0) === 0xfeff ? text.slice(1) : text;
}

/**
 * Set (or insert) a `key: value` frontmatter line. Frontmatter is the block of
 * `key:` lines that follows the `# Goal:` title before the first blank line or
 * checklist item — so an inserted field lands with the others, never inside the
 * prose. Replaces an existing line in place; appends to the end of the block
 * otherwise.
 */
function upsertField(text: string, name: string, value: string): string {
  const lines = text.split("\n");
  const keyRe = new RegExp(`^${name}:\\s*`, "i");
  const existing = lines.findIndex((l) => keyRe.test(l));
  if (existing !== -1) {
    lines[existing] = `${name}: ${value}`;
    return lines.join("\n");
  }
  // Find the end of the frontmatter block (title line + following key: lines).
  const titleIdx = lines.findIndex((l) => /^#\s*Goal:/i.test(l));
  let insertAt = titleIdx === -1 ? 0 : titleIdx + 1;
  while (
    insertAt < lines.length &&
    /^[A-Za-z][\w-]*:\s*/.test(lines[insertAt]) &&
    !/^\s*-\s*\[/.test(lines[insertAt])
  ) {
    insertAt++;
  }
  lines.splice(insertAt, 0, `${name}: ${value}`);
  return lines.join("\n");
}

/** Remove a frontmatter line entirely (used to clear an optional `verify:`). */
function removeField(text: string, name: string): string {
  const keyRe = new RegExp(`^${name}:\\s*`, "i");
  return text
    .split("\n")
    .filter((l) => !keyRe.test(l))
    .join("\n");
}

// ── validation ───────────────────────────────────────────────────────────────

async function assertFleet(codename: string, role: string): Promise<void> {
  const fleet = await getFleetCodenames();
  if (!fleet.has(codename)) {
    throw new GoalWriteError(
      `unknown ${role} "${codename}" — not a fleet agent (.claude/agents/)`,
    );
  }
}

// ── operations ───────────────────────────────────────────────────────────────

export type GoalMutation = { ok: true; slug: string };

/**
 * Create a new goal file. Owner (and verify, if given) are validated against the
 * live fleet. A checklist gate with no objectives gets one seeded from the title
 * so it isn't trivially "green" (zero unchecked boxes) on the first runner pass.
 */
export async function createGoal(input: NewGoal): Promise<GoalMutation> {
  // oneLine() every interpolated single-line value so a newline can't inject a
  // frontmatter line (e.g. a shadow `owner:`). [Ultron 2026-07-11 P2-1]
  const title = oneLine(input.title || "");
  if (!title) throw new GoalWriteError("title is required");
  const owner = (input.owner || "").toLowerCase().trim();
  if (!owner) throw new GoalWriteError("owner is required");
  await assertFleet(owner, "owner");

  const verify = (input.verify || "").toLowerCase().trim();
  if (verify) await assertFleet(verify, "verify");

  const gate: GoalGate = input.gate ?? { mode: "checklist" };
  if (gate.mode === "cmd") {
    const command = oneLine(gate.command);
    if (!command) throw new GoalWriteError("a command gate needs a command");
    // A backtick would break the `` cmd `...` `` parse in goals-lib.ps1 (the gate
    // command is delimited by the first backtick pair). Reject it. [Ultron P3-1]
    if (command.includes("`")) throw new GoalWriteError("gate command cannot contain a backtick");
    gate.command = command;
  }
  const review = input.review === "weekly" ? "weekly" : "once";

  let items = (input.checklist ?? []).map(oneLine).filter(Boolean);
  if (gate.mode === "checklist" && items.length === 0) items = [title];

  // Unique slug — never clobber an existing goal (active or archived).
  const base = slugify(title) || "goal";
  let slug = base;
  for (let n = 2; ; n++) {
    const activeExists = await fs
      .access(goalPath(slug))
      .then(() => true)
      .catch(() => false);
    const doneExists = await fs
      .access(path.join(getVaultPath(), DONE_DIR, `${slug}.md`))
      .then(() => true)
      .catch(() => false);
    if (!activeExists && !doneExists) break;
    slug = `${base}-${n}`;
  }

  const gateLine =
    gate.mode === "checklist" ? "checklist" : `cmd \`${gate.command.trim()}\` exits 0`;

  const fm = [`# Goal: ${title}`, `owner: ${owner}`];
  if (verify) fm.push(`verify: ${verify}`);
  fm.push(`gate: ${gateLine}`, `status: active`, `review: ${review}`);
  const boxes = items.map((i) => `- [ ] ${i}`);
  const body = `${fm.join("\n")}\n\nCreated via the cockpit goals board.\n\n${boxes.join("\n")}\n`;

  await fs.mkdir(path.join(getVaultPath(), GOALS_DIR), { recursive: true });
  await atomicWrite(goalPath(slug), body);
  return { ok: true, slug };
}

/** Reassign a goal's owner and/or verify agent. Both validated against the fleet. */
export async function assignGoal(
  slug: string,
  patch: { owner?: string; verify?: string | null },
): Promise<GoalMutation> {
  let text = await readGoalFile(slug);
  if (patch.owner !== undefined) {
    const owner = patch.owner.toLowerCase().trim();
    if (!owner) throw new GoalWriteError("owner cannot be empty");
    await assertFleet(owner, "owner");
    text = upsertField(text, "owner", owner);
  }
  if (patch.verify !== undefined) {
    const verify = (patch.verify || "").toLowerCase().trim();
    if (verify) {
      await assertFleet(verify, "verify");
      text = upsertField(text, "verify", verify);
    } else {
      text = removeField(text, "verify"); // clear it
    }
  }
  await atomicWrite(goalPath(slug), text);
  return { ok: true, slug };
}

/** Flip a goal's lifecycle status (active | paused | blocked) without deleting it. */
export async function setGoalStatus(slug: string, status: string): Promise<GoalMutation> {
  const s = status.toLowerCase().trim();
  if (!VALID_STATUS.has(s) || s === "done") {
    throw new GoalWriteError(`status must be active | paused | blocked`);
  }
  const text = await readGoalFile(slug);
  await atomicWrite(goalPath(slug), upsertField(text, "status", s));
  return { ok: true, slug };
}

/**
 * Remove a goal from the active board. Non-destructive: it mirrors `goal-reap`'s
 * retire — stamp `status: done` + `completed:` and MOVE the file into
 * `goals/done/` (both the runner and the HUD read `goals/` non-recursively, so it
 * vanishes from the active set but can be reopened by moving it back). We never
 * hard-delete a goal the user may want to resurrect.
 */
export async function removeGoal(slug: string): Promise<GoalMutation> {
  let text = await readGoalFile(slug);
  text = upsertField(text, "status", "done");
  text = upsertField(text, "completed", today());
  const destDir = path.join(getVaultPath(), DONE_DIR);
  await fs.mkdir(destDir, { recursive: true });
  const dest = path.join(destDir, `${slug}.md`);
  await atomicWrite(dest, text);
  await fs.unlink(goalPath(slug)).catch(() => {}); // best-effort remove of the active copy
  return { ok: true, slug };
}
