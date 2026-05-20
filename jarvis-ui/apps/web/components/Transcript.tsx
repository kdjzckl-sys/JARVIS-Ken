"use client";

import { useTranscript } from "./ConversationRoot";

/**
 * Live transcript stream. Shows the latest few turns interleaved chronologically
 * — the most recent at the bottom. Earlier turns fade upward and eventually
 * scroll out. Empty when no session is active (per spec: no placeholder text).
 *
 * Style:
 *  - User turns: cyan tint
 *  - AI turns: white/off-white
 *  - Center-aligned, narrow column (~50vw)
 *  - No timestamps, no labels, no copy buttons
 */
export function Transcript() {
  const { turns } = useTranscript();

  // Show only the most recent 4 turns; opacity decays with age.
  const visible = turns.slice(-4);

  return (
    <div
      className="pointer-events-none mt-8 grid place-items-center text-center"
      style={{ minHeight: "5em", maxWidth: "50vw" }}
      aria-live="polite"
    >
      <div className="flex flex-col items-center gap-1">
        {visible.map((turn, idx) => {
          // Newest is idx === visible.length - 1; older = dimmer.
          const ageFromNewest = visible.length - 1 - idx;
          const opacity = Math.max(0.18, 1 - ageFromNewest * 0.28);
          return (
            <p
              key={turn.id}
              data-speaker={turn.speaker}
              className={
                turn.speaker === "user"
                  ? "text-[15px] leading-snug text-accent"
                  : "text-[15px] leading-snug text-text"
              }
              style={{ opacity }}
            >
              {turn.text}
            </p>
          );
        })}
      </div>
    </div>
  );
}
