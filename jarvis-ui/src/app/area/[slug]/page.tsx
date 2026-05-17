import { Panel } from "@/components/Panel";
import { Header } from "@/components/Header";
import { QuickCapture } from "@/components/QuickCapture";
import { Boot } from "@/components/theater/Boot";
import { HudRings } from "@/components/theater/HudRings";
import { AutoRefresh } from "@/components/AutoRefresh";
import { countInboxItems } from "@/lib/vault/drift";
import { getArea, vaultSyncStatus } from "@/lib/vault/parse";
import { formatRelative } from "@/lib/utils";
import { ArrowLeft } from "lucide-react";
import Link from "next/link";
import { notFound } from "next/navigation";

export const dynamic = "force-dynamic";

export default async function AreaDetail({
  params,
}: {
  params: Promise<{ slug: string }>;
}) {
  const { slug } = await params;
  const [area, sync, inboxCount] = await Promise.all([
    getArea(slug),
    vaultSyncStatus(),
    countInboxItems(),
  ]);
  if (!area) notFound();

  return (
    <div className="relative flex h-screen flex-col">
      <HudRings />
      <AutoRefresh />
      <Boot />
      <Header
        syncPath={sync.vaultPath}
        syncReadable={sync.readableNow}
        syncMtime={sync.newestFileMtime}
      />

      <div className="border-b border-[color:var(--line)] bg-[color:var(--bg-1)] px-5 py-2.5">
        <div className="flex items-center justify-between gap-3">
          <div className="flex items-center gap-3">
            <Link
              href="/"
              className="flex items-center gap-1.5 font-mono text-[10.5px] uppercase tracking-[0.18em] text-[color:var(--fg-faint)] hover:text-[color:var(--fg-muted)]"
            >
              <ArrowLeft className="h-3 w-3" />
              Dashboard
            </Link>
            <span className="h-3 w-px bg-[color:var(--line)]" />
            <span className="font-mono text-[10.5px] uppercase tracking-[0.18em] text-[color:var(--fg-faint)]">
              Area
            </span>
            <h1 className="text-[18px] font-semibold tracking-tightest text-[color:var(--fg)]">
              {area.displayName}
            </h1>
          </div>
          <span className="font-mono text-[10.5px] text-[color:var(--fg-faint)]">
            {area.lastTouchedAt
              ? `touched ${formatRelative(area.lastTouchedAt)}`
              : "untouched"}
          </span>
        </div>
      </div>

      <main className="grid flex-1 min-h-0 grid-cols-12 gap-3 overflow-y-auto p-3">
        <div className="col-span-12 lg:col-span-7 flex flex-col gap-3">
          <Panel label="Current state">
            {area.state.currentStateMd ? (
              <div className="md whitespace-pre-wrap">
                {area.state.currentStateMd}
              </div>
            ) : (
              <p className="text-[12.5px] text-[color:var(--fg-faint)]">
                Empty. Fill in <code className="font-mono">state.md</code>.
              </p>
            )}
          </Panel>
          <Panel label="Open threads">
            {area.state.openThreadsMd ? (
              <div className="md whitespace-pre-wrap">
                {area.state.openThreadsMd}
              </div>
            ) : (
              <p className="text-[12.5px] text-[color:var(--fg-faint)]">
                No open threads.
              </p>
            )}
          </Panel>
          <Panel label="Recent context">
            {area.state.recentContextMd ? (
              <div className="md whitespace-pre-wrap">
                {area.state.recentContextMd}
              </div>
            ) : (
              <p className="text-[12.5px] text-[color:var(--fg-faint)]">
                No recent context.
              </p>
            )}
          </Panel>
        </div>

        <div className="col-span-12 lg:col-span-5">
          <Panel
            label="Parked"
            badge={area.parked ? "parked" : undefined}
            meta={
              area.parked?.lastParkedAt ?? (area.parked ? undefined : "active")
            }
          >
            {area.parked ? (
              <div className="md whitespace-pre-wrap">
                {area.parked.bodyMd}
              </div>
            ) : (
              <p className="text-[12.5px] text-[color:var(--fg-muted)]">
                Not parked. Run{" "}
                <code className="font-mono text-[color:var(--fg)]">
                  /park {area.slug}
                </code>{" "}
                in JARVIS when you step away — it closes the background tab so
                this area stops burning attention while it's OFF.
              </p>
            )}
          </Panel>
        </div>
      </main>

      <QuickCapture inboxCount={inboxCount} />
    </div>
  );
}
