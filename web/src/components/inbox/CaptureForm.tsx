"use client";

import { Button } from "@/components/ui/Button";
import { Textarea } from "@/components/ui/Input";
import { captureAction } from "@/lib/data/actions";
import { Send } from "lucide-react";
import { useRef, useTransition } from "react";

export function CaptureForm() {
  const [pending, startTransition] = useTransition();
  const formRef = useRef<HTMLFormElement>(null);
  const textareaRef = useRef<HTMLTextAreaElement>(null);

  return (
    <form
      ref={formRef}
      action={(fd) =>
        startTransition(async () => {
          await captureAction(fd);
          formRef.current?.reset();
          textareaRef.current?.focus();
        })
      }
      className="flex flex-col gap-2"
    >
      <Textarea
        ref={textareaRef}
        name="text"
        rows={3}
        required
        placeholder="Dump a thought. Don't agonize about where it goes."
        onKeyDown={(e) => {
          if ((e.metaKey || e.ctrlKey) && e.key === "Enter") {
            e.preventDefault();
            formRef.current?.requestSubmit();
          }
        }}
      />
      <div className="flex items-center justify-between">
        <p className="font-mono text-[11px] text-text-faint">
          <span className="kbd">⌘</span>{" "}
          <span className="kbd">↵</span> to send
        </p>
        <Button type="submit" variant="accent" disabled={pending}>
          <Send className="h-3.5 w-3.5" />
          {pending ? "Capturing…" : "Capture"}
        </Button>
      </div>
    </form>
  );
}
