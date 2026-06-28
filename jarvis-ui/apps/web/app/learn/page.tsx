import { LearnClient } from "@/components/learn/LearnClient";
import { getPlaygroundState } from "@/lib/playground";

export const dynamic = "force-dynamic";

/**
 * /learn — the playground HUD. A multi-track, skill-tree drill over the deck
 * (areas/learning/playground/). Pick any subject, watch sub-skills light up as
 * you master them, drill what's due. Progress, not points — no XP, no mascot.
 * The conversational explain / new-topic path stays in the /playground skill.
 */
export default async function LearnPage() {
  const state = await getPlaygroundState();
  return <LearnClient initial={state} />;
}
