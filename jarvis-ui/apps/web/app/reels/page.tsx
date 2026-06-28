import { ReelsClient } from "@/components/reels/ReelsClient";
import { listReels } from "@/lib/reels";

export const dynamic = "force-dynamic";

/**
 * /reels — the reel-factory review pane (slice #4). Overnight, drafting agents
 * write a spec.json per reel and the Remotion renderer (repo-root jarvis-reels/)
 * turns each into reel.mp4. Kenneth watches here, then Approves or sends
 * Feedback (which re-queues the reel to the drafting agent). Publishing is
 * semi-manual — Approve reveals a handoff (LinkedIn composer / MP4 download /
 * phone QR), never an auto-post.
 */
export default async function ReelsPage() {
  const reels = await listReels();
  return <ReelsClient initial={reels} />;
}
