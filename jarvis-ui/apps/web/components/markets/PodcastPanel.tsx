"use client";

import { useEffect, useState } from "react";
import { renderMarkdownSafe } from "../../lib/markdown.mjs";

/**
 * "The Breakdown" panel — Kenny's read on the podcast, folded into the terminal.
 *
 * Polls /api/markets/podcast, which serves the markdown Kenny writes after each
 * Spotify-MCP pull of the show. Rendered via renderMarkdownSafe (escapes source,
 * emits only a whitelisted tag set) — the same XSS-safe path CommentaryPanel and
 * the brief viewer use; no raw author HTML reaches the DOM.
 *
 * Polls slowly (5 min): the underlying file changes at most a few times a day,
 * so a fast tick would be pure waste against a static file.
 */
export function PodcastPanel() {
  const [raw, setRaw] = useState<string | null>(null);
  const [loaded, setLoaded] = useState(false);

  useEffect(() => {
    let cancelled = false;
    const tick = async () => {
      try {
        const r = await fetch("/api/markets/podcast", { cache: "no-store" });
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

  return (
    <div className="flex h-full flex-col">
      <h3 className="mb-1 flex items-baseline gap-2 text-[10px] uppercase tracking-wide2 text-accent">
        the breakdown
        <span className="text-[9px] normal-case tracking-normal text-[var(--text-faint)]">
          podcast · Kenny&apos;s read
        </span>
      </h3>
      <div className="flex-1 overflow-y-auto pr-2">
        {!loaded ? (
          <span className="text-[11px] text-[var(--text-faint)]">loading…</span>
        ) : raw ? (
          <article
            className="text-[12px] leading-relaxed text-[var(--text)] [&_h1]:mt-2 [&_h1]:mb-1 [&_h1]:text-[14px] [&_h1]:font-semibold [&_h2]:mt-2 [&_h2]:mb-1 [&_h2]:text-[12px] [&_h2]:font-semibold [&_h2]:uppercase [&_h2]:tracking-wide2 [&_h2]:text-[var(--text-dim)] [&_p]:my-1 [&_ul]:my-1 [&_ul]:list-disc [&_ul]:pl-4 [&_ol]:my-1 [&_ol]:list-decimal [&_ol]:pl-4 [&_li]:my-0.5 [&_a]:text-accent [&_a]:underline [&_strong]:text-[var(--text)]"
            // renderMarkdownSafe escapes the source and emits only a fixed safe-tag
            // whitelist — same documented resolution of the react/no-danger tripwire
            // as CommentaryPanel (see lib/markdown.mjs, 2026-06-09 audit).
            // eslint-disable-next-line react/no-danger
            dangerouslySetInnerHTML={{ __html: renderMarkdownSafe(raw) }}
          />
        ) : (
          <span className="text-[11px] text-[var(--text-faint)]">
            No podcast read yet — Kenny pulls The Breakdown on his post-close pass.
          </span>
        )}
      </div>
    </div>
  );
}
