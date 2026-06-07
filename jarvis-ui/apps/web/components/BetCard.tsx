/**
 * Renders the compass's "the bet" line. Step 3 wires this to a server
 * component that reads compass.md. For now: stub. Empty bet renders nothing
 * (per spec — empty slot is the honest signal).
 */
interface Props {
  bet?: string | null;
}

export function BetCard({ bet }: Props) {
  return (
    <div className="max-w-sm space-y-2">
      <div className="text-[11px] tracking-wide2 uppercase text-accent/70">
        the bet
      </div>
      {bet ? (
        <div className="text-[15px] font-medium text-text leading-snug">
          {bet}
        </div>
      ) : (
        // Honest empty state — compass still on its template. Says what to do
        // instead of leaving an orphaned label that reads as broken.
        <div className="text-[13px] italic text-[var(--text-faint)] leading-snug">
          compass not set — run{" "}
          <span className="not-italic text-text-dim">/compass refresh</span>
        </div>
      )}
    </div>
  );
}
