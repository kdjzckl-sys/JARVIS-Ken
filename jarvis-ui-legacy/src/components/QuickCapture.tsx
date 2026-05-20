"use client";

import { useEffect, useRef, useState, useTransition } from "react";
import { useRouter } from "next/navigation";
import { cn } from "@/lib/utils";
import { Plus } from "lucide-react";
import { useSound } from "./SoundManager";

/**
 * Quick capture — always-visible footer input.
 * - Enter to send.
 * - Ctrl/Cmd+Enter or "Mark decision" toggle to send with [DECISION] tag.
 * - 2s "→ inbox.md" confirmation, then clears.
 */
export function QuickCapture({ inboxCount }: { inboxCount: number }) {
  const router = useRouter();
  const [text, setText] = useState("");
  const [tag, setTag] = useState<"DECISION" | null>(null);
  const [pending, startTransition] = useTransition();
  const [flash, setFlash] = useState<string | null>(null);
  const inputRef = useRef<HTMLInputElement>(null);
  const { play } = useSound();

  // Cmd/Ctrl+K to focus the capture field from anywhere.
  useEffect(() => {
    function onKey(e: KeyboardEvent) {
      if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") {
        e.preventDefault();
        inputRef.current?.focus();
      }
    }
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, []);

  function submit() {
    const t = text.trim();
    if (!t) return;
    startTransition(async () => {
      try {
        const res = await fetch("/api/capture", {
          method: "POST",
          headers: { "content-type": "application/json" },
          body: JSON.stringify({ text: t, tag }),
        });
        const data = await res.json();
        if (!data.ok) throw new Error(data.error ?? "Capture failed.");
        setText("");
        setTag(null);
        setFlash("→ inbox.md");
        play("confirm");
        router.refresh();
        setTimeout(() => setFlash(null), 2000);
      } catch (err) {
        setFlash(err instanceof Error ? err.message : "Capture failed.");
        setTimeout(() => setFlash(null), 3000);
      }
    });
  }

  return (
    <div className="relative z-10 flex items-center gap-2 border-t border-[color:var(--line)] bg-[color:var(--bg-1)]/85 px-5 py-2.5 backdrop-blur-sm">
      <span className="font-mono text-[10.5px] uppercase tracking-[0.18em] text-[color:var(--fg-faint)]">
        Capture
      </span>
      <span className="font-mono text-[10.5px] text-[color:var(--fg-dim)]">
        inbox · {inboxCount}
      </span>
      <div className="relative flex-1">
        <input
          ref={inputRef}
          type="text"
          value={text}
          onChange={(e) => setText(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === "Enter") {
              e.preventDefault();
              submit();
            }
          }}
          placeholder="Dump a thought…"
          className={cn(
            "h-7 w-full rounded-sm border border-transparent bg-transparent px-2 text-[13px] text-[color:var(--fg)] outline-none",
            "placeholder:text-[color:var(--fg-faint)]",
            "focus:border-[color:var(--accent-edge)] focus:bg-[color:var(--bg-2)]",
          )}
        />
        {flash ? (
          <span className="absolute right-2 top-1/2 -translate-y-1/2 font-mono text-[10.5px] uppercase tracking-[0.18em] text-[color:var(--accent)] animate-data-tick">
            {flash}
          </span>
        ) : null}
      </div>
      <button
        type="button"
        onClick={() => setTag((t) => (t === "DECISION" ? null : "DECISION"))}
        className={cn(
          "rounded-sm border px-2 py-1 font-mono text-[10px] uppercase tracking-[0.18em] transition-colors",
          tag === "DECISION"
            ? "border-[color:var(--accent-edge)] bg-[color:var(--accent-soft)] text-[color:var(--accent)]"
            : "border-[color:var(--line)] text-[color:var(--fg-faint)] hover:text-[color:var(--fg-muted)]",
        )}
        title="Tag as [DECISION] for /morning to route"
      >
        Decision
      </button>
      <button
        type="button"
        onClick={submit}
        disabled={pending || !text.trim()}
        className={cn(
          "flex h-7 items-center gap-1 rounded-sm px-2.5 font-mono text-[11px] uppercase tracking-[0.18em] transition-colors",
          "bg-[color:var(--accent-soft)] text-[color:var(--accent)] hover:bg-[color:var(--accent)]/30",
          "disabled:opacity-40",
        )}
      >
        <Plus className="h-3 w-3" />
        Send
      </button>
      <span className="hidden font-mono text-[10.5px] text-[color:var(--fg-dim)] md:inline">
        <span className="kbd">⌘</span>
        <span className="kbd">K</span>
      </span>
    </div>
  );
}
