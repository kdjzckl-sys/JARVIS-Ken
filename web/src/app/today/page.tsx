import { Badge } from "@/components/ui/Badge";
import { Card, CardBody, CardHeader } from "@/components/ui/Card";
import { EmptyState } from "@/components/ui/EmptyState";
import { PageHeader } from "@/components/ui/PageHeader";
import { getTodayFocusContract } from "@/lib/data";
import { formatDate } from "@/lib/utils";
import { Clock } from "lucide-react";

export default async function TodayPage() {
  const contract = await getTodayFocusContract();

  return (
    <div className="flex flex-col gap-6">
      <PageHeader
        title="Today"
        description={
          contract
            ? `Focus contract for ${formatDate(contract.date)}.`
            : "No contract yet. JARVIS generates one via /focus or /morning."
        }
        right={
          contract ? (
            <Badge tone="accent">
              {contract.on.length} ON · {contract.off.length} OFF
            </Badge>
          ) : (
            <Badge tone="muted">No contract</Badge>
          )
        }
      />

      {!contract ? (
        <EmptyState
          title="No focus contract for today."
          description="Run /morning or /focus in JARVIS. The web app reads the contract — it doesn't author it."
          hint="The rule: if you sit down to work without a contract, you're improvising. Improvising on hard weeks is how the compass drifts."
        />
      ) : (
        <div className="grid grid-cols-1 gap-3 lg:grid-cols-2">
          <Card>
            <CardHeader title="ON today" />
            <CardBody>
              <ul className="flex flex-col gap-2">
                {contract.on.map((row) => (
                  <li
                    key={row.areaSlug}
                    className="rounded-md border border-border bg-bg-elevated px-3 py-2"
                  >
                    <p className="text-[13px] font-medium text-text">
                      {row.areaSlug}
                    </p>
                    <p className="mt-0.5 text-xs text-text-muted">
                      {row.outcome}
                    </p>
                  </li>
                ))}
              </ul>
            </CardBody>
          </Card>

          <Card>
            <CardHeader
              title="OFF today"
              description="Every one has a return date. Vague parking doesn't close the loop."
            />
            <CardBody>
              <ul className="flex flex-col divide-y divide-border">
                {contract.off.map((row) => (
                  <li
                    key={row.areaSlug}
                    className="flex items-center justify-between py-2"
                  >
                    <span className="text-[13px] text-text">
                      {row.areaSlug}
                    </span>
                    <span className="flex items-center gap-1.5 font-mono text-xs text-text-muted">
                      <Clock className="h-3 w-3" />
                      returns {formatDate(row.returnsAt)}
                    </span>
                  </li>
                ))}
              </ul>
            </CardBody>
          </Card>
        </div>
      )}

      <Card>
        <CardHeader title="The rule" />
        <CardBody>
          <p className="text-sm text-text-muted">
            If your brain brings up an{" "}
            <span className="text-text">OFF</span> item, you open this file,
            confirm it&apos;s parked, and let it go. Don&apos;t negotiate with the
            background tabs.
          </p>
        </CardBody>
      </Card>
    </div>
  );
}
