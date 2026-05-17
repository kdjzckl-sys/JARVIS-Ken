import { Badge } from "@/components/ui/Badge";
import { Card, CardBody, CardHeader } from "@/components/ui/Card";
import { PageHeader } from "@/components/ui/PageHeader";
import { getDecision } from "@/lib/data";
import { formatDate } from "@/lib/utils";
import { ArrowLeft } from "lucide-react";
import Link from "next/link";
import { notFound } from "next/navigation";

const SECTIONS: { key: string; label: string }[] = [
  { key: "theCall", label: "The call" },
  { key: "options", label: "Options considered" },
  { key: "costsBuys", label: "Costs / buys" },
  { key: "gutKenneth", label: "Gut — Kenneth" },
  { key: "gutJarvis", label: "Gut — JARVIS" },
  { key: "theChoice", label: "The choice" },
  { key: "whatWouldChangeOurMind", label: "What would change our mind" },
];

export default async function DecisionDetailPage({
  params,
}: {
  params: Promise<{ slug: string }>;
}) {
  const { slug } = await params;
  const decision = await getDecision(slug);
  if (!decision) notFound();

  return (
    <div className="flex flex-col gap-6">
      <Link
        href="/decisions"
        className="inline-flex items-center gap-1.5 text-xs text-text-muted hover:text-text"
      >
        <ArrowLeft className="h-3 w-3" />
        All decisions
      </Link>

      <PageHeader
        title={decision.topic}
        description={
          <span className="font-mono text-xs text-text-faint">
            {decision.slug} · {formatDate(decision.date)}
          </span>
        }
        right={
          <Badge tone={decision.status === "decided" ? "success" : "warn"}>
            {decision.status}
          </Badge>
        }
      />

      {decision.supersedesSlug ? (
        <div className="rounded-md border border-warn/40 bg-warn/10 px-3 py-2 text-xs text-warn">
          Supersedes{" "}
          <Link
            href={`/decisions/${decision.supersedesSlug}`}
            className="font-mono underline"
          >
            {decision.supersedesSlug}
          </Link>
          .
        </div>
      ) : null}

      <div className="flex flex-col gap-3">
        {SECTIONS.map((s) => (
          <Card key={s.key}>
            <CardHeader title={s.label} />
            <CardBody>
              <p className="whitespace-pre-wrap text-sm leading-relaxed text-text">
                {(decision as unknown as Record<string, string>)[s.key] || (
                  <span className="text-text-faint">Not filled in.</span>
                )}
              </p>
            </CardBody>
          </Card>
        ))}
      </div>
    </div>
  );
}
