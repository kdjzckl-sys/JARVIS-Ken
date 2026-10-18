/** Kenneth's four relationship CRMs. */
export type CrmId = "entrepreneurship" | "st" | "auctus" | "altego";

/** Where an assignment came from, strongest first. */
export type CrmSource = "override" | "field" | "lane" | "content" | "none";

export const CRM_IDS: readonly CrmId[];
export const CRM_META: Record<CrmId, { label: string; game: string }>;
export function isCrmId(v: unknown): v is CrmId;
export function stripYamlComment(s: unknown): string;
/** id, "" when blank, null when present but not a recognised id. */
export function normalizeCrm(raw: unknown): CrmId | "" | null;
export function parseSecondary(raw: unknown): CrmId[];

export interface CrmClassification {
  crm: CrmId | null;
  secondary: CrmId[];
  source: Exclude<CrmSource, "override">;
  reason: string;
}

export function classifyContact(c: {
  lane?: string;
  role?: string;
  firm?: string;
  data?: Record<string, unknown>;
}): CrmClassification;

/** One UI-written override. `crm: null` = deliberately held unclassified. */
export interface CrmOverride {
  crm: CrmId | null;
  secondary?: CrmId[];
  set_at: string;
  note: string;
}

export interface CrmOverridesFile {
  updated: string;
  overrides: Record<string, CrmOverride>;
}

/** Throws on anything but the exact shape. Empty text = empty store. */
export function parseOverrides(text: string): CrmOverridesFile;

export interface CrmAssignment {
  /** null = unclassified. */
  primary: CrmId | null;
  secondary: CrmId[];
  source: CrmSource;
  reason: string;
  /** What the classifier alone would say — shown when an override differs. */
  classifier: CrmId | null;
  classifierReason: string;
}

export function resolveCrm(cls: CrmClassification, ov: CrmOverride | undefined): CrmAssignment;
