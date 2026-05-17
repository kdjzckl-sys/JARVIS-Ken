import { Badge } from "@/components/ui/Badge";
import { EmptyState } from "@/components/ui/EmptyState";
import { PageHeader } from "@/components/ui/PageHeader";
import { listDecisions } from "@/lib/data";
import { formatDate } from "@/lib/utils";
import { ArrowRight, GitBranch } from "lucide-react";
import Link from "next/link";

export default async function DecisionsPage() {
  const decisions = await listDecisions();

  return (
    <div className="flex flex-col gap-6">
      <PageHeader
        title="Decisions"
        description="Append-only. Never edited retroactively — a new decision supersedes the prior one."
        right={
          decisions.length > 0 ? (
            <Badge tone="muted">{decisions.length} total</Badge>
          ) : null
        }
      />

      {decisions.length === 0 ? (
        <EmptyState
          title="No decisions logged yet."
          description="Use /decide [topic] in JARVIS to walk through a call. The web app reads — it doesn't author."
          hint="A decision file captures the call, the options, both guts, the choice, and what would change our mind."
        />
      ) : (
        <ul className="flex flex-col divide-y divide-border rounded-lg border border-border bg-bg-surface">
          {decisions.map((d) => (
            <li key={d.slug}>
              <Link
                href={`/decisions/${d.slug}`}
                className="group flex items-center justify-between gap-3 px-4 py-3 hover:bg-bg-hover"
              >
                <div className="flex items-start gap-3">
                  <div className="mt-0.5 flex h-7 w-7 items-center justify-center rounded-md bg-bg-elevated text-text-faint group-hover:text-accent">
                    <GitBranch className="h-3.5 w-3.5" />
                  </div>
                  <div>
                    <p className="text-[13px] font-medium text-text">
                      {d.topic}
                    </p>
                    <p className="text-[11px] text-text-faint">
                      {formatDate(d.date)} ·{" "}
                      <span className="font-mono">{d.slug}</span>
                    </p>
                  </div>
                </div>
                <div className="flex items-center gap-2">
                  <Badge tone={d.status === "decided" ? "success" : "warn"}>
                    {d.status}
                  </Badge>
                  <ArrowRight className="h-3.5 w-3.5 text-text-faint opacity-0 transition-opacity group-hover:opacity-100" />
                </div>
              </Link>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}
