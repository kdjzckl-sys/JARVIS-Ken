import { Card, CardBody, CardHeader } from "@/components/ui/Card";
import { Markdown } from "@/components/ui/Markdown";
import { PageHeader } from "@/components/ui/PageHeader";
import { getWeeklyReview } from "@/lib/data";
import { formatDate } from "@/lib/utils";
import { ArrowLeft } from "lucide-react";
import Link from "next/link";
import { notFound } from "next/navigation";

export default async function WeeklyReviewPage({
  params,
}: {
  params: Promise<{ isoweek: string }>;
}) {
  const { isoweek } = await params;
  const review = await getWeeklyReview(isoweek);
  if (!review) notFound();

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
        title={review.isoWeek}
        description={`Weekly review, written ${formatDate(review.createdAt)}.`}
      />

      <Card>
        <CardHeader title="Review" />
        <CardBody>
          <Markdown>{review.bodyMd}</Markdown>
        </CardBody>
      </Card>
    </div>
  );
}
