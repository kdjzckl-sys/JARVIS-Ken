import { DYNO_CHECKS } from "@/lib/outbound-engine.mjs";
import type { LeadVerdict } from "@/lib/outbound-engine.mjs";
import { BLOCKED_COLOR } from "./channels";

const LABEL: Record<string, string> = {
  icp: "ICP fit",
  email: "Email deliverable",
  phone: "Phone valid",
  social: "Social identity",
  compliance: "DNC / consent",
};

/**
 * The five dyno checks as a row of dots: filled teal = pass, red = fail, hollow =
 * pending (dyno hasn't evaluated this lead yet). Each dot has a title tooltip;
 * the row is aria-labelled so it's legible to a screen reader, not just sighted.
 */
export function VerificationDots({ checks }: { checks?: LeadVerdict["checks"] }) {
  const summary = DYNO_CHECKS.map((k) => `${LABEL[k]}: ${checks?.[k] ?? "pending"}`).join(" · ");
  return (
    <span className="flex items-center gap-1" role="img" aria-label={`dyno checks — ${summary}`}>
      {DYNO_CHECKS.map((k) => {
        const s = checks?.[k] ?? "pending";
        return (
          <span
            key={k}
            title={`${LABEL[k]}: ${s}`}
            className="h-1.5 w-1.5 rounded-full"
            style={{
              background: s === "pass" ? "var(--accent)" : s === "fail" ? BLOCKED_COLOR : "transparent",
              border:
                s === "pending"
                  ? "1px solid var(--text-faint)"
                  : s === "fail"
                    ? `1px solid ${BLOCKED_COLOR}`
                    : "none",
            }}
          />
        );
      })}
    </span>
  );
}
