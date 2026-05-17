"use client";

import { useRouter } from "next/navigation";
import { useEffect } from "react";

/**
 * Server snapshot is freshly fetched on each navigation. To pick up new
 * markdown edits from Claude Code / voice / Syncthing without a manual
 * reload, we poll `router.refresh()` on an interval. Default 5s — controlled
 * by NEXT_PUBLIC_POLL_SECONDS.
 *
 * No network "fetch on focus" library; this is plenty.
 */
export function AutoRefresh() {
  const router = useRouter();
  const secondsStr = process.env.NEXT_PUBLIC_POLL_SECONDS ?? "5";
  const seconds = Math.max(0, parseInt(secondsStr, 10) || 0);

  useEffect(() => {
    if (seconds <= 0) return;
    const id = setInterval(() => router.refresh(), seconds * 1000);
    const onFocus = () => router.refresh();
    window.addEventListener("focus", onFocus);
    return () => {
      clearInterval(id);
      window.removeEventListener("focus", onFocus);
    };
  }, [router, seconds]);

  return null;
}
