"use client";

// Re-fetches the server render (a GET of the RSC payload) once a minute while
// the tab is visible, and immediately when it comes back into view.

import { useRouter } from "next/navigation";
import { useEffect } from "react";

export default function AutoRefresh({ everyMs = 60_000 }: { everyMs?: number }) {
  const router = useRouter();
  useEffect(() => {
    const tick = () => {
      if (document.visibilityState === "visible") router.refresh();
    };
    const id = setInterval(tick, everyMs);
    document.addEventListener("visibilitychange", tick);
    return () => {
      clearInterval(id);
      document.removeEventListener("visibilitychange", tick);
    };
  }, [router, everyMs]);
  return null;
}
