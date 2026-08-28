import { DialConsole } from "@/components/dial/DialConsole";

export const dynamic = "force-dynamic";

/**
 * /dial — the Auctus speed-dial console.
 *
 * A POWER dialer: pre-ranked queue, prefetched call script, one-keypress
 * disposition logging. Kenneth initiates every call himself; nothing here dials
 * on its own. The queue is built server-side on each request by
 * /api/dial/queue, so the client holds no stale copy of the pipeline.
 */
export default function DialPage() {
  return <DialConsole />;
}
