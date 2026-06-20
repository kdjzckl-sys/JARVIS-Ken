import type { OutboundReport } from "@/lib/outbound";
import type { DeliverabilityReport, Health } from "@/lib/deliverability";
import { OUTBOUND_CHANNEL_META, OUTBOUND_CHANNEL_ORDER, LAMBO_COLOR, type OutboundChannelKey } from "./channels";

const HEALTH_COLOR: Record<Health, string> = {
  good: "#34d399",
  warn: "#fbbf24",
  bad: "#fb7185",
  unknown: "var(--text-faint)",
};
function pct(r: number): string {
  return `${(r * 100).toFixed(r < 0.1 ? 2 : 1)}%`;
}

/** cruise owns deliverability — bounce/spam/blacklist, or an honest "no data yet". */
function CruiseHealth({ d }: { d: DeliverabilityReport | null }) {
  if (!d) return <span className="text-[10px] text-[var(--text-faint)]">no data yet</span>;
  return (
    <span className="flex items-center gap-1.5 text-[10px] tabular-nums">
      <span style={{ color: HEALTH_COLOR[d.bounceHealth] }}>{pct(d.bounceRate)} bounce</span>
      <span style={{ color: HEALTH_COLOR[d.spamHealth] }}>{pct(d.spamRate)} spam</span>
      <span style={{ color: d.blacklisted ? HEALTH_COLOR.bad : HEALTH_COLOR.good }}>
        {d.blacklisted ? "blacklisted" : "clear"}
      </span>
    </span>
  );
}

/**
 * The clickable channel band: a pill per cold channel + spark (routed count +
 * live status dot), cruise's deliverability inline, the → lambo handoff, and the
 * Run Dyno / Reset actions. Clicking a pill filters the board to that channel;
 * clicking the active pill clears the filter. Pills are real toggle buttons —
 * keyboard-focusable, aria-pressed reflects the active filter.
 */
export function ChannelBand({
  report,
  deliverability,
  activeFilter,
  onFilter,
  onRunDyno,
  onReset,
  running,
  loading,
}: {
  report: OutboundReport | null;
  deliverability: DeliverabilityReport | null;
  activeFilter: OutboundChannelKey | null;
  onFilter: (c: OutboundChannelKey | null) => void;
  onRunDyno: () => void;
  onReset: () => void;
  running?: boolean;
  loading?: boolean;
}) {
  return (
    <div
      className="flex flex-wrap items-center gap-2 border-b px-5 py-2.5"
      style={{ borderColor: "var(--accent-edge)", background: "var(--bg)" }}
    >
      {OUTBOUND_CHANNEL_ORDER.map((ch) => {
        const meta = OUTBOUND_CHANNEL_META[ch];
        const count = report?.routed[ch]?.count ?? 0;
        const active = activeFilter === ch;
        const dim = activeFilter !== null && !active;
        return (
          <button
            key={ch}
            type="button"
            onClick={() => onFilter(active ? null : ch)}
            aria-pressed={active}
            title={`${meta.label} · ${meta.role} — ${count} routed${active ? " (filtering)" : " — click to filter"}`}
            className="flex items-center gap-2 rounded-md border px-2.5 py-1 text-[11px] transition-opacity"
            style={{
              borderColor: active ? meta.color : "var(--accent-edge)",
              background: active ? `color-mix(in srgb, ${meta.color} 14%, transparent)` : "var(--bg-raised)",
              opacity: dim ? 0.5 : 1,
            }}
          >
            <span
              className="h-2 w-2 rounded-full"
              style={{ background: count > 0 ? meta.color : "var(--text-faint)", boxShadow: count > 0 ? `0 0 6px ${meta.color}` : "none" }}
            />
            <span className="font-medium text-[var(--text)]">{meta.label}</span>
            <span className="text-[var(--text-faint)]">{meta.role}</span>
            {loading ? (
              <span className="h-3 w-5 animate-pulse rounded" style={{ background: "var(--accent-edge)" }} />
            ) : (
              <span className="tabular-nums text-[var(--text-dim)]">{count}</span>
            )}
            {ch === "cruise" ? (
              <span className="ml-1 border-l pl-2" style={{ borderColor: "var(--accent-edge)" }}>
                <CruiseHealth d={deliverability} />
              </span>
            ) : null}
          </button>
        );
      })}

      <span
        className="flex items-center gap-1.5 rounded-md border px-2.5 py-1 text-[11px]"
        style={{ borderColor: "var(--accent-edge)", background: "var(--bg-raised)" }}
        title="lambo owns any lead that replies — it leaves the outbound window"
      >
        <span style={{ color: LAMBO_COLOR }}>→ lambo</span>
        <span className="tabular-nums text-[var(--text-dim)]">{report?.handedToLambo ?? 0} handed off</span>
      </span>

      <div className="ml-auto flex items-center gap-2">
        <button
          type="button"
          onClick={onReset}
          className="rounded-md border px-2.5 py-1 text-[11px] text-[var(--text-dim)] transition-colors hover:text-[var(--text)]"
          style={{ borderColor: "var(--accent-edge)" }}
        >
          Reset
        </button>
        <button
          type="button"
          onClick={onRunDyno}
          disabled={running}
          className="rounded-md px-3 py-1 text-[11px] font-medium disabled:opacity-50"
          style={{ background: "var(--accent)", color: "var(--bg)" }}
        >
          {running ? "Running…" : "Run Dyno"}
        </button>
      </div>
    </div>
  );
}
