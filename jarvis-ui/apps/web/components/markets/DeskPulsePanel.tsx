"use client";

import { useEffect, useState } from "react";
import { renderMarkdownSafe } from "../../lib/markdown.mjs";

/**
 * S&T desk pulse — every desk, every bank, written for coffee chats.
 *
 * Polls /api/markets/desks, which serves the brief that desk_pulse.py builds
 * from Kenny's Sun-Thu evening pass (today's desk read + street moves + the
 * 22-bank card board). Rendered via renderMarkdownSafe, the same XSS-safe path
 * as CommentaryPanel and PodcastPanel; no raw author HTML reaches the DOM.
 *
 * Slow poll (5 min): the file changes once an evening.
 */
export function DeskPulsePanel() {
  const [raw, setRaw] = useState<string | null>(null);
  const [loaded, setLoaded] = useState(false);

  useEffect(() => {
    let cancelled = false;
    const tick = async () => {
      try {
        const r = await fetch("/api/markets/desks", { cache: "no-store" });
        const d = (await r.json()) as { raw?: string | null };
        if (!cancelled) {
          setRaw(d.raw ?? null);
          setLoaded(true);
        }
      } catch {
        if (!cancelled) setLoaded(true);
      }
    };
    tick();
    const id = window.setInterval(tick, 5 * 60_000);
    return () => {
      cancelled = true;
      window.clearInterval(id);
    };
  }, []);

  if (!loaded) return <span className="text-[11px] text-[var(--text-faint)]">loading…</span>;
  if (!raw) {
    return (
      <span className="text-[11px] text-[var(--text-faint)]">
        No desk pulse yet. Kenny writes it Sunday through Thursday around 19:00 ET.
      </span>
    );
  }
  return (
    <article
      className="text-[12px] leading-relaxed text-[var(--text)] [&_h1]:mt-1 [&_h1]:mb-2 [&_h1]:text-[14px] [&_h1]:font-semibold [&_h2]:mt-4 [&_h2]:mb-1 [&_h2]:border-t [&_h2]:border-[var(--accent-edge)] [&_h2]:pt-3 [&_h2]:text-[12px] [&_h2]:font-semibold [&_h2]:uppercase [&_h2]:tracking-wide2 [&_h2]:text-[var(--text-dim)] [&_h3]:mt-3 [&_h3]:mb-1 [&_h3]:text-[11px] [&_h3]:font-semibold [&_h3]:uppercase [&_h3]:tracking-wide2 [&_h3]:text-accent [&_p]:my-1 [&_ul]:mb-2 [&_ul]:mt-0.5 [&_ul]:list-disc [&_ul]:pl-4 [&_ol]:my-1 [&_ol]:list-decimal [&_ol]:pl-4 [&_li]:my-0.5 [&_a]:text-accent [&_a]:underline [&_strong]:text-[var(--text)] [&_table]:my-2 [&_table]:w-full [&_td]:border-t [&_td]:border-[var(--accent-edge)] [&_td]:py-1 [&_td]:pr-2 [&_td]:align-top [&_th]:pr-2 [&_th]:text-left [&_th]:text-[10px] [&_th]:uppercase [&_th]:text-[var(--text-faint)]"
      // renderMarkdownSafe escapes the source and emits only a fixed safe-tag
      // whitelist — same documented resolution of the react/no-danger tripwire
      // as CommentaryPanel (see lib/markdown.mjs, 2026-06-09 audit).
      // eslint-disable-next-line react/no-danger
      dangerouslySetInnerHTML={{ __html: renderMarkdownSafe(raw) }}
    />
  );
}
