"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import type { ReactNode } from "react";

const HOME_LINKS = [
  { href: "/dash", label: "agents" },
  { href: "/interview", label: "interview" },
  { href: "/network", label: "network" },
  { href: "/studio", label: "studio" },
  { href: "/trainer", label: "reps" },
  { href: "/train", label: "training" },
];

/** Home renders the defaults. An OS bridge swaps the brand for its codename
 *  and the nav for its sibling bridges; clock + sync stay identical. */
export function Header({
  brand,
  links = HOME_LINKS,
}: {
  brand?: ReactNode;
  links?: { href: string; label: string }[];
} = {}) {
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
        {brand ?? "JARVIS"}
      </div>
      <div className="flex items-center gap-6 text-text-dim">
        {links.map((l) => (
          <Link
            key={l.href}
            href={l.href}
            className="text-text-dim hover:text-accent transition-colors"
          >
            {l.label}
          </Link>
        ))}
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
