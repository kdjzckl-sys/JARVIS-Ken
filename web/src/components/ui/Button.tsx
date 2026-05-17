import { cn } from "@/lib/utils";
import type { ButtonHTMLAttributes } from "react";

type Variant = "default" | "ghost" | "outline" | "accent";
type Size = "sm" | "md";

interface Props extends ButtonHTMLAttributes<HTMLButtonElement> {
  variant?: Variant;
  size?: Size;
}

const variants: Record<Variant, string> = {
  default:
    "bg-bg-elevated text-text border border-border hover:bg-bg-hover hover:border-border-strong",
  ghost:
    "bg-transparent text-text-muted hover:text-text hover:bg-bg-hover border border-transparent",
  outline:
    "bg-transparent text-text border border-border hover:bg-bg-hover hover:border-border-strong",
  accent: "bg-accent text-accent-fg hover:bg-accent-hover border border-accent",
};

const sizes: Record<Size, string> = {
  sm: "h-7 px-2.5 text-xs gap-1.5",
  md: "h-8 px-3 text-[13px] gap-2",
};

export function Button({
  variant = "default",
  size = "sm",
  className,
  ...props
}: Props) {
  return (
    <button
      className={cn(
        "inline-flex items-center justify-center rounded-md font-medium transition-colors",
        "focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-accent",
        "disabled:cursor-not-allowed disabled:opacity-50",
        variants[variant],
        sizes[size],
        className,
      )}
      {...props}
    />
  );
}
