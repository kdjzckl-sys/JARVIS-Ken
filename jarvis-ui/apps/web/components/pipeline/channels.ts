/**
 * The outbound channel palette — one place so the KPI strip, channel band, and
 * the per-card routed chips all agree on label, role, and color. One accent
 * (teal/cruise) plus distinct-but-restrained hues per channel; semantic colors
 * (red blocked, coral lambo) live with their components.
 */
export const OUTBOUND_CHANNEL_META = {
  cruise: { label: "cruise", role: "email", color: "#34d399" }, // teal — the accent
  apex: { label: "apex", role: "social", color: "#60a5fa" }, // blue
  paddock: { label: "paddock", role: "referral", color: "#fbbf24" }, // gold
  spark: { label: "spark", role: "text follow-up", color: "#a78bfa" }, // violet
} as const;

export type OutboundChannelKey = keyof typeof OUTBOUND_CHANNEL_META;

export const OUTBOUND_CHANNEL_ORDER: OutboundChannelKey[] = ["cruise", "apex", "paddock", "spark"];

export const LAMBO_COLOR = "#fb923c"; // coral — the reply handoff
export const BLOCKED_COLOR = "#fb7185"; // red — blocked / failed check
