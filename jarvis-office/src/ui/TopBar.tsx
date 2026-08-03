import React from "react";
import { useFleetStore } from "../jarvis/fleetStore";
import { money, relativeTime } from "./state";

/**
 * The one-line read on the floor. Deliberately small: counts, spend, and
 * whether the feed itself is still alive — a stale office that looks live is
 * the failure mode this bar exists to prevent.
 */
export const TopBar: React.FC = () => {
  const feed = useFleetStore((s) => s.feed);
  const error = useFleetStore((s) => s.error);
  const lastSyncAt = useFleetStore((s) => s.lastSyncAt);

  const stale = lastSyncAt !== null && Date.now() - lastSyncAt > 15_000;

  return (
    <header className="flex h-12 shrink-0 items-center gap-5 border-b border-white/5 bg-zinc-950 px-4">
      <div className="flex items-baseline gap-2">
        <span className="text-[13px] font-semibold tracking-tight text-zinc-100">JARVIS</span>
        <span className="text-[10px] uppercase tracking-widest text-zinc-600">Floor</span>
      </div>

      {feed && (
        <div className="flex items-center gap-4 text-[11px]">
          <Stat label="working" value={feed.stats.running} tone="text-emerald-300" />
          <Stat label="dispatched" value={feed.stats.dispatched} tone="text-sky-300" />
          <Stat label="needs you" value={feed.stats.blocked} tone="text-amber-300" />
          <Stat label="stalled" value={feed.stats.stalled} tone="text-rose-300" />
          <span className="text-zinc-600">
            spend today <span className="tabular-nums text-zinc-300">{money(feed.stats.spendToday)}</span>
          </span>
        </div>
      )}

      <div className="ml-auto flex items-center gap-3 text-[10px]">
        {feed && (
          <span className={feed.daemon.online ? "text-zinc-500" : "text-amber-400"}>
            daemon {feed.daemon.online ? "up" : "down"}
          </span>
        )}
        {error ? (
          <span className="rounded-full bg-rose-500/15 px-2 py-0.5 text-rose-300">
            feed unreachable — showing last known state
          </span>
        ) : (
          <span className={stale ? "text-amber-400" : "text-zinc-600"}>
            synced {relativeTime(lastSyncAt)}
          </span>
        )}
      </div>
    </header>
  );
};

const Stat: React.FC<{ label: string; value: number; tone: string }> = ({ label, value, tone }) => (
  <span className={value > 0 ? tone : "text-zinc-600"}>
    <span className="tabular-nums font-medium">{value}</span>{" "}
    <span className="text-zinc-600">{label}</span>
  </span>
);
