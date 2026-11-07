import type { DayBlock } from "@/lib/types";

// The calendar move, drawn as a day: dashed is where it sits now, solid is where Keel would move
// it, stripes are the overlap. From the council prototype, fed by code-computed blocks.

function fmtHour(h: number): string {
  const hr = Math.floor(h);
  const min = Math.round((h - hr) * 60);
  return `${((hr + 11) % 12) + 1}:${String(min).padStart(2, "0")} ${hr >= 12 ? "PM" : "AM"}`;
}

function fmtHourShort(h: number): string {
  return `${((h + 11) % 12) + 1} ${h >= 12 ? "PM" : "AM"}`;
}

export function CalendarDiff({ day }: { day: { label: string; blocks: DayBlock[] } }) {
  const before = day.blocks.find((b) => b.role === "before");
  const after = day.blocks.find((b) => b.role === "after");
  const others = day.blocks.filter((b) => b.role === "other");
  if (!before || !after) return null;
  const START = Math.max(7, Math.floor(Math.min(...day.blocks.map((b) => b.start), 9)));
  const END = Math.min(21, Math.ceil(Math.max(...day.blocks.map((b) => b.end), 17)));
  // 40 px an hour: a one-hour block holds two 12 px lines, the name and its time on its own line, so
  // neither is cut off at 360 px (QA KP-05: "Design review, 11:00 AM" was ellipsized at 390). The
  // height is a minimum: a longer name wraps and the block grows, it never clips.
  const PX = 40;
  const y = (h: number) => (h - START) * PX;
  const box = (b: DayBlock) => ({ top: y(b.start), minHeight: Math.max(36, (b.end - b.start) * PX) });
  const hours: number[] = [];
  for (let h = START; h <= END; h++) hours.push(h);
  const clash = others.find((o) => o.start < before.end && before.start < o.end);
  const clashStart = clash ? Math.max(clash.start, before.start) : 0;
  const clashEnd = clash ? Math.min(clash.end, before.end) : 0;
  const label = `${before.label} at ${fmtHour(before.start)}${clash ? ` overlaps ${clash.label} at ${fmtHour(clash.start)}` : ""}. Keel would move it to ${fmtHour(after.start)}.`;
  return (
    <figure className="cal">
      <h3 className="mini">{day.label}</h3>
      <div className="cal-grid" style={{ height: (END - START) * PX }} role="img" aria-label={label}>
        {hours.map((h) => (
          <div key={h} className="cal-hour" style={{ top: y(h) }}>
            <span>{fmtHourShort(h)}</span>
          </div>
        ))}
        {clash && clashEnd > clashStart && <div className="cal-clash" style={{ top: y(clashStart), height: (clashEnd - clashStart) * PX }} />}
        {others.map((o, i) => (
          <div key={`${o.label}-${i}`} className="cal-block b-other" style={box(o)}>
            <span className="cal-name">{o.label}</span>
            <span className="cal-time">{fmtHour(o.start)}</span>
          </div>
        ))}
        <div className="cal-block b-before" style={box(before)}>
          <span className="cal-name">{before.label}</span>
          <span className="cal-time">{fmtHour(before.start)}</span>
        </div>
        <div className="cal-block b-after" style={box(after)}>
          <span className="cal-name">{after.label}</span>
          <span className="cal-time">{fmtHour(after.start)}</span>
        </div>
      </div>
      <figcaption className="cal-legend">Dashed is where it sits now, solid is where Keel would move it, and the stripes are the overlap.</figcaption>
    </figure>
  );
}
