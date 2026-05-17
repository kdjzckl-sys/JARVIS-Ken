import { Card, CardBody, CardHeader } from "@/components/ui/Card";
import { EmptyState } from "@/components/ui/EmptyState";
import { Markdown } from "@/components/ui/Markdown";
import { PageHeader } from "@/components/ui/PageHeader";
import { getMemory } from "@/lib/data";
import { relativeFromNow } from "@/lib/utils";

export default async function MemoryPage() {
  const memory = await getMemory();

  return (
    <div className="flex flex-col gap-6">
      <PageHeader
        title="Memory"
        description="Long-term continuity. /wrap appends here when something is worth remembering."
      />

      {!memory ? (
        <EmptyState
          title="No memory written yet."
          description="The starter bullets are in memory.md until the Supabase backing is wired."
        />
      ) : (
        <Card>
          <CardHeader
            title="Body"
            description={`Updated ${relativeFromNow(memory.updatedAt)}.`}
          />
          <CardBody>
            <Markdown>{memory.bodyMd}</Markdown>
          </CardBody>
        </Card>
      )}
    </div>
  );
}
