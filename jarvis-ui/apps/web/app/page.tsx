import { Header } from "@/components/Header";
import { OrbStageLazy } from "@/components/OrbStageLazy";
import { Transcript } from "@/components/Transcript";
import { CommandBox } from "@/components/CommandBox";
import { MissionPanel } from "@/components/MissionPanel";
import { AgentFleetPanel } from "@/components/AgentFleetPanel";
import { TokenUsagePanel } from "@/components/TokenUsagePanel";
import { AuctusPipelinePanel } from "@/components/AuctusPipelinePanel";
import { MarketsPanel } from "@/components/MarketsPanel";
import { LearningPanel } from "@/components/LearningPanel";
import { ReelsPanel } from "@/components/ReelsPanel";
import { Heartbeat } from "@/components/Heartbeat";
import { HudFrame } from "@/components/HudFrame";
import { SystemLine } from "@/components/SystemLine";
import { OsSystemsPanel } from "@/components/OsSystemsPanel";

export const dynamic = "force-dynamic";

export default function Page() {
  return (
    <main className="relative h-screen w-screen overflow-hidden">
      {/* Vault reads + agent dispatch now run server-side through the local
          orchestrator brain (/respond), so the old ElevenLabs ClientTools
          registration is gone. */}

      {/* Silently re-fetches the server-rendered route every 5 min so a
          long-open tab doesn't drift away from today's calendar / compass. */}
      <Heartbeat />

      {/* Decorative corner brackets behind everything — the HUD frame. */}
      <HudFrame />

      {/* Center stage spans the FULL viewport so the orb + neural network are
          concentric on the TRUE screen center — not the center of a flex section
          squeezed unevenly by the header (top) and the taller footer (bottom),
          which pushed both off-center before. Header + footer now float on top
          (z-10) instead of stealing layout height from the stage. */}
      <div className="absolute inset-0 z-0">
        {/* Just JARVIS in the core — agent orbs AND the reactor rings removed per
            Kenneth; agent identity lives in the AI OPS · FLEET panel instead. */}
        <div className="absolute inset-0 grid place-items-center">
          <OrbStageLazy />
        </div>
        {/* Live speech-to-text transcript — anchored just above the footer rail,
            in small 12px type so both lines stay readable without crowding the orb. */}
        <div className="absolute bottom-28 left-1/2 -translate-x-1/2">
          <Transcript />
        </div>
      </div>

      {/* Command Bridge titles, centered over the core */}
      <div className="pointer-events-none absolute left-1/2 top-7 z-10 -translate-x-1/2 text-center">
        <div className="text-[9px] uppercase tracking-[0.34em] text-accent/70">
          Kenneth · Enterprise
        </div>
        <div
          className="mt-1 text-[19px] font-semibold uppercase tracking-[0.28em] text-[var(--text)]"
          style={{ textShadow: "0 0 20px rgba(232,179,74,0.40)" }}
        >
          Command Bridge
        </div>
      </div>
      <div className="pointer-events-none absolute left-1/2 top-[60%] z-10 -translate-x-1/2 text-center">
        <div className="text-[11px] uppercase tracking-[0.3em] text-[var(--text-dim)]">
          Neural Core
        </div>
      </div>

      <div className="pointer-events-none relative z-10 flex h-full flex-col">
        <div className="pointer-events-auto">
          <Header />
        </div>

        {/* Dense 3-column mission control: AI OPS rail (left) · reactor/orb
            (center, shows through) · BUSINESS OPS rail (right). The orb stays the
            centerpiece in the gap between the two rails. */}
        <div className="flex min-h-0 flex-1 items-stretch gap-3 px-5 pb-3 pt-1">
          {/* LEFT — AI OPS. min-h-0 + overflow-y-auto so a tall stack (many
              active goals pushing the Fleet/Spend panels) scrolls instead of
              being silently clipped by the rail — every agent stays reachable.
              The Fleet panel is shrink-0 so the full 16-agent roster is never
              the thing that gets compressed. */}
          <aside className="pointer-events-auto flex w-[300px] shrink-0 flex-col gap-2 min-h-0 overflow-y-auto overflow-x-hidden pr-1 rail-scroll">
            {/* The five OSes -- each row opens that OS's own bridge. */}
            <OsSystemsPanel />
            <MissionPanel />
            <AgentFleetPanel />
            <TokenUsagePanel />
          </aside>

          {/* CENTER — orb reactor behind; command rail anchored at the bottom */}
          <div className="flex min-w-0 flex-1 flex-col items-center justify-end gap-3 pb-2">
            <div className="pointer-events-auto">
              <SystemLine />
            </div>
            <div className="pointer-events-auto w-full max-w-xl">
              <CommandBox />
            </div>
          </div>

          {/* RIGHT — BUSINESS OPS: pipeline / markets / learning / reels. Comms,
              calendar, and the bet were dropped from the home screen (per Kenneth)
              so the four ops panels fit without scrolling. */}
          <aside className="pointer-events-auto flex w-[300px] shrink-0 flex-col gap-2 overflow-hidden pl-1">
            <AuctusPipelinePanel />
            <MarketsPanel />
            <LearningPanel />
            <ReelsPanel />
          </aside>
        </div>
      </div>
    </main>
  );
}
