/**
 * Renders the compass's "the bet" line. Step 3 wires this to a server
 * component that reads compass.md. For now: stub. Empty bet renders nothing
 * (per spec — empty slot is the honest signal).
 */
interface Props {
  bet?: string | null;
}

export function BetCard({ bet }: Props) {
  if (!bet) {
    return (
      <div className="space-y-2">
        <div className="text-[11px] tracking-wide2 uppercase text-accent/70">
          the bet
        </div>
      </div>
    );
  }
  return (
    <div className="space-y-2">
      <div className="text-[11px] tracking-wide2 uppercase text-accent/70">
        the bet
      </div>
      <div className="text-[15px] font-medium text-text leading-snug">
        {bet}
      </div>
    </div>
  );
}
