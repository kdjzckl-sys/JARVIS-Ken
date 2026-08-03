"use client";

import type { AlumniRow } from "@/lib/network-parse.mjs";
import { Chip, Panel } from "./Primitives";

/**
 * THE PIRATE FUNNEL — where the fund ask is stuck, and on what.
 *
 * pirate does not run on a calendar. Every `next touch` cell in `pipeline.md` is
 * a CONDITION — "after Glory/Reddy reply", "fall first touch", "Kenneth to send
 * (Draft K)" — so the instrument that fits this desk is a funnel with the
 * blocking condition attached to each row, not a time axis (see the note in
 * CadenceRail.tsx).
 *
 * The stage bar is the point. `sourced → drafted → sent` is where the work
 * actually is, and the first stage with nothing in it, holding a pool upstream
 * of it, is the dam. Right now that is SENT: drafts are written and none has
 * gone out, because sending is manual by design and nothing on this surface can
 * do it. Naming the dam is the difference between "the pipeline is progressing"
 * and "the pipeline is a queue waiting on one person".
 */

/** The status legend from `pipeline.md`, in the order the ask moves through. */
const FLOW = ["sourced", "drafted", "sent", "replied", "confirmed"] as const;
/** Terminal states — out of the flow, counted separately so they can't read as progress. */
const TERMINAL = ["declined", "quiet"] as const;

const STAGE_TONE: Record<string, "dim" | "accent" | "ok" | "urgent" | "steel"> = {
  sourced: "dim",
  drafted: "accent",
  sent: "steel",
  replied: "ok",
  confirmed: "ok",
  declined: "urgent",
  quiet: "urgent",
};

export function FunnelPanel({ alumni }: { alumni: AlumniRow[] }) {
  const counts = new Map<string, AlumniRow[]>();
  for (const a of alumni) {
    const s = a.status || "unset";
    const list = counts.get(s);
    if (list) list.push(a);
    else counts.set(s, [a]);
  }

  const inFlow = FLOW.map((s) => ({ stage: s, rows: counts.get(s) ?? [] }));
  const peak = Math.max(1, ...inFlow.map((s) => s.rows.length));

  // The dam: the earliest empty stage that still has people pooled behind it.
  // An empty stage with nothing upstream is just a pipeline that hasn't reached
  // there yet, which is not a blockage and isn't flagged as one.
  let damIndex = -1;
  for (let i = 0; i < inFlow.length; i++) {
    if (inFlow[i].rows.length > 0) continue;
    const pooled = inFlow.slice(0, i).reduce((n, s) => n + s.rows.length, 0);
    if (pooled > 0) {
      damIndex = i;
      break;
    }
  }
  const dam = damIndex >= 0 ? inFlow[damIndex] : null;
  const pooledBehindDam =
    damIndex >= 0 ? inFlow.slice(0, damIndex).reduce((n, s) => n + s.rows.length, 0) : 0;

  const terminal = TERMINAL.map((s) => ({ stage: s, rows: counts.get(s) ?? [] })).filter(
    (s) => s.rows.length > 0,
  );
  const unknown = [...counts.keys()].filter(
    (s) => !FLOW.includes(s as (typeof FLOW)[number]) && !TERMINAL.includes(s as (typeof TERMINAL)[number]),
  );

  return (
    <Panel
      title="Where the ask is stuck"
      count={String(alumni.length)}
      rule="pipeline.md · every next step is a condition, not a date"
      right={
        dam ? (
          <Chip tone="urgent">
            dammed at {dam.stage} — {pooledBehindDam} waiting
          </Chip>
        ) : null
      }
    >
      <div className="grid gap-2 sm:grid-cols-3 lg:grid-cols-5">
        {inFlow.map((s, i) => {
          const isDam = i === damIndex;
          const tone = STAGE_TONE[s.stage] ?? "dim";
          const color = {
            dim: "var(--text-faint)",
            accent: "var(--accent)",
            urgent: "var(--urgent)",
            ok: "var(--ok)",
            steel: "var(--accent-2)",
          }[tone];
          return (
            <div
              key={s.stage}
              className="rounded p-2"
              style={{
                background: "var(--bg-raised)",
                border: `1px solid ${isDam ? "var(--urgent)" : "transparent"}`,
              }}
            >
              <div className="flex items-baseline justify-between gap-2">
                <span
                  className="text-[9.5px] uppercase tracking-wide2"
                  style={{ color: isDam ? "var(--urgent)" : "var(--text-faint)" }}
                >
                  {s.stage}
                </span>
                <span
                  className="text-[15px] font-semibold tabular-nums"
                  style={{ color: s.rows.length ? "var(--text)" : "var(--text-faint)" }}
                >
                  {s.rows.length}
                </span>
              </div>
              <div
                className="mt-1.5 h-[3px] w-full overflow-hidden rounded-full"
                style={{ background: "rgba(233,231,225,0.08)" }}
              >
                <div
                  className="h-full rounded-full"
                  style={{
                    width: `${(s.rows.length / peak) * 100}%`,
                    background: color,
                  }}
                />
              </div>
              {isDam && (
                <div className="mt-1 text-[9px] leading-tight" style={{ color: "var(--urgent)" }}>
                  nothing has reached this stage
                </div>
              )}
            </div>
          );
        })}
      </div>

      {dam && (
        <p className="mt-3 max-w-[80ch] text-[11px] leading-snug text-[var(--text-dim)]">
          {pooledBehindDam} {pooledBehindDam === 1 ? "row is" : "rows are"} sitting upstream of{" "}
          <span style={{ color: "var(--urgent)" }}>{dam.stage}</span>. Nothing on this board can
          move them — sending is manual, by design. Clearing the dam is Kenneth&apos;s send, not an
          agent pass.
        </p>
      )}

      <div className="mt-4 space-y-3">
        {inFlow
          .filter((s) => s.rows.length > 0)
          .map((s) => (
            <div key={s.stage}>
              <div className="mb-1.5 flex items-baseline gap-2">
                <Chip tone={STAGE_TONE[s.stage] ?? "dim"}>{s.stage}</Chip>
                <span className="text-[10px] text-[var(--text-faint)]">
                  waiting on — as written in the file
                </span>
              </div>
              <div className="grid gap-1 md:grid-cols-2">
                {s.rows.map((a) => (
                  <div
                    key={a.name}
                    className="flex min-w-0 items-baseline gap-2 rounded px-2 py-1"
                    style={{ background: "var(--bg-raised)" }}
                  >
                    <span className="shrink-0 text-[11.5px] text-[var(--text)]">{a.name}</span>
                    <span
                      className="truncate text-[10.5px] text-[var(--text-faint)]"
                      title={a.nextTouch || "no next step recorded"}
                    >
                      {a.nextTouch || "no next step recorded"}
                    </span>
                  </div>
                ))}
              </div>
            </div>
          ))}
      </div>

      {(terminal.length > 0 || unknown.length > 0) && (
        <div className="mt-4 flex flex-wrap items-center gap-2 text-[10px] text-[var(--text-faint)]">
          {terminal.map((s) => (
            <Chip key={s.stage} tone={STAGE_TONE[s.stage] ?? "dim"}>
              {s.rows.length} {s.stage}
            </Chip>
          ))}
          {/* A status the legend doesn't define is surfaced, not dropped — a
              typo'd stage must not make a person vanish from the funnel. */}
          {unknown.map((s) => (
            <Chip key={s} tone="urgent" title="Not a status pipeline.md defines">
              {(counts.get(s) ?? []).length} “{s}” — not in the legend
            </Chip>
          ))}
        </div>
      )}
    </Panel>
  );
}
