"use client";

import { useEffect } from "react";
import { useRouter } from "next/navigation";

/**
 * Silent client heartbeat — calls router.refresh() on an interval so the
 * server-rendered page (compass, today's events) doesn't go stale on a
 * long-open tab. Renders nothing. Cheap: re-renders only the route,
 * doesn't reload the browser.
 */
export function Heartbeat({ intervalMs = 5 * 60 * 1000 }: { intervalMs?: number }) {
  const router = useRouter();
  useEffect(() => {
    const id = window.setInterval(() => router.refresh(), intervalMs);
    return () => window.clearInterval(id);
  }, [router, intervalMs]);
  return null;
}
