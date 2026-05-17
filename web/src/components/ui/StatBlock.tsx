import { cn } from "@/lib/utils";
import type { ReactNode } from "react";

export function StatBlock({
  label,
  value,
  hint,
  tone = "default",
  className,
}: {
  label: string;
  value: ReactNode;
  hint?: ReactNode;
  tone?: "default" | "accent" | "warn" | "danger" | "success";
  className?: string;
}) {
  const accent = {
    default: "text-text",
    accent: "text-accent",
    warn: "text-warn",
    danger: "text-danger",
    success: "text-success",
  }[tone];
  return (
    <div
      className={cn(
        "rounded-lg border border-border bg-bg-surface px-4 py-3",
        className,
      )}
    >
      <p className="text-[10.5px] font-medium uppercase tracking-wider text-text-faint">
        {label}
      </p>
      <p className={cn("mt-1 text-2xl font-semibold tracking-tightest", accent)}>
        {value}
      </p>
      {hint ? (
        <p className="mt-1 text-xs text-text-muted">{hint}</p>
      ) : null}
    </div>
  );
}
