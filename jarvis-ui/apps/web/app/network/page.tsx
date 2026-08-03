import { NetworkClient } from "@/components/network/NetworkClient";
import { isDesk } from "@/components/network/desk";
import { readNetwork } from "@/lib/network";

export const dynamic = "force-dynamic";

/**
 * The network CRM cockpit — extro's 1:1 relationship layer and pirate's Hall
 * Street Fund alumni lane, derived from the markdown in `areas/network/`.
 *
 * Server-renders the parsed snapshot so the board paints instantly; NetworkClient
 * then polls and persists decisions through the /api/network routes. The
 * markdown stays the source of truth and this route never writes to it — only
 * `decisions.json` and the append-only `draft-queue.jsonl` are written, and a
 * queued draft is still sent by hand.
 *
 * `?desk=extro|pirate` selects the open desk ON THE SERVER, so a deep link
 * paints the right board on first byte instead of flashing NOW and swapping
 * after hydration. An unrecognized value falls back to NOW rather than
 * rendering nothing — the param comes from a URL and is not trusted.
 */
export default async function NetworkPage({
  searchParams,
}: {
  searchParams: Promise<Record<string, string | string[] | undefined>>;
}) {
  const params = await searchParams;
  const raw = Array.isArray(params.desk) ? params.desk[0] : params.desk;
  const snapshot = await readNetwork();
  return <NetworkClient initial={snapshot} initialDesk={isDesk(raw) ? raw : "now"} />;
}
