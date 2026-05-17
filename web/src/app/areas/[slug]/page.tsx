import { Badge } from "@/components/ui/Badge";
import { Card, CardBody, CardHeader } from "@/components/ui/Card";
import { EmptyState } from "@/components/ui/EmptyState";
import { Markdown } from "@/components/ui/Markdown";
import { PageHeader } from "@/components/ui/PageHeader";
import { getArea } from "@/lib/data";
import type { AreaSlug } from "@/lib/data/types";
import { formatDate, relativeFromNow } from "@/lib/utils";
import { ArrowLeft } from "lucide-react";
import Link from "next/link";
import { notFound } from "next/navigation";

export default async function AreaPage({
  params,
}: {
  params: Promise<{ slug: string }>;
}) {
  const { slug } = await params;
  const area = await getArea(slug as AreaSlug);
  if (!area) notFound();

  return (
    <div className="flex flex-col gap-6">
      <Link
        href="/areas"
        className="inline-flex items-center gap-1.5 text-xs text-text-muted hover:text-text"
      >
        <ArrowLeft className="h-3 w-3" />
        All areas
      </Link>

      <PageHeader
        title={area.displayName}
        description={
          area.lastTouchedAt
            ? `Last touched ${relativeFromNow(area.lastTouchedAt)}.`
            : "Not touched yet."
        }
        right={
          area.openThreadCount > 0 ? (
            <Badge tone="accent">{area.openThreadCount} open threads</Badge>
          ) : (
            <Badge tone="muted">No open threads</Badge>
          )
        }
      />

      <div className="grid grid-cols-1 gap-3 lg:grid-cols-3">
        <div className="flex flex-col gap-3 lg:col-span-2">
          <Card>
            <CardHeader title="Current state" />
            <CardBody>
              {area.state.currentStateMd ? (
                <Markdown>{area.state.currentStateMd}</Markdown>
              ) : (
                <p className="text-xs text-text-faint">
                  Empty. Fill in <code className="font-mono">state.md</code> or
                  write via Supabase.
                </p>
              )}
            </CardBody>
          </Card>

          <Card>
            <CardHeader
              title="Open threads"
              description="Mid-thoughts that aren't tasks yet."
            />
            <CardBody>
              {area.state.openThreads.length === 0 ? (
                <p className="text-xs text-text-muted">No open threads.</p>
              ) : (
                <ul className="flex flex-col divide-y divide-border">
                  {area.state.openThreads.map((t) => (
                    <li
                      key={t.id}
                      className="flex items-center justify-between py-2"
                    >
                      <span className="text-[13px] text-text">{t.text}</span>
                      <span className="font-mono text-[11px] text-text-faint">
                        {formatDate(t.createdAt)}
                      </span>
                    </li>
                  ))}
                </ul>
              )}
            </CardBody>
          </Card>

          <Card>
            <CardHeader title="Recent context" />
            <CardBody>
              {area.state.recentContextMd ? (
                <Markdown>{area.state.recentContextMd}</Markdown>
              ) : (
                <p className="text-xs text-text-faint">No recent context.</p>
              )}
            </CardBody>
          </Card>
        </div>

        <div className="flex flex-col gap-3">
          <Card>
            <CardHeader
              title="Parked"
              description={
                area.parked
                  ? `Last parked ${formatDate(area.parked.lastParkedAt)}.`
                  : "Never parked."
              }
              right={
                area.parked ? (
                  <Badge tone="warn">Parked</Badge>
                ) : (
                  <Badge tone="muted">Active</Badge>
                )
              }
            />
            <CardBody>
              {area.parked ? (
                <Markdown>{area.parked.bodyMd}</Markdown>
              ) : (
                <EmptyState
                  title="No parked context."
                  description="Run /park in JARVIS when you step away. It closes the background tab so this area isn't burning attention while it's OFF."
                />
              )}
            </CardBody>
          </Card>
        </div>
      </div>
    </div>
  );
}
