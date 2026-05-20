import { cn } from "@/lib/utils";
import type { ReactNode } from "react";

interface Props {
  label?: ReactNode;
  badge?: ReactNode;
  meta?: ReactNode;
  className?: string;
  bodyClassName?: string;
  children: ReactNode;
  decorate?: boolean;
}

/**
 * The single panel primitive. Structure-only.
 * - Operator mode: a quiet bordered card.
 * - Theater mode: same card, with corner brackets, scan-line wash, and
 *   (optional) decorative rings — but the inner content area is identical.
 */
export function Panel({
  label,
  badge,
  meta,
  className,
  bodyClassName,
  children,
  decorate = false,
}: Props) {
  return (
    <section
      className={cn(
        "panel",
        decorate && "panel--theater",
        "flex flex-col",
        className,
      )}
    >
      {decorate ? (
        <>
          <span className="ring ring--thin ring--dashed -right-12 -top-12 h-40 w-40 animate-ring-spin" />
          <span className="ring ring--thin -right-20 -top-20 h-56 w-56 animate-ring-spin-rev" />
        </>
      ) : null}

      {(label || badge || meta) && (
        <header className="relative z-10 flex items-center justify-between gap-2 border-b border-[color:var(--line)] px-3.5 py-2">
          <div className="flex items-center gap-2">
            {label ? <span className="eyebrow">{label}</span> : null}
            {badge ? (
              <span className="text-[10.5px] font-medium uppercase tracking-[0.18em] text-[color:var(--accent)]">
                {badge}
              </span>
            ) : null}
          </div>
          {meta ? (
            <span className="text-[10.5px] uppercase tracking-[0.18em] text-[color:var(--fg-faint)]">
              {meta}
            </span>
          ) : null}
        </header>
      )}

      <div className={cn("relative z-10 flex-1 px-3.5 py-3", bodyClassName)}>
        {children}
      </div>
    </section>
  );
}
