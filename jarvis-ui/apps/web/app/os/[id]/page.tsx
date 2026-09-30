import Link from "next/link";
import { notFound, redirect } from "next/navigation";
import type { CSSProperties } from "react";
import { getCodenames, getOs, isOsId, northStarNow, OS_IDS, resolveOsSlug, type OsId } from "@/lib/os";
import { Header } from "@/components/Header";
import { OrbStageLazy } from "@/components/OrbStageLazy";
import { Transcript } from "@/components/Transcript";
import { CommandBox } from "@/components/CommandBox";
import { AgentFleetPanel } from "@/components/AgentFleetPanel";
import { TokenUsagePanel } from "@/components/TokenUsagePanel";
import { AuctusPipelinePanel } from "@/components/AuctusPipelinePanel";
import { MarketsPanel } from "@/components/MarketsPanel";
import { LearningPanel } from "@/components/LearningPanel";
import { ReelsPanel } from "@/components/ReelsPanel";
import { Heartbeat } from "@/components/Heartbeat";
import { HudFrame } from "@/components/HudFrame";
import { SystemLine } from "@/components/SystemLine";
import {
  ConsolesPanel,
  LoopsPanel,
  NorthStarPanel,
  RolesOutreachPanel,
  SelfPanels,
} from "./BridgePanels";

export const dynamic = "force-dynamic";

type Params = { params: Promise<{ id: string }> };

export async function generateMetadata({ params }: Params) {
  const { id } = await params;
  if (!isOsId(id)) return { title: "OS · JARVIS" };
  const codenames = await getCodenames();
  return { title: `${codenames[id]} · Bridge · JARVIS` };
}

/** The per-OS business rail. Only panels whose source is this OS's work. */
function RightRail({ id, m }: { id: OsId; m: Awaited<ReturnType<typeof getOs>>["manifest"] }) {
  switch (id) {
    case "auctus":
      return (
        <>
          <AuctusPipelinePanel />
          <ConsolesPanel m={m} />
        </>
      );
    case "career":
      return (
        <>
          <MarketsPanel />
          <RolesOutreachPanel />
          <ConsolesPanel m={m} />
        </>
      );
    case "altego":
      return (
        <>
          <ReelsPanel />
          <LearningPanel />
          <ConsolesPanel m={m} />
        </>
      );
    case "forge":
      return (
        <>
          <TokenUsagePanel />
          <LearningPanel />
          <ConsolesPanel m={m} />
        </>
      );
    case "self":
      return (
        <>
          <SelfPanels />
          <ConsolesPanel m={m} />
        </>
      );
  }
}

/**
 * `/os/[id]` — the Command Bridge, scoped to one OS. Same full-screen stage as
 * the home bridge (app/page.tsx), re-skinned from kernel gold to the manifest
 * accent: --accent is overridden on <main>, and `.os-bridge` in globals.css
 * re-points the Tailwind `accent` utilities (hard-coded hex in the config) at
 * the variable. The long-form console lives at `/os/[id]/detail`.
 */
export default async function OsBridgePage({ params }: Params) {
  const { id: slug } = await params;
  if (!isOsId(slug)) {
    const id = await resolveOsSlug(slug);
    if (!id) notFound();
    redirect(`/os/${id}`);
  }

  const [view, codenames] = await Promise.all([getOs(slug), getCodenames()]);
  const m = view.manifest;
  const now = await northStarNow(m);
  const accent = m.identity.accent;
  const code = m.identity.codename;

  const skin = {
    "--os": accent,
    "--accent": accent,
    "--accent-dim": `color-mix(in srgb, ${accent} 78%, #000)`,
    "--accent-deep": `color-mix(in srgb, ${accent} 55%, #000)`,
    "--accent-edge": `color-mix(in srgb, ${accent} 20%, transparent)`,
  } as CSSProperties;

  const links = [
    ...OS_IDS.filter((x) => x !== slug).map((x) => ({ href: `/os/${x}`, label: codenames[x] })),
    { href: `/os/${slug}/detail`, label: "detail" },
  ];

  return (
    <main className="os-bridge relative h-screen w-screen overflow-hidden" style={skin}>
      <Heartbeat />
      <HudFrame />

      <div className="absolute inset-0 z-0">
        <div className="absolute inset-0 grid place-items-center">
          <OrbStageLazy color={accent} />
        </div>
        <div className="absolute bottom-28 left-1/2 -translate-x-1/2">
          <Transcript />
        </div>
      </div>

      {/* Sits below the header row (home's top-7 slot collides with the shorter
          bridge nav, which starts nearer center). */}
      <div className="pointer-events-none absolute left-1/2 top-[62px] z-10 -translate-x-1/2 text-center">
        <div className="text-[9px] uppercase tracking-[0.34em] text-accent/70">{m.name}</div>
        <div
          className="mt-1 text-[19px] font-semibold uppercase tracking-[0.28em] text-[var(--text)]"
          style={{ textShadow: `0 0 20px color-mix(in srgb, ${accent} 45%, transparent)` }}
        >
          {code}
        </div>
        <div className="mt-0.5 max-w-[42ch] text-[10px] tracking-[0.08em] text-[var(--text-dim)]">
          {m.identity.tagline}
        </div>
      </div>
      <div className="pointer-events-none absolute left-1/2 top-[60%] z-10 -translate-x-1/2 text-center">
        <div className="text-[11px] uppercase tracking-[0.3em] text-[var(--text-dim)]">{code} Core</div>
      </div>

      <div className="pointer-events-none relative z-10 flex h-full flex-col">
        <div className="pointer-events-auto">
          <Header
            links={links}
            brand={
              <span className="flex items-baseline gap-3">
                <Link href="/" className="text-[12px] text-text-dim transition-colors hover:text-accent">
                  ‹ JARVIS
                </Link>
                <span>{code}</span>
              </span>
            }
          />
        </div>

        <div className="flex min-h-0 flex-1 items-stretch gap-3 px-5 pb-3 pt-1">
          {/* LEFT — this OS's ops: north star, its roster only, its loops. */}
          <aside className="rail-scroll pointer-events-auto flex min-h-0 w-[300px] shrink-0 flex-col gap-2 overflow-y-auto overflow-x-hidden pr-1">
            <NorthStarPanel m={m} now={now} view={view} />
            <AgentFleetPanel only={m.agents.map((a) => a.id)} title={`${code} · Fleet`} />
            <LoopsPanel view={view} />
          </aside>

          {/* CENTER — orb behind; scoped command rail at the bottom. */}
          <div className="flex min-w-0 flex-1 flex-col items-center justify-end gap-3 pb-2">
            <div className="pointer-events-auto">
              <SystemLine />
            </div>
            <div className="pointer-events-auto w-full max-w-xl">
              <CommandBox scope={code} />
            </div>
            <div className="pointer-events-auto text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">
              Terminal: <code className="normal-case text-accent">{code.toLowerCase()}</code>
            </div>
          </div>

          {/* RIGHT — this OS's business panels only. */}
          <aside className="rail-scroll pointer-events-auto flex min-h-0 w-[300px] shrink-0 flex-col gap-2 overflow-y-auto overflow-x-hidden pl-1">
            <RightRail id={slug} m={m} />
          </aside>
        </div>
      </div>
    </main>
  );
}
