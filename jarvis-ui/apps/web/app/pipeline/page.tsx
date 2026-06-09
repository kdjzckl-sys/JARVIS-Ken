import { PipelineClient } from "@/components/pipeline/PipelineClient";
import { readAllDeals } from "@/lib/deals";

export const dynamic = "force-dynamic";

/**
 * Interactive sales pipeline — Lambo's two funnels (Auctus B2B + D2D field
 * sales) as draggable Kanban boards. Server-renders the current deal store so
 * the board paints instantly; PipelineClient then polls and persists edits
 * through the /api/lambo routes.
 */
export default async function PipelinePage() {
  const pipelines = await readAllDeals();
  return <PipelineClient initial={pipelines} />;
}
