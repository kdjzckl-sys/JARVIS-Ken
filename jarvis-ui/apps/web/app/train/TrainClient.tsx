"use client";

import { useMemo, useState } from "react";
import { cockpitFetch } from "@/lib/cockpitFetch";
import type { CnsTag, Intensity, LogEntry } from "@/lib/workout";

const ORDER: Intensity[] = ["high", "moderate", "low"];
const LABEL: Record<Intensity, string> = { high: "High", moderate: "Moderate", low: "Low" };
const SUB: Record<Intensity, string> = {
  high: "full session · fresh & fueled",
  moderate: "trimmed volume · normal day",
  low: "movement / skill / recovery",
};
// Accent per intensity — reads at a glance on the week strip.
const DOT: Record<Intensity, string> = {
  high: "bg-red-400",
  moderate: "bg-amber-400",
  low: "bg-emerald-400",
};
const RING: Record<Intensity, string> = {
  high: "border-red-400/70 bg-red-400/10 text-red-200",
  moderate: "border-amber-400/70 bg-amber-400/10 text-amber-200",
  low: "border-emerald-400/70 bg-emerald-400/10 text-emerald-200",
};

const WEEK_ABBR = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"] as const;

const PROSE =
  "brief-prose text-[14px] leading-relaxed text-[var(--text)] " +
  "[&_h1]:mt-4 [&_h1]:mb-2 [&_h1]:text-[16px] [&_h1]:font-semibold " +
  "[&_h2]:mt-4 [&_h2]:mb-2 [&_h2]:text-[14px] [&_h2]:font-semibold " +
  "[&_h3]:mt-3 [&_h3]:mb-1 [&_h3]:font-medium [&_p]:my-2 " +
  "[&_ul]:my-2 [&_ul]:list-disc [&_ul]:pl-5 [&_ol]:my-2 [&_ol]:list-decimal [&_ol]:pl-5 " +
  "[&_li]:my-1 [&_a]:text-accent [&_a]:underline [&_strong]:text-[var(--text)] " +
  "[&_code]:rounded [&_code]:bg-white/5 [&_code]:px-1 " +
  "[&_pre]:my-2 [&_pre]:overflow-x-auto [&_pre]:rounded [&_pre]:bg-white/5 [&_pre]:p-3 " +
  "[&_blockquote]:border-l-2 [&_blockquote]:border-white/20 [&_blockquote]:pl-3 [&_blockquote]:text-[var(--text-dim)]";

export interface TrainClientProps {
  date: string; // YYYY-MM-DD
  dayAbbr: string; // Mon..Sun
  /** Pre-rendered safe HTML for each intensity, null when the block has no
   *  variant for it. Rendered server-side via renderMarkdownSafe. */
  variantHtml: Record<Intensity, string | null>;
  /** Fallback HTML (the whole day section) for legacy blocks with no variants. */
  fallbackHtml: string | null;
  /** Today's planned CNS demand. Context only — it never selects a variant. */
  cnsTag: CnsTag | null;
  blockSlug: string | null;
  initialWeek: (LogEntry | null)[];
}

export function TrainClient(props: TrainClientProps) {
  const { date, dayAbbr, variantHtml, fallbackHtml, cnsTag, blockSlug } = props;

  // Content shown for an intensity: its own variant, or the shared day section
  // when the current block predates the variant format.
  const contentFor = (i: Intensity): string | null => variantHtml[i] ?? fallbackHtml;
  const enabled = (i: Intensity): boolean => contentFor(i) !== null;
  const anyVariant = ORDER.some((i) => variantHtml[i] !== null);

  // Open on "high" — the day's prescribed session, i.e. the A-effort version of
  // whatever the CNS tag planned. Do NOT map the CNS tag onto this axis: doing
  // that opened every LOW-CNS day (five of seven) on the recovery variant.
  const firstEnabled = ORDER.find(enabled) ?? "high";
  const initialSelected: Intensity = enabled("high") ? "high" : firstEnabled;

  const [selected, setSelected] = useState<Intensity>(initialSelected);
  const [week, setWeek] = useState<(LogEntry | null)[]>(props.initialWeek);
  const [status, setStatus] = useState<"idle" | "saving" | "saved" | "error">("idle");

  const logged = useMemo(() => {
    const todayIdx = week.findIndex((e) => e?.date === date);
    return todayIdx >= 0 ? week[todayIdx] : null;
  }, [week, date]);

  async function pick(i: Intensity) {
    if (!enabled(i)) return;
    setSelected(i);
    setStatus("saving");
    try {
      const res = await cockpitFetch("/api/train/log", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          date,
          day: dayAbbr,
          intensity: i,
          block: blockSlug ?? "unknown",
        }),
      });
      const data = (await res.json()) as { ok: boolean; week?: (LogEntry | null)[] };
      if (!res.ok || !data.ok) throw new Error("log failed");
      if (data.week) setWeek(data.week);
      setStatus("saved");
    } catch {
      setStatus("error");
    }
  }

  const body = contentFor(selected);

  return (
    <div>
      {/* Intensity picker */}
      <div className="mb-1 flex items-center justify-between text-[11px] uppercase tracking-[0.2em] text-[var(--text-faint)]">
        <span>{anyVariant ? "Pick today's intensity" : "How hard did you go?"}</span>
        {cnsTag ? <span>planned: {cnsTag} CNS</span> : null}
      </div>
      <div className="grid grid-cols-3 gap-2">
        {ORDER.map((i) => {
          const on = selected === i;
          const isEnabled = enabled(i);
          return (
            <button
              key={i}
              type="button"
              disabled={!isEnabled}
              onClick={() => pick(i)}
              className={
                "rounded-lg border px-3 py-3 text-left transition-colors " +
                (on
                  ? RING[i]
                  : isEnabled
                    ? "border-white/10 bg-white/5 text-[var(--text-dim)] hover:border-white/25"
                    : "cursor-not-allowed border-white/5 bg-white/[0.02] text-[var(--text-faint)] opacity-50")
              }
            >
              <div className="flex items-center gap-2">
                <span className={"h-2 w-2 rounded-full " + DOT[i]} />
                <span className="text-[13px] font-semibold">{LABEL[i]}</span>
                {anyVariant && i === "high" ? (
                  <span className="ml-auto text-[9px] uppercase tracking-wide2 text-[var(--text-faint)]">
                    planned
                  </span>
                ) : null}
              </div>
              <div className="mt-1 text-[10px] leading-tight text-[var(--text-faint)]">
                {SUB[i]}
              </div>
            </button>
          );
        })}
      </div>

      {/* Log status line */}
      <div className="mt-2 h-4 text-[11px]">
        {status === "saving" ? (
          <span className="text-[var(--text-faint)]">logging…</span>
        ) : status === "error" ? (
          <span className="text-red-300">couldn&rsquo;t log — tap again</span>
        ) : logged ? (
          <span className="text-emerald-300">
            ✓ logged {LABEL[logged.intensity]} for {dayAbbr}
          </span>
        ) : (
          <span className="text-[var(--text-faint)]">
            tap an option to log today&rsquo;s session
          </span>
        )}
      </div>

      {/* The selected workout */}
      <article
        className={PROSE + " mt-4"}
        // renderMarkdownSafe (server-side) is the same trusted path /brief uses —
        // no raw author HTML reaches the DOM. See lib/markdown.mjs.
        // eslint-disable-next-line react/no-danger
        dangerouslySetInnerHTML={{ __html: body ?? "<p>No session content for this option.</p>" }}
      />

      {/* This week strip */}
      <div className="mt-8">
        <div className="mb-2 text-[11px] uppercase tracking-[0.2em] text-[var(--text-faint)]">
          This week
        </div>
        <div className="grid grid-cols-7 gap-1.5">
          {WEEK_ABBR.map((d, idx) => {
            const entry = week[idx];
            const isToday = d === dayAbbr;
            return (
              <div
                key={d}
                className={
                  "flex flex-col items-center gap-1.5 rounded-lg border py-2 " +
                  (isToday ? "border-accent/50 bg-white/5" : "border-white/10")
                }
              >
                <span
                  className={
                    "text-[10px] uppercase " +
                    (isToday ? "text-accent" : "text-[var(--text-faint)]")
                  }
                >
                  {d}
                </span>
                {entry ? (
                  <span className={"h-2.5 w-2.5 rounded-full " + DOT[entry.intensity]} />
                ) : (
                  <span className="h-2.5 w-2.5 rounded-full border border-white/15" />
                )}
              </div>
            );
          })}
        </div>
        <div className="mt-2 flex items-center gap-3 text-[10px] text-[var(--text-faint)]">
          <span className="flex items-center gap-1">
            <span className={"h-2 w-2 rounded-full " + DOT.high} /> High
          </span>
          <span className="flex items-center gap-1">
            <span className={"h-2 w-2 rounded-full " + DOT.moderate} /> Moderate
          </span>
          <span className="flex items-center gap-1">
            <span className={"h-2 w-2 rounded-full " + DOT.low} /> Low
          </span>
        </div>
      </div>
    </div>
  );
}
