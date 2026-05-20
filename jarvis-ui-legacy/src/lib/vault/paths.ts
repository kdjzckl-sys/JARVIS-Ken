import "server-only";
import path from "node:path";

const RAW = process.env.VAULT_PATH;

if (!RAW) {
  // Don't throw at import — the layout shows a setup banner instead.
  // Functions that need a path will throw if called without it.
  // eslint-disable-next-line no-console
  console.warn(
    "[jarvis-ui] VAULT_PATH not set. Create .env.local — see .env.local.example.",
  );
}

export const VAULT_PATH = RAW ? path.resolve(RAW) : null;

export function p(...parts: string[]): string {
  if (!VAULT_PATH) {
    throw new Error("VAULT_PATH is not configured.");
  }
  return path.join(VAULT_PATH, ...parts);
}

export const FILES = {
  compass: () => p("compass.md"),
  today: () => p("today.md"),
  inbox: () => p("inbox.md"),
  memory: () => p("memory.md"),
  cadence: () => p("areas", "cadence.md"),
  areasDir: () => p("areas"),
  areaState: (slug: string) => p("areas", slug, "state.md"),
  areaParked: (slug: string) => p("areas", slug, "parked.md"),
  journalDailyDir: () => p("journal", "daily"),
  journalDaily: (date: string) => p("journal", "daily", `${date}.md`),
  journalWeeklyDir: () => p("journal", "weekly"),
  journalWeekly: (isoWeek: string) =>
    p("journal", "weekly", `${isoWeek}.md`),
  decisionsDir: () => p("decisions"),
};
