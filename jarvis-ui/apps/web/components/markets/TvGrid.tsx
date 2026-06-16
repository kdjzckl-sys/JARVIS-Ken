"use client";

import { TV_CHANNELS, type TvChannel } from "@/config/markets";

/**
 * Build the embed URL. For YouTube we use the channel live-stream form, which
 * auto-resolves the channel's CURRENT live broadcast (autoplay off, muted, so
 * four boxes don't fight for audio). For iframe channels (e.g. TuneIn radio)
 * the configured src is used directly.
 */
function embedSrc(ch: TvChannel): string {
  if (ch.kind === "youtube") {
    return `https://www.youtube.com/embed/live_stream?channel=${ch.src}&autoplay=0&mute=1&modestbranding=1&rel=0`;
  }
  return ch.src;
}

/**
 * Live-TV / radio grid. Iframes are locked down: src comes only from the static
 * config (never user input), sandboxed, and limited to the capabilities a player
 * needs. A "watch ›" link is always offered for channels that block embedding
 * (CNBC's live feed in particular).
 */
export function TvGrid() {
  return (
    <div className="grid grid-cols-2 gap-2">
      {TV_CHANNELS.map((ch) => (
        <div
          key={ch.name}
          className="flex flex-col overflow-hidden rounded-lg border"
          style={{ background: "var(--bg-raised)", borderColor: "var(--accent-edge)" }}
        >
          <div className="flex items-center justify-between px-2 py-1">
            <span className="text-[10px] uppercase tracking-wide2 text-accent">{ch.name}</span>
            {ch.watch ? (
              <a
                href={ch.watch}
                target="_blank"
                rel="noopener noreferrer"
                className="text-[9px] uppercase tracking-wide2 text-[var(--text-faint)] hover:text-accent"
              >
                watch ›
              </a>
            ) : null}
          </div>
          <div className={ch.kind === "youtube" ? "aspect-video w-full" : "h-[88px] w-full"}>
            <iframe
              src={embedSrc(ch)}
              title={ch.name}
              className="h-full w-full"
              allow="autoplay; encrypted-media; picture-in-picture; clipboard-write"
              referrerPolicy="strict-origin-when-cross-origin"
              sandbox="allow-scripts allow-same-origin allow-presentation allow-popups"
              loading="lazy"
            />
          </div>
          {ch.note ? <span className="px-2 py-1 text-[9px] text-[var(--text-faint)]">{ch.note}</span> : null}
        </div>
      ))}
    </div>
  );
}
