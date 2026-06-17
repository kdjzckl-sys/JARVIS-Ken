"use client";

import type { LiveChannel } from "@/config/markets";

const IFRAME_PROPS = {
  allow: "autoplay; encrypted-media; picture-in-picture; clipboard-write",
  referrerPolicy: "strict-origin-when-cross-origin" as const,
  sandbox: "allow-scripts allow-same-origin allow-presentation allow-popups",
};

/** Embed the resolved live broadcast by video id — autoplay, muted (browsers
 * only autoplay while muted; click the speaker to unmute). */
function embedSrc(videoId: string): string {
  return `https://www.youtube.com/embed/${videoId}?autoplay=1&mute=1&playsinline=1&modestbranding=1&rel=0`;
}

function LiveDot() {
  return (
    <span className="relative flex h-1.5 w-1.5">
      <span className="absolute inline-flex h-full w-full animate-ping rounded-full bg-red-500 opacity-70" />
      <span className="relative inline-flex h-1.5 w-1.5 rounded-full bg-red-500" />
    </span>
  );
}

/**
 * The hero video wall. Each channel's CURRENT live video id is resolved
 * server-side (see lib/markets getLiveTv) and embedded directly — autoplaying on
 * load. A channel with no resolvable live id (off-air) shows a clean watch-link
 * card instead of a broken "video unavailable" player. Iframes are locked down:
 * the video id is server-resolved (not user input), sandboxed, and limited to a
 * player's capabilities.
 */
export function TvGrid({ channels }: { channels: LiveChannel[] }) {
  return (
    <div className="grid h-full min-h-0 grid-cols-1 gap-3 md:grid-cols-2 xl:grid-cols-3">
      {channels.map((ch) => (
        <div
          key={ch.name}
          className="flex min-h-0 flex-col overflow-hidden rounded-xl border"
          style={{ background: "#000", borderColor: "var(--accent-edge)" }}
        >
          <div className="flex items-center justify-between px-3 py-1.5">
            <span className="flex items-center gap-2 text-[12px] uppercase tracking-wide2 text-accent">
              {ch.videoId ? <LiveDot /> : null}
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
            {ch.videoId ? (
              <iframe
                src={embedSrc(ch.videoId)}
                title={ch.name}
                className="absolute inset-0 h-full w-full"
                {...IFRAME_PROPS}
              />
            ) : (
              <a
                href={ch.watch || "#"}
                target="_blank"
                rel="noopener noreferrer"
                className="absolute inset-0 flex flex-col items-center justify-center gap-1 text-center hover:text-accent"
              >
                <span className="text-[11px] uppercase tracking-wide2 text-[var(--text-faint)]">off-air</span>
                <span className="text-[11px] text-[var(--text-dim)]">watch on site ›</span>
              </a>
            )}
          </div>
          {ch.note ? <span className="px-3 py-1 text-[9px] text-[var(--text-faint)]">{ch.note}</span> : null}
        </div>
      ))}
    </div>
  );
}
