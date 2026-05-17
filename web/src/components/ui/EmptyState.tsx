import { cn } from "@/lib/utils";
import type { ReactNode } from "react";

export function EmptyState({
  title,
  description,
  hint,
  action,
  className,
}: {
  title: string;
  description?: string;
  hint?: string;
  action?: ReactNode;
  className?: string;
}) {
  return (
    <div
      className={cn(
        "flex flex-col items-start gap-2 rounded-lg border border-dashed border-border bg-bg-surface/40 px-4 py-6",
        className,
      )}
    >
      <p className="text-[13px] font-medium text-text">{title}</p>
      {description ? (
        <p className="text-xs text-text-muted">{description}</p>
      ) : null}
      {hint ? (
        <p className="font-mono text-xs text-text-faint">{hint}</p>
      ) : null}
      {action ? <div className="mt-1">{action}</div> : null}
    </div>
  );
}
