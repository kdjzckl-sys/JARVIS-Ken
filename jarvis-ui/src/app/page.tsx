import { AutoRefresh } from "@/components/AutoRefresh";
import { DebugHud } from "@/components/DebugHud";
import { Header } from "@/components/Header";
import { QuickCapture } from "@/components/QuickCapture";
import { AgentStatusOverlay } from "@/components/theater/AgentStatusOverlay";
import { Boot } from "@/components/theater/Boot";
import { HudRings } from "@/components/theater/HudRings";
import { getVaultSnapshot } from "@/lib/vault/snapshot";

export const dynamic = "force-dynamic";

/**
 * Orb-first dashboard. All vault panels (compass, today's contract, blocks,
 * areas, drift) intentionally stripped — the page is now an immersive
 * visualization of JARVIS's live state. Panels live under /operator if you
 * still need the cockpit dashboard (toggle via backtick).
 */
export default async function Dashboard() {
  const snap = await getVaultSnapshot();

  return (
    <div className="relative flex h-screen flex-col">
      <HudRings />
      <AgentStatusOverlay />
      <DebugHud />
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

      {/* No <main> panel grid — orb owns the viewport. */}
      <div className="relative z-10 flex-1 min-h-0" />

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
