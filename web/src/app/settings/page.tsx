import { Badge } from "@/components/ui/Badge";
import { Card, CardBody, CardHeader } from "@/components/ui/Card";
import { PageHeader } from "@/components/ui/PageHeader";
import { Check, X } from "lucide-react";

export default function SettingsPage() {
  const hasUrl = !!process.env.NEXT_PUBLIC_SUPABASE_URL;
  const hasAnon = !!process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY;
  const source = process.env.DATA_SOURCE ?? "mock";

  return (
    <div className="flex flex-col gap-6">
      <PageHeader
        title="Settings"
        description="System status and config. No editing yet — this is a stub."
      />

      <Card>
        <CardHeader title="Data source" />
        <CardBody>
          <div className="flex items-center justify-between">
            <p className="text-sm text-text">
              Reading from:{" "}
              <code className="rounded bg-bg-elevated px-1.5 py-0.5 font-mono text-[12px] text-text">
                {source}
              </code>
            </p>
            <Badge tone={source === "supabase" ? "success" : "warn"}>
              {source === "supabase" ? "Live" : "Stubbed"}
            </Badge>
          </div>
          <p className="mt-2 text-xs text-text-muted">
            Flip via{" "}
            <code className="font-mono text-[11px]">DATA_SOURCE</code> in{" "}
            <code className="font-mono text-[11px]">.env.local</code>.
          </p>
        </CardBody>
      </Card>

      <Card>
        <CardHeader title="Supabase env" />
        <CardBody>
          <ul className="flex flex-col divide-y divide-border">
            <EnvRow name="NEXT_PUBLIC_SUPABASE_URL" present={hasUrl} />
            <EnvRow name="NEXT_PUBLIC_SUPABASE_ANON_KEY" present={hasAnon} />
            <EnvRow
              name="SUPABASE_SERVICE_ROLE_KEY"
              present={!!process.env.SUPABASE_SERVICE_ROLE_KEY}
              hint="server-only; required for writes from RSC actions"
            />
          </ul>
        </CardBody>
      </Card>

      <Card>
        <CardHeader title="AI chat panel" />
        <CardBody>
          <p className="text-sm text-text">
            Reserved slot in the layout. Not wired in v1 — JARVIS conversation
            still happens via Claude Code CLI.
          </p>
          <p className="mt-2 text-xs text-text-muted">
            See{" "}
            <code className="font-mono text-[11px]">
              src/components/layout/ChatSlot.tsx
            </code>{" "}
            when ready to drop the panel in.
          </p>
        </CardBody>
      </Card>
    </div>
  );
}

function EnvRow({
  name,
  present,
  hint,
}: {
  name: string;
  present: boolean;
  hint?: string;
}) {
  return (
    <li className="flex items-center justify-between py-2.5">
      <div>
        <p className="font-mono text-[12px] text-text">{name}</p>
        {hint ? (
          <p className="text-[11px] text-text-faint">{hint}</p>
        ) : null}
      </div>
      {present ? (
        <span className="inline-flex items-center gap-1 text-xs text-success">
          <Check className="h-3.5 w-3.5" /> set
        </span>
      ) : (
        <span className="inline-flex items-center gap-1 text-xs text-text-faint">
          <X className="h-3.5 w-3.5" /> missing
        </span>
      )}
    </li>
  );
}
