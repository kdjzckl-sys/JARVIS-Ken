import type { DeliverabilityReport, Health } from "@/lib/deliverability";
import type { OutboundReport, OutboundWindow } from "@/lib/outbound";
import { OUTBOUND_CHANNELS, type OutboundChannel } from "@/lib/outbound-window.mjs";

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

const CHANNEL_META: Record<OutboundChannel, { label: string; role: string }> = {
  cruise: { label: "cruise", role: "email" },
  apex: { label: "apex", role: "linkedin" },
  spark: { label: "spark", role: "sms" },
  lambo: { label: "lambo", role: "calls" },
};

/** cruise owns deliverability health — surfaced inline on its channel row. */
function CruiseHealth({ d }: { d: DeliverabilityReport | null }) {
  if (!d) {
    return <span className="text-[10px] text-[var(--text-faint)]">no deliverability data</span>;
  }
  return (
    <span className="flex items-center gap-2 text-[10px] tabular-nums">
      <span style={{ color: HEALTH_COLOR[d.bounceHealth] }}>{pct(d.bounceRate)} bounce</span>
      <span style={{ color: HEALTH_COLOR[d.spamHealth] }}>{pct(d.spamRate)} spam</span>
      <span style={{ color: d.blacklisted ? HEALTH_COLOR.bad : HEALTH_COLOR.good }}>
        {d.blacklisted ? "blacklisted" : "clear"}
      </span>
    </span>
  );
}

/**
 * Auctus Outbound panel — replaces the old Email Deliverability card. Surfaces
 * `dyno`'s routing of the leads in the FIRST TWO pipeline stages out to its
 * channel agents (cruise/apex/spark/lambo); deliverability folds in under
 * cruise. Pure presentation of what dyno writes — it never verifies or sends.
 * No leads in the window → honest empty state. dyno not run yet → pending state.
 */
export function OutboundPanel({
  report,
  deliverability,
  windowInfo,
}: {
  report: OutboundReport | null;
  deliverability: DeliverabilityReport | null;
  windowInfo: OutboundWindow | null;
}) {
  // Prefer dyno's snapshot count; fall back to the live kanban window.
  const count = report ? report.window.leadsInWindow : (windowInfo?.count ?? 0);
  const hasWindow = count > 0;
  const routedTotal = report
    ? OUTBOUND_CHANNELS.reduce((s, ch) => s + report.routed[ch].count, 0)
    : 0;

  return (
    <div
      className="flex flex-col gap-4 rounded-lg border p-5"
      style={{ background: "var(--bg-raised)", borderColor: "var(--accent-edge)" }}
    >
      <div className="flex items-baseline justify-between gap-3">
        <span className="text-[13px] font-medium uppercase tracking-wide2 text-accent">
          Outbound
        </span>
        <span className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">
          {hasWindow
            ? `${count} lead${count === 1 ? "" : "s"} in first 2 stages`
            : "no leads in window"}
        </span>
      </div>

      {hasWindow ? (
        <>
          {report ? (
            <div className="flex items-center gap-4 text-[11px] text-[var(--text-dim)]">
              <span>
                <span className="tabular-nums text-accent">{report.verified}</span> verified
              </span>
              <span>
                <span className="tabular-nums">{routedTotal}</span> routed
              </span>
              <span>
                <span
                  className="tabular-nums"
                  style={{ color: report.blocked > 0 ? HEALTH_COLOR.bad : "var(--text-dim)" }}
                >
                  {report.blocked}
                </span>{" "}
                blocked
              </span>
            </div>
          ) : (
            <p className="text-[11px] leading-relaxed text-[var(--text-dim)]">
              {count} lead{count === 1 ? "" : "s"} sitting in the first two stages. dyno
              hasn&apos;t verified or routed {count === 1 ? "it" : "them"} yet — channel counts
              appear once it writes{" "}
              <span className="text-[var(--text-faint)]">areas/auctus/bmw/outbound.json</span>.
            </p>
          )}

          <div className="flex flex-col gap-2">
            {OUTBOUND_CHANNELS.map((ch) => {
              const c = report?.routed[ch].count ?? 0;
              const active = c > 0;
              return (
                <div
                  key={ch}
                  className="flex items-center justify-between gap-3 text-[11px]"
                >
                  <span className="flex items-center gap-2">
                    <span
                      className="inline-block h-2 w-2 rounded-full"
                      style={{
                        background: active ? "var(--accent)" : "var(--text-faint)",
                        boxShadow: active ? "0 0 6px var(--accent)" : "none",
                      }}
                    />
                    <span className="text-[var(--text)]">{CHANNEL_META[ch].label}</span>
                    <span className="text-[var(--text-faint)]">{CHANNEL_META[ch].role}</span>
                  </span>
                  <span className="flex items-center gap-3 text-[var(--text-dim)]">
                    {ch === "cruise" ? <CruiseHealth d={deliverability} /> : null}
                    <span className="tabular-nums">{c} routed</span>
                  </span>
                </div>
              );
            })}
          </div>

          <p
            className="border-t pt-3 text-[10px] leading-relaxed text-[var(--text-faint)]"
            style={{ borderColor: "var(--accent-edge)" }}
          >
            dyno verifies and routes every lead in the first two stages; agents only touch what it
            clears.
          </p>
        </>
      ) : (
        <p className="text-[11px] leading-relaxed text-[var(--text-dim)]">
          No leads in the first two pipeline stages. When BMW sources leads into{" "}
          <span className="text-[var(--text-faint)]">Sourced</span> or{" "}
          <span className="text-[var(--text-faint)]">Contacted</span>, dyno verifies each and fans
          the cleared ones out to cruise, apex, spark, and lambo — their routing shows here.
        </p>
      )}
    </div>
  );
}
