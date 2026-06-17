"use client";

import { TV_CHANNELS, type TvChannel } from "@/config/markets";

/**
 * Build the embed URL. For YouTube we use the channel live-stream form, which
 * auto-resolves the channel's CURRENT live broadcast (autoplay off, muted, so
 * the boxes don't fight for audio). For iframe channels (e.g. TuneIn radio) the
 * configured src is used directly.
 */
function embedSrc(ch: TvChannel): string {
  if (ch.kind === "youtube") {
    // autoplay=1 + mute=1: every stream starts playing on load with no click.
    // Browsers only permit autoplay while muted, so they come up silent — click
    // the speaker on the one you want to hear. playsinline keeps it in the tile.
    return `https://www.youtube.com/embed/live_stream?channel=${ch.src}&autoplay=1&mute=1&playsinline=1&modestbranding=1&rel=0`;
  }
  return ch.src;
}

const IFRAME_PROPS = {
  allow: "autoplay; encrypted-media; picture-in-picture; clipboard-write",
  referrerPolicy: "strict-origin-when-cross-origin" as const,
  sandbox: "allow-scripts allow-same-origin allow-presentation allow-popups",
  loading: "lazy" as const,
};

/**
 * The hero video wall. Live-TV channels render as large players filling the
 * available height; the radio stream sits beneath as a slim now-playing bar.
 * Iframes are locked down: src comes only from static config (never user input),
 * sandboxed, and limited to a player's capabilities. A "watch ›" link is always
 * offered for channels that block embedding (CNBC's live feed in particular).
 */
export function TvGrid() {
  const videos = TV_CHANNELS.filter((c) => c.kind === "youtube");
  const audio = TV_CHANNELS.filter((c) => c.kind === "iframe");

  return (
    <div className="flex h-full flex-col gap-3">
      <div className="grid min-h-0 flex-1 grid-cols-1 gap-3 md:grid-cols-2 xl:grid-cols-3">
        {videos.map((ch) => (
          <div
            key={ch.name}
            className="flex min-h-0 flex-col overflow-hidden rounded-xl border"
            style={{ background: "#000", borderColor: "var(--accent-edge)" }}
          >
            <div className="flex items-center justify-between px-3 py-1.5">
              <span className="flex items-center gap-2 text-[12px] uppercase tracking-wide2 text-accent">
                <span className="relative flex h-1.5 w-1.5">
                  <span className="absolute inline-flex h-full w-full animate-ping rounded-full bg-red-500 opacity-70" />
                  <span className="relative inline-flex h-1.5 w-1.5 rounded-full bg-red-500" />
                </span>
                {ch.name}
              </span>
              {ch.watch ? (
                <a
                  href={ch.watch}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)] hover:text-accent"
                >
                  watch ›
                </a>
              ) : null}
            </div>
            <div className="relative min-h-0 flex-1">
              <iframe src={embedSrc(ch)} title={ch.name} className="absolute inset-0 h-full w-full" {...IFRAME_PROPS} />
            </div>
            {ch.note ? <span className="px-3 py-1 text-[9px] text-[var(--text-faint)]">{ch.note}</span> : null}
          </div>
        ))}
      </div>

      {audio.map((ch) => (
        <div
          key={ch.name}
          className="flex shrink-0 items-center gap-3 overflow-hidden rounded-xl border px-3 py-2"
          style={{ background: "var(--bg-raised)", borderColor: "var(--accent-edge)" }}
        >
          <span className="flex shrink-0 items-center gap-2 text-[12px] uppercase tracking-wide2 text-accent">
            <span className="relative flex h-1.5 w-1.5">
              <span className="absolute inline-flex h-full w-full animate-ping rounded-full bg-red-500 opacity-70" />
              <span className="relative inline-flex h-1.5 w-1.5 rounded-full bg-red-500" />
            </span>
            {ch.name}
          </span>
          <div className="h-[70px] flex-1">
            <iframe src={embedSrc(ch)} title={ch.name} className="h-full w-full" {...IFRAME_PROPS} />
          </div>
          {ch.watch ? (
            <a
              href={ch.watch}
              target="_blank"
              rel="noopener noreferrer"
              className="shrink-0 text-[10px] uppercase tracking-wide2 text-[var(--text-faint)] hover:text-accent"
            >
              open ›
            </a>
          ) : null}
        </div>
      ))}
    </div>
  );
}
