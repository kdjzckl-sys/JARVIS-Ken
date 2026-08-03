"use client";

import { useEffect, useState } from "react";
import type { Quote } from "@/config/markets";
import { renderMarkdownSafe } from "../../lib/markdown.mjs";

/**
 * Bottom strip — Kenny's read on the tape. Polls /api/markets/commentary, which
 * serves the latest markdown Kenny writes at pre-market / open / midday /
 * pre-close / close / post-close. Rendered via
 * renderMarkdownSafe (escapes source, emits only a whitelisted tag set) — the
 * same XSS-safe path the brief viewer uses; no raw author HTML reaches the DOM.
 *
 * Kenny runs SIX times a day, so between passes this panel used to show a read
 * aging up to 2h45m with a frozen "As of ..." line inside it, and nothing on
 * screen admitted the gap. The 25m agent result cache can defer a replay on top
 * of that. Fix is a live tape header: the strip above Kenny's prose is rebuilt
 * from `quotes` — the terminal's existing 15s poll, passed down rather than
 * re-fetched, so this costs no extra request and no LLM run — and his analysis
 * is explicitly stamped with how old it actually is.
 *
 * The split matters: the numbers on top are always now, the judgement below is
 * always attributed to when it was made. Neither one pretends to be the other.
 */

/** Instruments in the header, in reading order. Keys match config/markets.ts. */
const TAPE_KEYS = ["SPX", "NDX", "DJI", "RUT", "VIX", "UST10Y", "UST30Y"] as const;

function fmtValue(q: Quote): string {
  if (q.value === null) return "—";
  return q.kind === "yield" ? `${q.value.toFixed(2)}%` : q.value.toLocaleString(undefined, {
    minimumFractionDigits: 2,
    maximumFractionDigits: 2,
  });
}

/** Yields move in bps; everything else in percent. */
function fmtChange(q: Quote): { text: string; dir: number } | null {
  if (q.kind === "yield") {
    if (q.change === null) return null;
    const bps = q.change * 100;
    return { text: `${bps >= 0 ? "+" : ""}${bps.toFixed(0)}bp`, dir: Math.sign(bps) };
  }
  if (q.changePct === null) return null;
  return { text: `${q.changePct >= 0 ? "+" : ""}${q.changePct.toFixed(2)}%`, dir: Math.sign(q.changePct) };
}

/** "written 10:20 · 2h 40m ago" — the honesty line under the live tape. */
function fmtAge(writtenAt: string | null): string | null {
  if (!writtenAt) return null;
  const then = new Date(writtenAt);
  if (Number.isNaN(then.getTime())) return null;
  const mins = Math.max(0, Math.round((Date.now() - then.getTime()) / 60000));
  const clock = then.toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" });
  if (mins < 1) return `written ${clock} · just now`;
  if (mins < 60) return `written ${clock} · ${mins}m ago`;
  return `written ${clock} · ${Math.floor(mins / 60)}h ${mins % 60}m ago`;
}

export function CommentaryPanel({ quotes = [] }: { quotes?: Quote[] }) {
  const [raw, setRaw] = useState<string | null>(null);
  const [writtenAt, setWrittenAt] = useState<string | null>(null);
  const [loaded, setLoaded] = useState(false);
  // Re-render on a timer so the "Nm ago" label keeps counting up even when the
  // file itself hasn't changed — a frozen age label is the exact lie this fixes.
  const [, setNowTick] = useState(0);

  useEffect(() => {
    let cancelled = false;
    const tick = async () => {
      try {
        const r = await fetch("/api/markets/commentary", { cache: "no-store" });
        const d = (await r.json()) as { raw?: string | null; writtenAt?: string | null };
        if (!cancelled) {
          setRaw(d.raw ?? null);
          setWrittenAt(d.writtenAt ?? null);
          setLoaded(true);
        }
      } catch {
        if (!cancelled) setLoaded(true);
      }
    };
    tick();
    const id = window.setInterval(tick, 60_000);
    const ageId = window.setInterval(() => setNowTick((n) => n + 1), 30_000);
    return () => {
      cancelled = true;
      window.clearInterval(id);
      window.clearInterval(ageId);
    };
  }, []);

  const tape = TAPE_KEYS.map((k) => quotes.find((q) => q.key === k)).filter(
    (q): q is Quote => Boolean(q),
  );
  const age = fmtAge(writtenAt);

  return (
    <div className="flex h-full flex-col">
      <h3 className="mb-1 text-[10px] uppercase tracking-wide2 text-accent">Kenny · the read</h3>

      {/* Live tape — always now, regardless of when Kenny last ran. */}
      {tape.length > 0 && (
        <div className="mb-1.5 shrink-0 border-b border-white/10 pb-1.5">
          <div className="flex flex-wrap items-baseline gap-x-3 gap-y-0.5">
            {tape.map((q) => {
              const ch = fmtChange(q);
              const tone =
                !ch || ch.dir === 0
                  ? "text-[var(--text-dim)]"
                  : ch.dir > 0
                    ? "text-[var(--up,#22c55e)]"
                    : "text-[var(--down,#ef4444)]";
              return (
                <span key={q.key} className="whitespace-nowrap text-[11px] tabular-nums">
                  <span className="text-[var(--text-faint)]">{q.label}</span>{" "}
                  <span className="text-[var(--text)]">{fmtValue(q)}</span>
                  {ch && <span className={tone}> {ch.text}</span>}
                </span>
              );
            })}
          </div>
          {age && (
            <div className="mt-0.5 text-[10px] text-[var(--text-faint)]">
              tape live · Kenny&rsquo;s read {age}
            </div>
          )}
        </div>
      )}

      <div className="flex-1 overflow-y-auto pr-2">
        {!loaded ? (
          <span className="text-[11px] text-[var(--text-faint)]">loading…</span>
        ) : raw ? (
          <article
            className="text-[12px] leading-relaxed text-[var(--text)] [&_h1]:mt-2 [&_h1]:mb-1 [&_h1]:text-[14px] [&_h1]:font-semibold [&_h2]:mt-2 [&_h2]:mb-1 [&_h2]:text-[12px] [&_h2]:font-semibold [&_h2]:uppercase [&_h2]:tracking-wide2 [&_h2]:text-[var(--text-dim)] [&_p]:my-1 [&_ul]:my-1 [&_ul]:list-disc [&_ul]:pl-4 [&_li]:my-0.5 [&_a]:text-accent [&_a]:underline [&_strong]:text-[var(--text)] [&_table]:my-2 [&_table]:w-full [&_table]:border-collapse [&_th]:border [&_th]:border-white/10 [&_th]:px-2 [&_th]:py-0.5 [&_th]:text-left [&_td]:border [&_td]:border-white/10 [&_td]:px-2 [&_td]:py-0.5"
            // renderMarkdownSafe escapes the source and emits only a fixed safe-tag
            // whitelist — documented resolution of the react/no-danger tripwire for
            // vault-sourced markdown (see lib/markdown.mjs, 2026-06-09 audit).
            // eslint-disable-next-line react/no-danger
            dangerouslySetInnerHTML={{ __html: renderMarkdownSafe(raw) }}
          />
        ) : (
          <span className="text-[11px] text-[var(--text-faint)]">
            Kenny hasn’t posted a read yet — runs pre-market, open, midday, pre-close, close, and post-close.
          </span>
        )}
      </div>
    </div>
  );
}
