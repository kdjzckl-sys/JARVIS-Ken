import { Badge } from "@/components/ui/Badge";
import { Card, CardBody, CardHeader } from "@/components/ui/Card";
import { Markdown } from "@/components/ui/Markdown";
import { PageHeader } from "@/components/ui/PageHeader";
import { getDailyNote } from "@/lib/data";
import { formatDate } from "@/lib/utils";
import { ArrowLeft } from "lucide-react";
import Link from "next/link";
import { notFound } from "next/navigation";

export default async function DailyNotePage({
  params,
}: {
  params: Promise<{ date: string }>;
}) {
  const { date } = await params;
  const note = await getDailyNote(date);
  if (!note) notFound();

  return (
    <div className="flex flex-col gap-6">
      <Link
        href="/journal"
        className="inline-flex items-center gap-1.5 text-xs text-text-muted hover:text-text"
      >
        <ArrowLeft className="h-3 w-3" />
        Journal
      </Link>

      <PageHeader
        title={formatDate(note.date)}
        description="Daily note."
        right={
          note.compassServe ? (
            <Badge
              tone={
                note.compassServe === "yes"
                  ? "success"
                  : note.compassServe === "partial"
                    ? "warn"
                    : "danger"
              }
            >
              compass-serve: {note.compassServe}
            </Badge>
          ) : null
        }
      />

      {note.top3.length > 0 ? (
        <Card>
          <CardHeader title="Top 3" />
          <CardBody>
            <ol className="flex flex-col gap-2">
              {note.top3.map((t, i) => (
                <li
                  key={i}
                  className="flex gap-3 rounded-md border border-border bg-bg-elevated px-3 py-2"
                >
                  <span className="font-mono text-xs text-accent">
                    {i + 1}
                  </span>
                  <span className="text-[13px] text-text">{t}</span>
                </li>
              ))}
            </ol>
          </CardBody>
        </Card>
      ) : null}

      <Card>
        <CardHeader title="Note" />
        <CardBody>
          <Markdown>{note.bodyMd}</Markdown>
        </CardBody>
      </Card>
    </div>
  );
}
