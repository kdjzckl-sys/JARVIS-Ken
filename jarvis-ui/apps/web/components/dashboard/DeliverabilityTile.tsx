import type { DeliverabilityReport, Health } from "@/lib/deliverability";

/** Health → color. Mirrors the band palette used across the HUD. */
const HEALTH_COLOR: Record<Health, string> = {
  good: "#34d399", // emerald
  warn: "#fbbf24", // amber
  bad: "#fb7185", // rose
  unknown: "var(--text-faint)",
};

function pct(r: number): string {
  return `${(r * 100).toFixed(r < 0.1 ? 2 : 1)}%`;
}

/** One labelled metric with a health-colored value. */
function Metric({
  label,
  value,
  health,
  sub,
}: {
  label: string;
  value: string;
  health?: Health;
  sub?: string;
}) {
  return (
    <div className="flex flex-col">
      <span className="truncate text-[10px] text-[var(--text-faint)]">{label}</span>
      <span
        className="text-[13px] tabular-nums"
        style={{ color: health ? HEALTH_COLOR[health] : "var(--text)" }}
      >
        {value}
      </span>
      {sub ? <span className="text-[9px] text-[var(--text-faint)]">{sub}</span> : null}
    </div>
  );
}

/**
 * BMW's email-deliverability / sender-reputation tile. Pure presentation of the
 * report BMW writes (see `lib/deliverability.ts`) — bounce, spam, unsubscribe
 * rates and blacklist status, each health-colored against the standard
 * cold-email gates. Absent report → honest "no data yet", never faked figures.
 */
export function DeliverabilityTile({
  report,
}: {
  report: DeliverabilityReport | null;
}) {
  return (
    <div
      className="flex flex-col gap-4 rounded-lg border p-5"
      style={{ background: "var(--bg-raised)", borderColor: "var(--accent-edge)" }}
    >
      <div className="flex items-baseline justify-between gap-3">
        <span className="text-[13px] font-medium uppercase tracking-wide2 text-accent">
          Email Deliverability
        </span>
        {report ? (
          <span className="flex items-center gap-1.5 text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">
            <span
              className="inline-block h-2 w-2 rounded-full"
              style={{
                background: HEALTH_COLOR[report.overall],
                boxShadow: `0 0 6px ${HEALTH_COLOR[report.overall]}`,
              }}
            />
            {report.overall === "good"
              ? "healthy"
              : report.overall === "warn"
                ? "watch"
                : report.overall === "bad"
                  ? "at risk"
                  : "—"}
          </span>
        ) : (
          <span className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">
            no data yet
          </span>
        )}
      </div>

      {report ? (
        <>
          <div className="grid grid-cols-2 gap-x-4 gap-y-3 sm:grid-cols-3">
            <Metric
              label="Bounce rate"
              value={pct(report.bounceRate)}
              health={report.bounceHealth}
              sub={`${report.bounced} of ${report.sent}`}
            />
            <Metric
              label="Spam complaints"
              value={pct(report.spamRate)}
              health={report.spamHealth}
              sub={`${report.spamComplaints} of ${report.delivered}`}
            />
            <Metric
              label="Unsubscribe rate"
              value={pct(report.unsubscribeRate)}
              sub={`${report.unsubscribes} of ${report.delivered}`}
            />
            <Metric label="Sent" value={report.sent.toLocaleString()} sub={report.window || undefined} />
            <Metric label="Delivered" value={report.delivered.toLocaleString()} />
            <Metric
              label="Blacklist"
              value={report.blacklisted ? "listed" : "clear"}
              health={report.blacklistHealth}
              sub={report.blacklisted && report.blacklists.length ? report.blacklists.join(", ") : undefined}
            />
          </div>
          {report.domain || report.updated ? (
            <div className="border-t pt-3 text-[10px] text-[var(--text-faint)]" style={{ borderColor: "var(--accent-edge)" }}>
              {report.domain ? <span className="tabular-nums">{report.domain}</span> : null}
              {report.domain && report.updated ? " · " : ""}
              {report.updated ? `reported ${report.updated}` : ""}
            </div>
          ) : null}
        </>
      ) : (
        <p className="text-[11px] leading-relaxed text-[var(--text-dim)]">
          BMW hasn&apos;t reported deliverability yet. Once it writes{" "}
          <span className="text-[var(--text-faint)]">areas/auctus/bmw/deliverability.json</span>{" "}
          (or an export from the sending tool lands there), bounce, spam, and blacklist
          health surface here.
        </p>
      )}
    </div>
  );
}
