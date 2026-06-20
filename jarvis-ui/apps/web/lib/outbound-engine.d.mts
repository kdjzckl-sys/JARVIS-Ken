export type CheckStatus = "pass" | "fail" | "pending";

export interface Evidence {
  icp: CheckStatus;
  email: CheckStatus;
  phone: CheckStatus;
  social: CheckStatus;
  compliance: CheckStatus;
  referral: boolean;
  consent: boolean;
}

export interface LeadVerdict {
  lead_id: string;
  checks: {
    icp: CheckStatus;
    email: CheckStatus;
    phone: CheckStatus;
    social: CheckStatus;
    compliance: CheckStatus;
  };
  /** A real referral path (paddock channel) — extra evidence, not a dot check. */
  referral: boolean;
  verified: boolean;
  channels: string[];
  followup: boolean;
  blocked_reason: string | null;
}

export const DYNO_CHECKS: readonly ["icp", "email", "phone", "social", "compliance"];
export const COLD_CHANNELS: readonly ["cruise", "apex", "paddock"];

export function passed(status: CheckStatus): boolean;
export function channelOK(channel: string, ev: Evidence): boolean;
export function reachable(ev: Evidence): boolean;
export function verified(ev: Evidence): boolean;
export function blockReason(ev: Evidence): string | null;
export function route(ev: Evidence): {
  verified: boolean;
  channels: string[];
  followup: boolean;
  blocked_reason: string | null;
};
export function evidenceFromDeal(deal: unknown): Evidence;
export function evaluate(deal: unknown): LeadVerdict;

export interface OutboundSnapshot {
  window: { stages: string[]; leads_in_window: number };
  verified: number;
  blocked: number;
  handed_to_lambo: number;
  routed: Record<"cruise" | "apex" | "paddock" | "spark", { count: number; leads: string[] }>;
  per_lead: LeadVerdict[];
  _engine: { mode: string; blocked_reasons: Record<string, number>; note: string };
}

export function buildOutboundSnapshot(
  windowDeals: unknown[],
  windowKeys: string[],
  handedToLambo: number,
): OutboundSnapshot;
