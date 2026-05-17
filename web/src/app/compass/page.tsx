import { Badge } from "@/components/ui/Badge";
import { Card, CardBody, CardHeader } from "@/components/ui/Card";
import { EmptyState } from "@/components/ui/EmptyState";
import { PageHeader } from "@/components/ui/PageHeader";
import { getCompass } from "@/lib/data";
import { formatDate, relativeFromNow } from "@/lib/utils";
import { Lock } from "lucide-react";

const SECTIONS: { key: keyof CompassFields; title: string; description: string }[] = [
  {
    key: "theBet",
    title: "The bet",
    description: "One sentence. The 18-month wager.",
  },
  {
    key: "thisWorked",
    title: "What \"this worked\" looks like",
    description: "Specific by the date 18 months out.",
  },
  {
    key: "walkingToward",
    title: "Who I'm walking toward",
    description: "The version of me this makes real.",
  },
  {
    key: "walkingAway",
    title: "Who I'm walking away from",
    description: "The seductive-but-wrong path.",
  },
  {
    key: "refuseToTrade",
    title: "What I refuse to trade",
    description: "Real lines. Checkable.",
  },
];

type CompassFields = {
  theBet: string;
  thisWorked: string;
  walkingToward: string;
  walkingAway: string;
  refuseToTrade: string;
};

export default async function CompassPage() {
  const compass = await getCompass();

  return (
    <div className="flex flex-col gap-6">
      <PageHeader
        title="Compass"
        description="The purpose layer. Refreshed quarterly. Sacred — only /compass refresh writes here."
        right={
          compass ? (
            <Badge tone="accent">{compass.quarter}</Badge>
          ) : (
            <Badge tone="warn">Not set</Badge>
          )
        }
      />

      <div className="rounded-md border border-border bg-bg-surface/60 px-4 py-2.5">
        <p className="flex items-center gap-2 text-xs text-text-muted">
          <Lock className="h-3.5 w-3.5 text-text-faint" />
          Read-only. Run{" "}
          <code className="rounded bg-bg-elevated px-1 py-0.5 font-mono text-[11px] text-text">
            /compass refresh
          </code>{" "}
          in JARVIS to edit. The web app never authors the compass.
        </p>
      </div>

      {!compass ? (
        <EmptyState
          title="No compass written yet."
          description="The compass is the load-bearing layer. The cadence, the daily contract, the weekly review — all judged against it."
          hint="Saturday morning. 60–90 minutes. Don't phone it in."
        />
      ) : (
        <>
          <div className="grid grid-cols-1 gap-3 md:grid-cols-3">
            <Stat label="Refreshed" value={formatDate(compass.refreshedAt)} />
            <Stat label="Age" value={relativeFromNow(compass.refreshedAt)} />
            <Stat
              label="Next refresh due"
              value={formatDate(compass.nextRefreshDueAt)}
            />
          </div>

          {SECTIONS.map((section) => (
            <Card key={section.key}>
              <CardHeader
                title={section.title}
                description={section.description}
              />
              <CardBody>
                <p className="text-sm leading-relaxed text-text">
                  {compass[section.key] || (
                    <span className="text-text-faint">
                      Not filled in.
                    </span>
                  )}
                </p>
              </CardBody>
            </Card>
          ))}

          <Card>
            <CardHeader
              title="Three things, true in 90 days"
              description="If these aren't true, you've drifted."
            />
            <CardBody>
              <ol className="flex flex-col gap-2">
                {compass.threeThings90d.map((item, i) => (
                  <li
                    key={i}
                    className="flex gap-3 rounded-md border border-border bg-bg-elevated px-3 py-2"
                  >
                    <span className="font-mono text-xs text-accent">
                      {i + 1}
                    </span>
                    <span className="text-[13px] text-text">{item}</span>
                  </li>
                ))}
              </ol>
            </CardBody>
          </Card>
        </>
      )}
    </div>
  );
}

function Stat({ label, value }: { label: string; value: string }) {
  return (
    <div className="rounded-md border border-border bg-bg-surface px-3 py-2">
      <p className="text-[10.5px] font-medium uppercase tracking-wider text-text-faint">
        {label}
      </p>
      <p className="mt-0.5 text-[13px] text-text">{value}</p>
    </div>
  );
}
