import { Badge } from "@/components/ui/Badge";
import { Card, CardBody, CardHeader } from "@/components/ui/Card";
import { EmptyState } from "@/components/ui/EmptyState";
import { PageHeader } from "@/components/ui/PageHeader";
import { StatBlock } from "@/components/ui/StatBlock";
import { getDashboardSnapshot } from "@/lib/data";
import { ArrowRight, Compass as CompassIcon, Inbox, Target } from "lucide-react";
import Link from "next/link";

export default async function DashboardPage() {
  const snap = await getDashboardSnapshot();
  const compassTone =
    snap.daysSinceCompassRefresh == null
      ? "warn"
      : snap.daysSinceCompassRefresh > 90
        ? "danger"
        : snap.daysSinceCompassRefresh > 75
          ? "warn"
          : "default";

  return (
    <div className="flex flex-col gap-6">
      <PageHeader
        title="Dashboard"
        description="One-screen view of the day, the bet, and what's running in the background."
      />

      <section className="grid grid-cols-1 gap-3 md:grid-cols-3">
        <StatBlock
          label="Compass refresh"
          value={
            snap.daysSinceCompassRefresh == null
              ? "Not set"
              : `${snap.daysSinceCompassRefresh}d ago`
          }
          hint={
            snap.compass
              ? `Next due ${new Date(snap.compass.nextRefreshDueAt).toLocaleDateString()}`
              : "Run /compass refresh this weekend"
          }
          tone={compassTone}
        />
        <StatBlock
          label="Inbox"
          value={snap.inboxCount}
          hint={
            snap.inboxCount === 0
              ? "Empty — capture freely"
              : "Route via /capture or /morning"
          }
        />
        <StatBlock
          label="Open loops"
          value={snap.openLoops.length}
          hint="Across all areas"
        />
      </section>

      <section className="grid grid-cols-1 gap-3 lg:grid-cols-2">
        <Card>
          <CardHeader
            title="Today"
            right={
              snap.today ? (
                <Badge tone="accent">{snap.today.on.length} ON</Badge>
              ) : (
                <Badge tone="muted">No contract</Badge>
              )
            }
          />
          <CardBody>
            {snap.today ? (
              <ul className="flex flex-col gap-2">
                {snap.today.on.map((row) => (
                  <li
                    key={row.areaSlug}
                    className="flex items-start justify-between gap-3 rounded-md border border-border bg-bg-elevated px-3 py-2"
                  >
                    <div>
                      <p className="text-[13px] font-medium text-text">
                        {row.areaSlug}
                      </p>
                      <p className="text-xs text-text-muted">{row.outcome}</p>
                    </div>
                    <Target className="h-4 w-4 text-text-faint" />
                  </li>
                ))}
              </ul>
            ) : (
              <EmptyState
                title="No focus contract yet."
                description="Generate one with /morning or /focus."
                hint="JARVIS owns attention state — start the day with a contract."
                action={
                  <Link
                    href="/today"
                    className="inline-flex items-center gap-1 text-xs text-accent hover:text-accent-hover"
                  >
                    Open Today <ArrowRight className="h-3 w-3" />
                  </Link>
                }
              />
            )}
          </CardBody>
        </Card>

        <Card>
          <CardHeader
            title="The bet"
            right={<Badge tone="muted">Compass</Badge>}
          />
          <CardBody>
            {snap.compass ? (
              <div className="space-y-2">
                <p className="text-sm text-text">{snap.compass.theBet}</p>
                <p className="text-xs text-text-muted">
                  Refreshed{" "}
                  {new Date(snap.compass.refreshedAt).toLocaleDateString()} ·{" "}
                  {snap.compass.quarter}
                </p>
              </div>
            ) : (
              <EmptyState
                title="No compass yet."
                description="Sacred. Only /compass refresh writes this."
                hint="Saturday morning, 9:00 AM. 60–90 minutes. Don't phone it in."
                action={
                  <Link
                    href="/compass"
                    className="inline-flex items-center gap-1 text-xs text-accent hover:text-accent-hover"
                  >
                    Open Compass <ArrowRight className="h-3 w-3" />
                  </Link>
                }
              />
            )}
          </CardBody>
        </Card>
      </section>

      <section className="grid grid-cols-1 gap-3 lg:grid-cols-2">
        <Card>
          <CardHeader
            title="Open loops"
            right={
              <Link
                href="/areas"
                className="inline-flex items-center gap-1 text-xs text-accent hover:text-accent-hover"
              >
                All areas <ArrowRight className="h-3 w-3" />
              </Link>
            }
          />
          <CardBody>
            {snap.openLoops.length === 0 ? (
              <p className="text-xs text-text-muted">
                Nothing flagged across areas.
              </p>
            ) : (
              <ul className="flex flex-col divide-y divide-border">
                {snap.openLoops.map((loop, i) => (
                  <li
                    key={i}
                    className="flex items-center justify-between py-2"
                  >
                    <span className="text-[13px] text-text">{loop.text}</span>
                    <Link
                      href={`/areas/${loop.areaSlug}`}
                      className="font-mono text-[11px] text-text-faint hover:text-accent"
                    >
                      {loop.areaSlug}
                    </Link>
                  </li>
                ))}
              </ul>
            )}
          </CardBody>
        </Card>

        <Card>
          <CardHeader
            title="Recent decisions"
            right={
              <Link
                href="/decisions"
                className="inline-flex items-center gap-1 text-xs text-accent hover:text-accent-hover"
              >
                All <ArrowRight className="h-3 w-3" />
              </Link>
            }
          />
          <CardBody>
            {snap.recentDecisions.length === 0 ? (
              <EmptyState
                title="No decisions logged yet."
                description="Use /decide [topic] in JARVIS to capture one."
                hint="Decisions are append-only — superseded, never edited."
              />
            ) : (
              <ul className="flex flex-col divide-y divide-border">
                {snap.recentDecisions.map((d) => (
                  <li
                    key={d.slug}
                    className="flex items-center justify-between gap-3 py-2"
                  >
                    <div>
                      <p className="text-[13px] font-medium text-text">
                        {d.topic}
                      </p>
                      <p className="text-xs text-text-faint">{d.date}</p>
                    </div>
                    <Badge tone={d.status === "decided" ? "success" : "warn"}>
                      {d.status}
                    </Badge>
                  </li>
                ))}
              </ul>
            )}
          </CardBody>
        </Card>
      </section>

      <section className="grid grid-cols-1 gap-3 md:grid-cols-3">
        <QuickAction
          href="/inbox"
          icon={<Inbox className="h-4 w-4" />}
          title="Quick capture"
          description="Dump a thought. Route it later."
        />
        <QuickAction
          href="/compass"
          icon={<CompassIcon className="h-4 w-4" />}
          title="Read the compass"
          description="The bet, the non-negotiables, the 90-day signals."
        />
        <QuickAction
          href="/today"
          icon={<Target className="h-4 w-4" />}
          title="Today's contract"
          description="What's ON, what's OFF, and when it comes back."
        />
      </section>
    </div>
  );
}

function QuickAction({
  href,
  icon,
  title,
  description,
}: {
  href: string;
  icon: React.ReactNode;
  title: string;
  description: string;
}) {
  return (
    <Link
      href={href}
      className="group flex items-start gap-3 rounded-lg border border-border bg-bg-surface px-4 py-3 transition-colors hover:border-border-strong hover:bg-bg-hover"
    >
      <div className="mt-0.5 flex h-6 w-6 items-center justify-center rounded-md bg-bg-elevated text-text-faint group-hover:text-accent">
        {icon}
      </div>
      <div>
        <p className="text-[13px] font-medium text-text">{title}</p>
        <p className="text-xs text-text-muted">{description}</p>
      </div>
    </Link>
  );
}
