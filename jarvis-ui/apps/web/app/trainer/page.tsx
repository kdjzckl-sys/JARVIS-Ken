import { TrainerRange } from "@/components/trainer/TrainerRange";

export const dynamic = "force-dynamic";

/**
 * /trainer — Maverick's Range. The live-rep console for cold calling, with the
 * learning layer alongside it. All state is client-side and streams from
 * /api/trainer/rep, so the page is a thin shell over the range.
 */
export default function TrainerPage() {
  return <TrainerRange />;
}
