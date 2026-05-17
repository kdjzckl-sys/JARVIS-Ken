import { CaptureForm } from "@/components/inbox/CaptureForm";
import { Badge } from "@/components/ui/Badge";
import { Card, CardBody, CardHeader } from "@/components/ui/Card";
import { EmptyState } from "@/components/ui/EmptyState";
import { PageHeader } from "@/components/ui/PageHeader";
import { listInbox } from "@/lib/data";
import type { InboxItem } from "@/lib/data/types";
import { relativeFromNow } from "@/lib/utils";

const CLASSIFICATION_TONE: Record<
  InboxItem["classification"],
  "default" | "accent" | "success" | "warn" | "danger" | "muted"
> = {
  task: "warn",
  idea: "accent",
  person: "success",
  decision: "danger",
  link: "default",
  unknown: "muted",
};

export default async function InboxPage() {
  const items = await listInbox();

  return (
    <div className="flex flex-col gap-6">
      <PageHeader
        title="Inbox"
        description="Throw-anything-here dump. /morning routes it; /capture appends with a note."
        right={
          items.length === 0 ? (
            <Badge tone="muted">Empty</Badge>
          ) : (
            <Badge tone="accent">{items.length} items</Badge>
          )
        }
      />

      <Card>
        <CardHeader title="Quick capture" />
        <CardBody>
          <CaptureForm />
        </CardBody>
      </Card>

      <Card>
        <CardHeader
          title="Items"
          description="Route via /morning in JARVIS, or process here when wired up."
        />
        <CardBody className="!p-0">
          {items.length === 0 ? (
            <div className="px-4 py-4">
              <EmptyState
                title="Inbox is empty."
                description="Capture freely above. Don't worry about classification — that's /morning's job."
              />
            </div>
          ) : (
            <ul className="flex flex-col divide-y divide-border">
              {items.map((item) => (
                <li
                  key={item.id}
                  className="flex items-start gap-3 px-4 py-3"
                >
                  <Badge tone={CLASSIFICATION_TONE[item.classification]}>
                    {item.classification}
                  </Badge>
                  <div className="flex-1">
                    <p className="text-[13px] text-text">{item.text}</p>
                    <p className="mt-0.5 text-[11px] text-text-faint">
                      {relativeFromNow(item.createdAt)}
                      {item.routedTo ? ` · → ${item.routedTo}` : ""}
                    </p>
                  </div>
                </li>
              ))}
            </ul>
          )}
        </CardBody>
      </Card>
    </div>
  );
}
