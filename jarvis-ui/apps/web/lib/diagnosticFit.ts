/**
 * Cycle Diagnostic tiers and call ordering — the CLIENT-SAFE half of
 * `lib/diagnostic.ts`.
 *
 * WHY THIS FILE IS SEPARATE. `lib/diagnostic.ts` reads the prospect sidecar off
 * disk, so it imports `node:fs/promises`, `node:path` and `@/lib/vault`.
 * `lib/dialer.ts` needs only the tier type and the sort key, but it is reached
 * from `components/dial/DialConsole.tsx`, which is a client component — so
 * importing the reader pulled Node builtins into the browser bundle and
 * `next build` failed with `UnhandledSchemeError: node:fs/promises`.
 *
 * The failure is invisible to the two gates that usually run: `tsc --noEmit`
 * does not bundle, and eslint does not resolve module environments. Only
 * `next build` catches it, and the cockpit only builds when its source
 * fingerprint moves — so the break sat for ~1h40m behind a server running
 * pre-break bytes.
 *
 * KEEP THIS FILE FREE OF NODE IMPORTS. Anything that touches the filesystem,
 * the vault path or a child process belongs in `lib/diagnostic.ts`.
 */

export type DiagnosticTier = "PASS" | "LIKELY" | "UNKNOWN" | "FAIL";
export type DiagnosticEvidence = "asked" | "parsed";

export interface DiagnosticFit {
  tier: DiagnosticTier;
  why: string;
  evidence: DiagnosticEvidence;
  /** ET date the discovery question was answered, when it was. */
  askedOn?: string;
  /** Opportunities opened last year, only ever present when `evidence` is "asked". */
  opportunities?: number;
  agents?: number;
  offices?: number;
  headcount?: number;
  transactions?: number;
}

/**
 * Call order within the diagnostic view. PASS before LIKELY before UNKNOWN,
 * FAIL last and never in the default cold queue.
 *
 * A firm that ANSWERED outranks an equal-tier firm that was guessed at, because
 * one is a worked record and the other is an inference waiting to be checked.
 */
export function diagnosticRank(fit: DiagnosticFit | undefined): number {
  if (!fit) return 0;
  const base = { PASS: 3000, LIKELY: 2000, UNKNOWN: 1000, FAIL: 0 }[fit.tier];
  return base + (fit.evidence === "asked" ? 500 : 0);
}
