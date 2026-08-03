import type { FleetState } from "../jarvis/types";

/** One visual language for state, shared by the rail, the tags and the log. */
export const STATE_META: Record<FleetState, { label: string; dot: string; text: string; ring: string }> = {
  running: { label: "Working", dot: "bg-emerald-400", text: "text-emerald-300", ring: "ring-emerald-400/30" },
  dispatched: { label: "Dispatched", dot: "bg-sky-400", text: "text-sky-300", ring: "ring-sky-400/30" },
  blocked: { label: "Needs you", dot: "bg-amber-400", text: "text-amber-300", ring: "ring-amber-400/40" },
  stalled: { label: "Stalled", dot: "bg-rose-500", text: "text-rose-300", ring: "ring-rose-500/40" },
  error: { label: "Failed", dot: "bg-rose-500", text: "text-rose-300", ring: "ring-rose-500/40" },
  done: { label: "Delivered", dot: "bg-teal-400", text: "text-teal-300", ring: "ring-teal-400/30" },
  cached: { label: "Cached", dot: "bg-violet-400", text: "text-violet-300", ring: "ring-violet-400/30" },
  skipped: { label: "Skipped", dot: "bg-zinc-500", text: "text-zinc-400", ring: "ring-zinc-500/20" },
  idle: { label: "Idle", dot: "bg-zinc-600", text: "text-zinc-500", ring: "ring-zinc-600/20" },
};

// Grouping and display order now live in data/zones.ts, which is the one place
// that decides both how the rail is grouped and where on the floor each agent
// works. Two lists would have drifted the first time a zone changed.

export function relativeTime(ts: number | null): string {
  if (!ts) return "never";
  const mins = Math.round((Date.now() - ts) / 60000);
  if (mins < 1) return "just now";
  if (mins < 60) return `${mins}m ago`;
  const hours = Math.round(mins / 60);
  if (hours < 24) return `${hours}h ago`;
  return `${Math.round(hours / 24)}d ago`;
}

export function money(usd: number): string {
  if (!usd) return "$0";
  return usd < 1 ? `$${usd.toFixed(2)}` : `$${usd.toFixed(usd < 100 ? 1 : 0)}`;
}

export function duration(ms: number): string {
  if (!ms) return "—";
  const mins = Math.round(ms / 60000);
  return mins < 1 ? `${Math.round(ms / 1000)}s` : `${mins}m`;
}
