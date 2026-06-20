import type { LeadVerdict } from "@/lib/outbound-engine.mjs";
import { OUTBOUND_CHANNEL_META, BLOCKED_COLOR, type OutboundChannelKey } from "./channels";

const BLOCK_LABEL: Record<string, string> = {
  icp: "off-ICP",
  compliance: "DNC / no consent",
  unreachable: "no cold channel",
  blocked: "blocked",
};

/**
 * After dyno runs, what happened to this lead: the cold-channel chips it routed
 * to (+ a spark follow-up tag), or — if blocked — the failing gate in red. Null
 * before dyno has a verdict for the lead (the card shows pending dots instead).
 */
export function RoutedChips({ verdict }: { verdict?: LeadVerdict }) {
  if (!verdict) return null;

  if (!verdict.verified) {
    const reason = verdict.blocked_reason ? BLOCK_LABEL[verdict.blocked_reason] ?? verdict.blocked_reason : null;
    if (!reason) return null;
    return (
      <span
        className="inline-flex items-center gap-1 rounded px-1.5 py-0.5 text-[10px] font-medium"
        style={{ color: BLOCKED_COLOR, background: `color-mix(in srgb, ${BLOCKED_COLOR} 14%, transparent)` }}
        title={`Blocked — ${reason}`}
      >
        blocked · {reason}
      </span>
    );
  }

  if (verdict.channels.length === 0 && !verdict.followup) return null;

  return (
    <span className="flex flex-wrap items-center gap-1">
      {verdict.channels.map((c) => {
        const meta = OUTBOUND_CHANNEL_META[c as OutboundChannelKey];
        if (!meta) return null;
        return (
          <span
            key={c}
            className="inline-flex items-center gap-1 rounded px-1.5 py-0.5 text-[10px] font-medium"
            style={{ color: meta.color, background: `color-mix(in srgb, ${meta.color} 14%, transparent)` }}
            title={`routed to ${meta.label} (${meta.role})`}
          >
            <span className="h-1 w-1 rounded-full" style={{ background: meta.color }} />
            {meta.label}
          </span>
        );
      })}
      {verdict.followup ? (
        <span
          className="rounded border border-dashed px-1.5 py-0.5 text-[10px] font-medium text-[var(--text-faint)]"
          style={{ borderColor: "var(--accent-edge)" }}
          title="spark text follow-up queued (consented)"
        >
          +spark
        </span>
      ) : null}
    </span>
  );
}
