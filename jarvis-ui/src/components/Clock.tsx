"use client";

import { useEffect, useState } from "react";

/**
 * Renders nothing on the server. After hydration the client mounts and
 * starts ticking. This avoids the SSR-vs-client clock-skew hydration
 * mismatch entirely (which is intrinsic to any rendered timestamp).
 */
export function Clock() {
  const [now, setNow] = useState<Date | null>(null);
  useEffect(() => {
    setNow(new Date());
    const id = setInterval(() => setNow(new Date()), 1000);
    return () => clearInterval(id);
  }, []);

  if (!now) {
    // Reserve the same horizontal space so the header doesn't jump on mount.
    return (
      <div
        aria-hidden
        className="flex items-baseline gap-3 font-mono text-[12px] text-transparent"
      >
        <span className="uppercase tracking-[0.18em]">Sat, Jan 1, 2025</span>
        <span>00:00:00</span>
      </div>
    );
  }

  const day = now.toLocaleDateString("en-US", {
    weekday: "short",
    month: "short",
    day: "numeric",
    year: "numeric",
  });
  const time = now.toLocaleTimeString("en-US", {
    hour: "2-digit",
    minute: "2-digit",
    second: "2-digit",
    hour12: false,
  });
  return (
    <div className="flex items-baseline gap-3 font-mono text-[12px] text-[color:var(--fg-muted)]">
      <span className="uppercase tracking-[0.18em] text-[color:var(--fg-faint)]">
        {day}
      </span>
      <span className="text-[color:var(--fg)]">{time}</span>
    </div>
  );
}
