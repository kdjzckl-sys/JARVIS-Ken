import { Badge } from "@/components/ui/Badge";
import { PageHeader } from "@/components/ui/PageHeader";
import { listAreas } from "@/lib/data";
import { relativeFromNow } from "@/lib/utils";
import { ArrowRight, Folder } from "lucide-react";
import Link from "next/link";

export default async function AreasPage() {
  const areas = await listAreas();

  return (
    <div className="flex flex-col gap-6">
      <PageHeader
        title="Areas"
        description="Forever-things. Each has a current state and a parking dump for when you step away."
      />

      <ul className="grid grid-cols-1 gap-2 md:grid-cols-2 xl:grid-cols-3">
        {areas.map((a) => (
          <li key={a.slug}>
            <Link
              href={`/areas/${a.slug}`}
              className="group flex items-center justify-between gap-3 rounded-md border border-border bg-bg-surface px-3 py-2.5 transition-colors hover:border-border-strong hover:bg-bg-hover"
            >
              <div className="flex items-center gap-2.5">
                <div className="flex h-7 w-7 items-center justify-center rounded-md bg-bg-elevated text-text-faint group-hover:text-accent">
                  <Folder className="h-3.5 w-3.5" />
                </div>
                <div>
                  <p className="text-[13px] font-medium text-text">
                    {a.displayName}
                  </p>
                  <p className="text-[11px] text-text-faint">
                    {a.lastTouchedAt
                      ? `Touched ${relativeFromNow(a.lastTouchedAt)}`
                      : "Never touched"}
                  </p>
                </div>
              </div>
              <div className="flex items-center gap-2">
                {a.openThreadCount > 0 ? (
                  <Badge tone="accent">{a.openThreadCount} open</Badge>
                ) : null}
                <ArrowRight className="h-3.5 w-3.5 text-text-faint opacity-0 transition-opacity group-hover:opacity-100" />
              </div>
            </Link>
          </li>
        ))}
      </ul>
    </div>
  );
}
