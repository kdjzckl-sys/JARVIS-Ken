import { Card, CardBody, CardHeader } from "@/components/ui/Card";
import { EmptyState } from "@/components/ui/EmptyState";
import { PageHeader } from "@/components/ui/PageHeader";
import { StatBlock } from "@/components/ui/StatBlock";
import { getCadence } from "@/lib/data";
import { formatDate } from "@/lib/utils";

export default async function CadencePage() {
  const cadence = await getCadence();
  const totalHours = cadence
    ? cadence.blocks.reduce((sum, b) => sum + (b.hoursPerWeek || 0), 0)
    : 0;
  const overloaded = totalHours > 70;

  return (
    <div className="flex flex-col gap-6">
      <PageHeader
        title="Cadence"
        description="The block structure that defends the compass. Named, domain-locked."
      />

      {!cadence ? (
        <EmptyState
          title="No cadence written yet."
          description="The cadence reserves the hours. Without it, every week is renegotiated from scratch."
          hint="Fill in areas/cadence.md, or wire your Supabase schema to write here."
        />
      ) : (
        <>
          <div className="grid grid-cols-1 gap-3 md:grid-cols-3">
            <StatBlock
              label="Total hours / week"
              value={totalHours}
              hint={
                overloaded
                  ? "Over 70 — structurally optimistic"
                  : totalHours < 30
                    ? "Under 30 — underbooked or missing blocks"
                    : "Within range"
              }
              tone={overloaded ? "warn" : "default"}
            />
            <StatBlock
              label="Named blocks"
              value={cadence.blocks.length}
              hint="Each defends a compass line"
            />
            <StatBlock
              label="Last edited"
              value={formatDate(cadence.lastEditedAt)}
            />
          </div>

          <Card>
            <CardHeader
              title="Fixed anchors"
              description="Don't move. Train, classes, family, sleep."
            />
            <CardBody>
              <ul className="flex flex-col divide-y divide-border">
                {cadence.anchors.map((a, i) => (
                  <li
                    key={i}
                    className="flex items-center justify-between py-2"
                  >
                    <span className="text-[13px] font-medium text-text">
                      {a.label}
                    </span>
                    <span className="font-mono text-xs text-text-muted">
                      {a.when}
                    </span>
                  </li>
                ))}
              </ul>
            </CardBody>
          </Card>

          <Card>
            <CardHeader
              title="Work blocks"
              description="Domain-locked. What belongs and what doesn't."
            />
            <CardBody className="!p-0">
              <ul className="flex flex-col divide-y divide-border">
                {cadence.blocks.map((b) => (
                  <li key={b.id} className="px-4 py-3">
                    <div className="flex items-baseline justify-between gap-3">
                      <h4 className="text-[13px] font-semibold tracking-tight text-text">
                        {b.name}
                      </h4>
                      <span className="font-mono text-xs text-text-muted">
                        {b.hoursPerWeek}h · {b.when}
                      </span>
                    </div>
                    <p className="mt-1 text-xs text-text-muted">{b.shape}</p>
                    <div className="mt-2 grid grid-cols-1 gap-2 sm:grid-cols-2">
                      <div className="rounded-md border border-border bg-bg-elevated px-2.5 py-1.5">
                        <p className="text-[10.5px] font-medium uppercase tracking-wider text-success">
                          Belongs
                        </p>
                        <p className="mt-0.5 text-xs text-text">{b.belongs}</p>
                      </div>
                      <div className="rounded-md border border-border bg-bg-elevated px-2.5 py-1.5">
                        <p className="text-[10.5px] font-medium uppercase tracking-wider text-danger">
                          Does not
                        </p>
                        <p className="mt-0.5 text-xs text-text">
                          {b.doesNotBelong}
                        </p>
                      </div>
                    </div>
                  </li>
                ))}
              </ul>
            </CardBody>
          </Card>

          <div className="grid grid-cols-1 gap-3 md:grid-cols-2">
            <Card>
              <CardHeader title="Buffer" />
              <CardBody>
                <p className="text-sm text-text">{cadence.bufferWhen}</p>
                <p className="mt-2 text-xs text-text-muted">
                  If a buffer is empty, it&apos;s empty. Don&apos;t fill it.
                </p>
              </CardBody>
            </Card>
            <Card>
              <CardHeader title="Off-hours" />
              <CardBody>
                <p className="text-sm text-text">{cadence.offHours}</p>
                <p className="mt-2 text-xs text-text-muted">
                  Not work, full stop.
                </p>
              </CardBody>
            </Card>
          </div>
        </>
      )}
    </div>
  );
}
