import type { LeadVerdict } from "@/lib/outbound-engine.mjs";
import { OUTBOUND_CHANNEL_META, BLOCKED_COLOR, type OutboundChannelKey } from "./channels";

/** Cold channels a blocked lead is missing, named so Kenneth knows what to enrich. */
function missingChannels(v: LeadVerdict): { key: string; label: string }[] {
  const out: { key: string; label: string }[] = [];
  if (v.checks.email !== "pass") out.push({ key: "email", label: "email" });
  if (v.checks.social !== "pass") out.push({ key: "social", label: "social" });
  if (!v.referral) out.push({ key: "referral", label: "referral" });
  return out;
}

function blockedTag(text: string, title: string) {
  return (
    <span
      className="inline-flex items-center gap-1 rounded px-1.5 py-0.5 text-[10px] font-medium"
      style={{ color: BLOCKED_COLOR, background: `color-mix(in srgb, ${BLOCKED_COLOR} 14%, transparent)` }}
      title={title}
    >
      {text}
    </span>
  );
}

/**
 * After dyno runs, what happened to this lead: the cold-channel chips it routed
 * to (+ a spark follow-up tag), or — if blocked — WHY, and for a reachability
 * block, exactly which outbound channels it's missing (so the fix is obvious).
 * Null before dyno has a verdict (the card shows pending dots instead).
 */
export function RoutedChips({ verdict }: { verdict?: LeadVerdict }) {
  if (!verdict) return null;

  if (!verdict.verified) {
    const r = verdict.blocked_reason;
    if (r === "icp") return blockedTag("blocked · off-ICP", "Blocked — doesn't fit the ICP");
    if (r === "compliance")
      return blockedTag("blocked · DNC/consent", "Blocked — on DNC / no consent on file");
    if (r === "unreachable") {
      const missing = missingChannels(verdict);
      return (
        <span className="flex flex-wrap items-center gap-1">
          {blockedTag("blocked", "Blocked — no cold channel to open on")}
          {missing.map((m) => (
            <span
              key={m.key}
              className="inline-flex items-center gap-0.5 rounded px-1 py-0.5 text-[10px] font-medium"
              style={{
                color: BLOCKED_COLOR,
                border: `1px solid ${BLOCKED_COLOR}55`,
              }}
              title={`No ${m.label} — dyno can't route to ${m.label === "email" ? "cruise" : m.label === "social" ? "apex" : "paddock"}`}
            >
              ✕ {m.label}
            </span>
          ))}
        </span>
      );
    }
    return blockedTag("blocked", "Blocked");
  }

  if (verdict.channels.length === 0 && !verdict.followup) return null;

  return (
    <span className="flex flex-wrap items-center justify-end gap-1">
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
