"use client";

import { useEffect, useState } from "react";
import { renderMarkdownSafe } from "../../lib/markdown.mjs";

/**
 * Bottom strip — Kenny's read on the tape. Polls /api/markets/commentary, which
 * serves the latest markdown Kenny writes at pre-market / open / midday /
 * pre-close / close / post-close. Rendered via
 * renderMarkdownSafe (escapes source, emits only a whitelisted tag set) — the
 * same XSS-safe path the brief viewer uses; no raw author HTML reaches the DOM.
 */
export function CommentaryPanel() {
  const [raw, setRaw] = useState<string | null>(null);
  const [loaded, setLoaded] = useState(false);

  useEffect(() => {
    let cancelled = false;
    const tick = async () => {
      try {
        const r = await fetch("/api/markets/commentary", { cache: "no-store" });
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
    const id = window.setInterval(tick, 60_000);
    return () => {
      cancelled = true;
      window.clearInterval(id);
    };
  }, []);

  return (
    <div className="flex h-full flex-col">
      <h3 className="mb-1 text-[10px] uppercase tracking-wide2 text-accent">Kenny · the read</h3>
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
