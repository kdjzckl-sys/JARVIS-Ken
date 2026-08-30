"use client";

/**
 * The learning-layer coaching line — ONE component, mounted by both surfaces.
 *
 * This was desk-only. The phone is the surface Kenneth actually dials from, so
 * the screen that never told him "this hour converts at 4% and it is your worst
 * of eleven" was the screen holding the handset.
 *
 * Written as a self-contained component (it does its own fetch) rather than as
 * a function returning data, because the value here is not the number — it is
 * the number NEXT TO its basis. A 9% connect rate means something entirely
 * different when it is a published B2B benchmark than when it is 140 of
 * Kenneth's own calls, and a shared component makes it impossible for one
 * surface to render the rate while quietly dropping the caveat.
 */
import { useEffect, useMemo, useState } from "react";

interface StatBucket {
  key: string;
  raw_key: number;
  dials: number;
  connects: number;
  rate: number;
  basis: "prior" | "blended" | "observed";
}

export interface DialStats {
  n_calls: number;
  maturity: string;
  by_hour: StatBucket[];
  by_day: StatBucket[];
  by_attempt: StatBucket[];
  recommend: { hours: string[]; days: string[]; basis: string };
}

/** Fetched once per session — the priors and the tape do not move mid-hour. */
export function useDialStats() {
  const [stats, setStats] = useState<DialStats | null>(null);
  useEffect(() => {
    fetch("/api/dial/stats", { cache: "no-store" })
      .then((r) => r.json())
      .then((d) => d.ok && setStats(d.stats as DialStats))
      .catch(() => {
        /* coaching is an enhancement, never a dependency of dialing */
      });
  }, []);
  return stats;
}

export function HourCoach({
  hour,
  stats,
  compact = false,
}: {
  hour: number | undefined;
  stats: DialStats | null;
  /** Phone layout: same facts, tighter type. */
  compact?: boolean;
}) {
  const coach = useMemo(() => {
    if (!stats || hour === undefined) return null;
    const bucket = stats.by_hour.find((h) => h.raw_key === hour);
    if (!bucket) return null;
    const ranked = [...stats.by_hour].sort((x, y) => y.rate - x.rate);
    const rank = ranked.findIndex((h) => h.raw_key === hour) + 1;
    return { bucket, rank, of: ranked.length, top: ranked[0] };
  }, [stats, hour]);

  if (!coach) return null;

  const rateTone =
    coach.rank <= 3 ? "text-emerald-400" : coach.rank >= 9 ? "text-rose-400" : "text-amber-400";
  const basisTone =
    coach.bucket.basis === "observed"
      ? "border-emerald-500/40 text-emerald-300"
      : coach.bucket.basis === "blended"
        ? "border-amber-500/40 text-amber-300"
        : "border-slate-600 text-slate-400";

  return (
    <div
      className={`flex flex-wrap items-center gap-x-2 gap-y-1 ${
        compact ? "text-[11px]" : "border-b border-slate-800 px-6 py-2 text-xs"
      }`}
    >
      <span className="text-slate-500">This hour</span>
      <span className={`font-semibold ${rateTone}`}>
        {(coach.bucket.rate * 100).toFixed(0)}% connect
      </span>
      <span className="text-slate-500">
        rank {coach.rank}/{coach.of} · best is {coach.top.key} at{" "}
        {(coach.top.rate * 100).toFixed(0)}%
      </span>
      <span
        className={`rounded border px-1.5 py-0.5 ${basisTone}`}
        title={
          coach.bucket.basis === "prior"
            ? "No calls logged in this hour yet — this is a published B2B benchmark, not your data."
            : `${coach.bucket.dials} of your own calls in this hour.`
        }
      >
        {coach.bucket.basis}
        {coach.bucket.dials > 0 ? ` · n=${coach.bucket.dials}` : ""}
      </span>
      {stats && stats.n_calls === 0 && (
        <span className="text-slate-500">
          — nothing learned yet; every number here is a benchmark until you log calls.
        </span>
      )}
    </div>
  );
}
