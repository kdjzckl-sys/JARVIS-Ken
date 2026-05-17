import { Badge } from "@/components/ui/Badge";
import { Card, CardBody, CardHeader } from "@/components/ui/Card";
import { EmptyState } from "@/components/ui/EmptyState";
import { PageHeader } from "@/components/ui/PageHeader";
import { listDailyNotes, listWeeklyReviews } from "@/lib/data";
import { formatDate } from "@/lib/utils";
import { ArrowRight, NotebookText } from "lucide-react";
import Link from "next/link";

export default async function JournalPage() {
  const [daily, weekly] = await Promise.all([
    listDailyNotes(),
    listWeeklyReviews(),
  ]);

  return (
    <div className="flex flex-col gap-6">
      <PageHeader
        title="Journal"
        description="Daily notes are the work surface. Weekly reviews are the audit."
      />

      <div className="grid grid-cols-1 gap-3 lg:grid-cols-2">
        <Card>
          <CardHeader
            title="Daily notes"
            right={
              daily.length > 0 ? (
                <Badge tone="muted">{daily.length}</Badge>
              ) : null
            }
          />
          <CardBody className="!p-0">
            {daily.length === 0 ? (
              <div className="px-4 py-4">
                <EmptyState
                  title="No daily notes yet."
                  description="/morning creates one for today."
                />
              </div>
            ) : (
              <ul className="flex flex-col divide-y divide-border">
                {daily.slice(0, 30).map((d) => (
                  <li key={d.date}>
                    <Link
                      href={`/journal/daily/${d.date}`}
                      className="group flex items-center justify-between px-4 py-2.5 hover:bg-bg-hover"
                    >
                      <div className="flex items-center gap-2.5">
                        <NotebookText className="h-3.5 w-3.5 text-text-faint" />
                        <span className="text-[13px] text-text">
                          {formatDate(d.date)}
                        </span>
                      </div>
                      <div className="flex items-center gap-2">
                        {d.compassServe ? (
                          <Badge
                            tone={
                              d.compassServe === "yes"
                                ? "success"
                                : d.compassServe === "partial"
                                  ? "warn"
                                  : "danger"
                            }
                          >
                            {d.compassServe}
                          </Badge>
                        ) : null}
                        <ArrowRight className="h-3 w-3 text-text-faint opacity-0 transition-opacity group-hover:opacity-100" />
                      </div>
                    </Link>
                  </li>
                ))}
              </ul>
            )}
          </CardBody>
        </Card>

        <Card>
          <CardHeader
            title="Weekly reviews"
            right={
              weekly.length > 0 ? (
                <Badge tone="muted">{weekly.length}</Badge>
              ) : null
            }
          />
          <CardBody className="!p-0">
            {weekly.length === 0 ? (
              <div className="px-4 py-4">
                <EmptyState
                  title="No weekly reviews yet."
                  description="/weekly on Sunday writes here."
                />
              </div>
            ) : (
              <ul className="flex flex-col divide-y divide-border">
                {weekly.slice(0, 24).map((w) => (
                  <li key={w.isoWeek}>
                    <Link
                      href={`/journal/weekly/${w.isoWeek}`}
                      className="group flex items-center justify-between px-4 py-2.5 hover:bg-bg-hover"
                    >
                      <span className="text-[13px] text-text">
                        {w.isoWeek}
                      </span>
                      <ArrowRight className="h-3 w-3 text-text-faint opacity-0 transition-opacity group-hover:opacity-100" />
                    </Link>
                  </li>
                ))}
              </ul>
            )}
          </CardBody>
        </Card>
      </div>
    </div>
  );
}
