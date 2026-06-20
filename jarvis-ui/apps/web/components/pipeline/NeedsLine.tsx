/**
 * The slim needs-action line under the channel band: what's slipping in the
 * outbound window — contacted leads going cold, and sourced leads dyno hasn't
 * advanced yet. Stays out of the way when there's nothing to flag.
 */
export function NeedsLine({
  staleContacted,
  sourcedUncontacted,
}: {
  staleContacted: number;
  sourcedUncontacted: number;
}) {
  const bits: string[] = [];
  if (staleContacted > 0) bits.push(`${staleContacted} contacted, no touch in 7d`);
  if (sourcedUncontacted > 0) bits.push(`${sourcedUncontacted} sourced not yet contacted`);

  return (
    <div
      className="flex items-center gap-3 border-b px-5 py-1.5 text-[11px] text-[var(--text-dim)]"
      style={{ borderColor: "var(--accent-edge)", background: "var(--bg)" }}
    >
      <span className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">Needs action</span>
      {bits.length ? (
        bits.map((b, i) => (
          <span key={i} className="flex items-center gap-3">
            {i > 0 ? <span className="text-[var(--text-faint)]">·</span> : null}
            <span className="tabular-nums">{b}</span>
          </span>
        ))
      ) : (
        <span className="text-[var(--text-faint)]">nothing slipping — the window is clean</span>
      )}
    </div>
  );
}
