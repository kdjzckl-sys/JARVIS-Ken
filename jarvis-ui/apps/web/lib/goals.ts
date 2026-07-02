import { promises as fs } from "fs";
import path from "path";
import { getVaultPath } from "./vault";
import { cached } from "./cache";

/**
 * One goal-stream from the repo-root `goals/` layer (the surface the goal-runner
 * drives and Kenneth edits). Progress is the checklist completion — the thing
 * agents advance overnight — which works as a universal bar across both
 * command-gated and checklist-gated goals.
 */
export type Goal = {
  slug: string;
  title: string;
  owner: string | null;
  status: string;
  gateMode: "cmd" | "checklist" | "none";
  done: number;
  total: number;
  progress: number; // 0..1
  lastModified: string | null; // ISO
};

function field(text: string, name: string): string | null {
  const m = new RegExp(`^${name}:\\s*(.+?)\\s*$`, "m").exec(text);
  return m ? m[1].trim() : null;
}

/** Read every goals/*.md (except README) into a typed, sorted list. */
export async function getGoals(): Promise<Goal[]> {
  // readdir + readFile + stat over every goal file, hit on SSR and every 4s
  // poll. Cache the whole list for a few seconds.
  return cached("goals", 3000, computeGoals);
}

async function computeGoals(): Promise<Goal[]> {
  const dir = path.join(getVaultPath(), "goals");
  let files: string[];
  try {
    files = await fs.readdir(dir);
  } catch {
    return [];
  }

  const goals: Goal[] = [];
  for (const f of files) {
    if (!f.endsWith(".md") || f === "README.md") continue;
    const abs = path.join(dir, f);
    let text: string;
    let mtime: Date;
    try {
      text = await fs.readFile(abs, "utf8");
      mtime = (await fs.stat(abs)).mtime;
    } catch {
      continue;
    }

    const titleM = /^#\s*Goal:\s*(.+?)\s*$/m.exec(text);
    const done = (text.match(/^\s*-\s*\[x\]/gim) ?? []).length;
    const open = (text.match(/^\s*-\s*\[ \]/gm) ?? []).length;
    const total = done + open;
    const gateLine = field(text, "gate") ?? "";
    const gateMode: Goal["gateMode"] = /checklist/i.test(gateLine)
      ? "checklist"
      : gateLine
        ? "cmd"
        : "none";

    goals.push({
      slug: f.replace(/\.md$/, ""),
      title: titleM ? titleM[1] : f,
      owner: field(text, "owner"),
      status: field(text, "status") ?? "unknown",
      gateMode,
      done,
      total,
      progress: total ? done / total : 0,
      lastModified: mtime.toISOString(),
    });
  }

  // Active first, then least-complete first (what still needs the loop).
  goals.sort(
    (a, b) =>
      (a.status === "active" ? 0 : 1) - (b.status === "active" ? 0 : 1) ||
      a.progress - b.progress,
  );
  return goals;
}
