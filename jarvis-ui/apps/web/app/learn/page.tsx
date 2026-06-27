import { LearnClient } from "@/components/learn/LearnClient";
import { getPlaygroundState } from "@/lib/playground";

export const dynamic = "force-dynamic";

/**
 * /learn — the playground HUD page. A real spaced-repetition drill over the deck
 * (areas/learning/playground/), plus stats + weak spots. The conversational
 * explain/new-topic path stays in the /playground skill.
 */
export default async function LearnPage() {
  const state = await getPlaygroundState();
  return <LearnClient initial={state} />;
}
