/**
 * Today's next 3 events. Step 4 wires this to a server route that queries
 * Google Calendar. For now: stub. Empty list renders "clear." (per spec).
 */
interface Event {
  time: string;
  title: string;
}

interface Props {
  events?: Event[];
}

export function CalendarCard({ events }: Props) {
  return (
    <div className="space-y-2 text-right">
      <div className="text-[11px] tracking-wide2 uppercase text-accent/70">
        today&apos;s calendar
      </div>
      {events && events.length > 0 ? (
        <ul className="space-y-1 text-[13px]">
          {events.slice(0, 3).map((e, i) => (
            <li key={i} className="flex items-baseline justify-end gap-3">
              <span className="text-accent tabular-nums">{e.time}</span>
              <span className="text-text">{e.title}</span>
            </li>
          ))}
        </ul>
      ) : (
        <div className="text-[13px] text-text-dim">clear.</div>
      )}
    </div>
  );
}
