import { cn } from "@/lib/utils";
import type { HTMLAttributes } from "react";

type Tone = "default" | "accent" | "success" | "warn" | "danger" | "muted";

const tones: Record<Tone, string> = {
  default: "bg-bg-elevated text-text border-border",
  muted: "bg-transparent text-text-muted border-border",
  accent: "bg-accent/15 text-accent border-accent/40",
  success: "bg-success/15 text-success border-success/40",
  warn: "bg-warn/15 text-warn border-warn/40",
  danger: "bg-danger/15 text-danger border-danger/40",
};

interface Props extends HTMLAttributes<HTMLSpanElement> {
  tone?: Tone;
}

export function Badge({ tone = "default", className, ...props }: Props) {
  return (
    <span
      className={cn(
        "inline-flex items-center rounded-md border px-1.5 py-0.5 text-[10.5px] font-medium uppercase tracking-wider",
        tones[tone],
        className,
      )}
      {...props}
    />
  );
}
