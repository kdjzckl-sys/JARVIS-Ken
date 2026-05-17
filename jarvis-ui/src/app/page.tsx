import { AutoRefresh } from "@/components/AutoRefresh";
import { Header } from "@/components/Header";
import { QuickCapture } from "@/components/QuickCapture";
import { AgentStatusOverlay } from "@/components/theater/AgentStatusOverlay";
import { Boot } from "@/components/theater/Boot";
import { HudRings } from "@/components/theater/HudRings";
import { AreasPanel } from "@/components/panels/AreasPanel";
import { BlocksPanel } from "@/components/panels/BlocksPanel";
import { CompassPanel } from "@/components/panels/CompassPanel";
import { DriftPanel } from "@/components/panels/DriftPanel";
import { TodayPanel } from "@/components/panels/TodayPanel";
import { getVaultSnapshot } from "@/lib/vault/snapshot";

export const dynamic = "force-dynamic";

export default async function Dashboard() {
  const snap = await getVaultSnapshot();

  return (
    <div className="relative flex h-screen flex-col">
      <HudRings />
      <AgentStatusOverlay />
      <AutoRefresh />
      <Boot />
      <Header
        syncPath={snap.syncStatus.vaultPath}
        syncReadable={snap.syncStatus.readableNow}
        syncMtime={snap.syncStatus.newestFileMtime}
      />

      {!snap.syncStatus.readableNow ? (
        <SetupBanner path={snap.syncStatus.vaultPath} />
      ) : null}

      <main className="relative z-10 grid flex-1 min-h-0 grid-cols-12 grid-rows-[1fr_1fr_auto] gap-3 overflow-hidden p-3">
        <div className="col-span-12 lg:col-span-5">
          <CompassPanel compass={snap.compass} />
        </div>
        <div className="col-span-12 lg:col-span-7">
          <TodayPanel contract={snap.today} />
        </div>
        <div className="col-span-12 lg:col-span-5">
          <BlocksPanel blocks={snap.todayBlocks} />
        </div>
        <div className="col-span-12 lg:col-span-7">
          <AreasPanel areas={snap.areas} contract={snap.today} />
        </div>
        <div className="col-span-12 row-start-3">
          <DriftPanel drift={snap.drift} />
        </div>
      </main>

      <QuickCapture inboxCount={snap.inboxCount} />
    </div>
  );
}

function SetupBanner({ path }: { path: string }) {
  return (
    <div className="border-b border-[color:var(--bad)]/40 bg-[color:var(--bad)]/10 px-5 py-2">
      <p className="text-[12px] text-[color:var(--bad)]">
        Vault unreachable at <code className="font-mono">{path}</code>. Set{" "}
        <code className="font-mono">VAULT_PATH</code> in{" "}
        <code className="font-mono">.env.local</code> and restart the dev
        server.
      </p>
    </div>
  );
}
