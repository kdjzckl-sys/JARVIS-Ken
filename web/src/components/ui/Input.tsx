import { cn } from "@/lib/utils";
import {
  forwardRef,
  type InputHTMLAttributes,
  type TextareaHTMLAttributes,
} from "react";

export const Input = forwardRef<
  HTMLInputElement,
  InputHTMLAttributes<HTMLInputElement>
>(function Input({ className, ...props }, ref) {
  return (
    <input
      ref={ref}
      className={cn(
        "h-8 w-full rounded-md border border-border bg-bg-elevated px-2.5 text-[13px] text-text",
        "placeholder:text-text-faint",
        "focus:border-accent/60 focus:outline-none focus:ring-1 focus:ring-accent/40",
        className,
      )}
      {...props}
    />
  );
});

export const Textarea = forwardRef<
  HTMLTextAreaElement,
  TextareaHTMLAttributes<HTMLTextAreaElement>
>(function Textarea({ className, ...props }, ref) {
  return (
    <textarea
      ref={ref}
      className={cn(
        "w-full rounded-md border border-border bg-bg-elevated px-2.5 py-2 text-[13px] text-text",
        "placeholder:text-text-faint resize-none",
        "focus:border-accent/60 focus:outline-none focus:ring-1 focus:ring-accent/40",
        className,
      )}
      {...props}
    />
  );
});
