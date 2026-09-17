"use client";

/**
 * Self OS — the non-negotiables tile.
 *
 * Six rows, seven cells each. The tile is the capture surface AND the reminder,
 * which is the part a CLI could never do: os/AFFERENT.md is explicit that this
 * OS's blocker is discipline rather than code, so the thing that has to be cheap
 * is answering, not scoring.
 *
 * AN UNRECORDED DAY IS NOT A MISS. A blank cell reads as blank, never as a
 * failure, and coverage is shown next to the score. Scoring silence as failure
 * teaches you to stop recording; scoring it as success is the bug the afferent
 * layer exists to catch.
 *
 * First click on a cell records HELD, a second records MISSED, and it toggles
 * from there. There is no way back to blank on purpose — the store is
 * append-only, and "I answered this and then unanswered it" is not a state the
 * week should be able to be in.
 */
import { useCallback, useEffect, useState } from "react";
import type { Cell, NonNegWeek } from "@/lib/nonneg";

const DAY_INITIALS = ["M", "T", "W", "T", "F", "S", "S"];

function cellClass(cell: Cell, future: boolean): string {
  // --accent-edge is already an rgba with alpha baked in, so a Tailwind /30
  // modifier would not apply to it. Dim the element instead of the colour.
  if (future) return "border-[var(--accent-edge)] bg-transparent opacity-30 cursor-not-allowed";
  if (cell === "held") return "border-accent/70 bg-accent/70 hover:bg-accent";
  if (cell === "missed") return "border-red-500/60 bg-red-500/25 hover:bg-red-500/40";
  return "border-[var(--accent-edge)] bg-transparent hover:border-accent/60";
}

const STATE_COLOR: Record<NonNegWeek["results"][number]["state"], string> = {
  HELD: "text-accent",
  "ON TRACK": "text-[var(--text-dim)]",
  MISSED: "text-red-400",
  UNKNOWN: "text-[var(--text-faint)]",
};

export function NonNegotiablesPanel() {
  const [week, setWeek] = useState<NonNegWeek | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [pending, setPending] = useState<string | null>(null);

  const load = useCallback(async () => {
    try {
      const res = await fetch("/api/self/nonneg", { cache: "no-store" });
      const body = await res.json();
      if (!res.ok) throw new Error(body?.error ?? "failed to load");
      setWeek(body as NonNegWeek);
      setError(null);
    } catch (err) {
      setError(err instanceof Error ? err.message : "failed to load");
    }
  }, []);

  useEffect(() => {
    void load();
  }, [load]);

  async function toggle(id: string, dayIdx: number, current: Cell) {
    if (!week) return;
    const day = week.days[dayIdx];
    if (day > week.today) return; // never record a day that has not happened
    const key = `${id}:${day}`;
    setPending(key);
    try {
      const res = await fetch("/api/self/nonneg", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ id, held: current !== "held", day }),
      });
      const body = await res.json();
      if (!res.ok) throw new Error(body?.error ?? "failed to record");
      setWeek(body as NonNegWeek);
      setError(null);
    } catch (err) {
      setError(err instanceof Error ? err.message : "failed to record");
    } finally {
      setPending(null);
    }
  }

  if (!week) {
    return (
      <div className="mb-3 rounded-lg border border-[var(--accent-edge)] p-4">
        <span className="text-[11px] uppercase tracking-wide2 text-[var(--text-faint)]">
          non-negotiables
        </span>
        <div className="mt-2 text-[12px] text-[var(--text-faint)]">
          {error ?? "loading…"}
        </div>
      </div>
    );
  }

  const todayIdx = week.days.indexOf(week.today);

  return (
    <div className="mb-3 rounded-lg border border-[var(--accent-edge)] p-4">
      <div className="flex items-baseline justify-between">
        <span className="text-[11px] uppercase tracking-wide2 text-[var(--text-dim)]">
          non-negotiables
          <span className="ml-2 text-[var(--text-faint)] normal-case tracking-normal">
            self · {week.week}
          </span>
        </span>
        <span className="text-[10px] text-[var(--text-faint)]">
          {week.coverage.toFixed(0)}% recorded
        </span>
      </div>

      {week.compass_drift.length > 0 && (
        // A confident number over a drifted spec is worse than a blank tile.
        <div className="mt-2 rounded border border-red-500/60 bg-red-950/40 px-2 py-1 text-[11px] text-red-200">
          compass drift — {week.compass_drift.join(", ")} no longer match compass.md.
          Fix os/self/spec.json before trusting this score.
        </div>
      )}

      <div className="mt-3 flex flex-col gap-1.5">
        <div className="flex items-center gap-2">
          <span className="w-[86px]" />
          <div className="flex gap-1">
            {DAY_INITIALS.map((d, i) => (
              <span
                key={i}
                className={`w-[22px] text-center text-[9px] uppercase ${
                  i === todayIdx ? "text-accent" : "text-[var(--text-faint)]"
                }`}
              >
                {d}
              </span>
            ))}
          </div>
        </div>

        {week.results.map((r) => (
          <div key={r.id} className="flex items-center gap-2">
            <span
              className="w-[86px] truncate text-[11px] text-[var(--text-dim)]"
              title={`${r.compass_line}\n\ncadence: ${r.need} (${r.cadence_source})`}
            >
              {r.id.replace("_", " ")}
              {r.assumed && <span className="text-[var(--text-faint)]"> *</span>}
            </span>
            <div className="flex gap-1">
              {r.grid.map((cell, i) => {
                // Compare the dates, not the index. todayIdx is -1 for any week
                // that is not the current one (the API already accepts
                // ?week=YYYY-Www), and `i > -1` would silently disable every
                // cell in a past week.
                const future = week.days[i] > week.today;
                const key = `${r.id}:${week.days[i]}`;
                return (
                  <button
                    key={i}
                    onClick={() => toggle(r.id, i, cell)}
                    disabled={future || pending === key}
                    aria-label={`${r.id} ${week.days[i]}: ${cell ?? "not recorded"}`}
                    title={`${week.days[i]} — ${cell ?? "not recorded"}`}
                    className={`h-[18px] w-[22px] rounded-[3px] border transition-colors ${cellClass(
                      cell,
                      future,
                    )} ${pending === key ? "opacity-40" : ""}`}
                  />
                );
              })}
            </div>
            <span className={`ml-1 w-[58px] text-[10px] ${STATE_COLOR[r.state]}`}>
              {r.cadence.kind === "weekly_count"
                ? `${r.held}/${r.cadence.n}`
                : r.state === "MISSED"
                  ? `${r.missed} missed`
                  : ""}
            </span>
          </div>
        ))}
      </div>

      <div className="mt-3 flex items-baseline justify-between border-t border-[var(--accent-edge)] pt-2">
        <span className="text-[11px] text-[var(--text-dim)]">
          <span className="text-accent">{week.nonneg_held}/{week.n_nonneg}</span> meeting cadence
          <span className="mx-2 text-[var(--text-faint)]">·</span>
          <span className="text-accent">{week.days_clean}/{week.elapsed}</span> clean days
        </span>
        {week.results.some((r) => r.assumed) && (
          <span className="text-[9px] text-[var(--text-faint)]">
            * cadence not stated in the compass
          </span>
        )}
      </div>

      {error && <div className="mt-2 text-[11px] text-red-400">{error}</div>}
    </div>
  );
}
