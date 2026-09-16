"use client";

import { useEffect, useState } from "react";
import Link from "next/link";

export function Header() {
  const [now, setNow] = useState<Date | null>(null);

  useEffect(() => {
    setNow(new Date());
    const t = window.setInterval(() => setNow(new Date()), 1000);
    return () => window.clearInterval(t);
  }, []);

  const date = now
    ? now
        .toLocaleDateString("en-US", {
          weekday: "short",
          month: "short",
          day: "numeric",
          year: "numeric",
        })
        .toUpperCase()
    : "";
  const time = now
    ? now.toLocaleTimeString("en-US", { hour12: false })
    : "";

  return (
    <header className="relative z-20 flex items-center justify-between px-8 py-4 text-[12px] tracking-wide2 uppercase">
      <div className="text-accent font-medium text-[15px] tracking-wide2">
        JARVIS
      </div>
      <div className="flex items-center gap-6 text-text-dim">
        <Link
          href="/dash"
          className="text-text-dim hover:text-accent transition-colors"
        >
          agents
        </Link>
        <Link
          href="/interview"
          className="text-text-dim hover:text-accent transition-colors"
        >
          interview
        </Link>
        <Link
          href="/network"
          className="text-text-dim hover:text-accent transition-colors"
        >
          network
        </Link>
        <Link
          href="/studio"
          className="text-text-dim hover:text-accent transition-colors"
        >
          studio
        </Link>
        <Link
          href="/trainer"
          className="text-text-dim hover:text-accent transition-colors"
        >
          reps
        </Link>
        <Link
          href="/train"
          className="text-text-dim hover:text-accent transition-colors"
        >
          training
        </Link>
        <span suppressHydrationWarning>{date}</span>
        <span suppressHydrationWarning>{time}</span>
        <span className="flex items-center gap-2">
          <span className="h-1.5 w-1.5 rounded-full bg-accent inline-block" />
          synced
        </span>
        <button
          type="button"
          aria-label="Mute audio"
          className="text-accent hover:text-accent-dim transition-colors"
        >
          ●
        </button>
      </div>
    </header>
  );
}
