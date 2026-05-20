"use client";

import { usePathname, useRouter } from "next/navigation";
import { useMode } from "./ModeProvider";
import { useSound } from "./SoundManager";
import { cn } from "@/lib/utils";

export function ModeToggle() {
  const { mode, setMode } = useMode();
  const { play } = useSound();
  const router = useRouter();
  const pathname = usePathname();
  const pick = (m: "operator" | "theater") => {
    if (m === mode) return;
    setMode(m);
    play("toggle");
    // Operator mode renders the vault file browser at /operator; theater is dashboard.
    const target = m === "operator" ? "/operator" : "/";
    if (pathname !== target) router.push(target);
  };
  return (
    <div className="flex items-center gap-px rounded-full border border-[color:var(--line)] bg-[color:var(--bg-2)] p-px">
      <button
        onClick={() => pick("operator")}
        className={cn(
          "h-6 rounded-full px-2.5 text-[10.5px] font-medium tracking-[0.18em] uppercase transition-colors",
          mode === "operator"
            ? "bg-[color:var(--bg-3)] text-[color:var(--fg)]"
            : "text-[color:var(--fg-faint)] hover:text-[color:var(--fg-muted)]",
        )}
      >
        Operator
      </button>
      <button
        onClick={() => pick("theater")}
        className={cn(
          "h-6 rounded-full px-2.5 text-[10.5px] font-medium tracking-[0.18em] uppercase transition-colors",
          mode === "theater"
            ? "bg-[color:var(--accent-soft)] text-[color:var(--accent)]"
            : "text-[color:var(--fg-faint)] hover:text-[color:var(--fg-muted)]",
        )}
        title="Theater mode (press backtick)"
      >
        Theater
      </button>
    </div>
  );
}
