import { Header } from "@/components/Header";
import { OrbStage } from "@/components/OrbStage";
import { Transcript } from "@/components/Transcript";
import { CommandBox } from "@/components/CommandBox";
import { BetCard } from "@/components/BetCard";
import { CalendarCard } from "@/components/CalendarCard";
import { CommandCore } from "@/components/CommandCore";
import { AgentCommsFeed } from "@/components/AgentCommsFeed";
import { MissionPanel } from "@/components/MissionPanel";
import { AgentFleetPanel } from "@/components/AgentFleetPanel";
import { TokenUsagePanel } from "@/components/TokenUsagePanel";
import { AuctusPipelinePanel } from "@/components/AuctusPipelinePanel";
import { MarketsPanel } from "@/components/MarketsPanel";
import { LearningPanel } from "@/components/LearningPanel";
import { Heartbeat } from "@/components/Heartbeat";
import { HudFrame } from "@/components/HudFrame";
import { SystemLine } from "@/components/SystemLine";
import { parseBet, readCompass } from "@/lib/vault";
import { listTodayEvents, type CalendarEvent } from "@/lib/calendar";

export const dynamic = "force-dynamic";

export default async function Page() {
  const compass = await readCompass();
  const bet = parseBet(compass);

  let events: CalendarEvent[] = [];
  try {
    events = await listTodayEvents(3);
  } catch {
    // Calendar not configured yet — empty list renders "clear." which is the
    // honest signal until the OAuth bootstrap is done.
  }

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
        {/* Just JARVIS in the core now — the orbiting agent orbs were removed per
            Kenneth; agent identity lives in the AI OPS · FLEET panel instead. */}
        {/* Arc-reactor rings framing the orb — the Command Bridge core. */}
        <CommandCore />
        <div className="absolute inset-0 grid place-items-center">
          <OrbStage />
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
        <div className="flex min-h-0 flex-1 items-stretch gap-4 px-6 pb-4 pt-2">
          {/* LEFT — AI OPS */}
          <aside className="pointer-events-auto flex w-[320px] shrink-0 flex-col gap-3 overflow-y-auto pr-1">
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

          {/* RIGHT — BUSINESS OPS: pipeline / markets / learning, then comms +
              calendar + the bet, all in the command-panel kit. */}
          <aside className="pointer-events-auto flex w-[320px] shrink-0 flex-col gap-3 overflow-y-auto pl-1">
            <AuctusPipelinePanel />
            <MarketsPanel />
            <LearningPanel />
            <div className="cmd-panel p-3">
              <AgentCommsFeed />
            </div>
            <div className="cmd-panel p-3">
              <CalendarCard events={events} />
            </div>
            <div className="cmd-panel p-3">
              <BetCard bet={bet} />
            </div>
          </aside>
        </div>
      </div>
    </main>
  );
}
