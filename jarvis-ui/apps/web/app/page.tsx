import { Header } from "@/components/Header";
import { OrbStage } from "@/components/OrbStage";
import { Transcript } from "@/components/Transcript";
import { CommandBox } from "@/components/CommandBox";
import { BetCard } from "@/components/BetCard";
import { CalendarCard } from "@/components/CalendarCard";
import { AgentNetwork } from "@/components/AgentNetwork";
import { CommandCore } from "@/components/CommandCore";
import { AgentCommsFeed } from "@/components/AgentCommsFeed";
import { MissionPanel } from "@/components/MissionPanel";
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
        {/* 3D agent network — full-viewport canvas behind the central orb.
            Replaces the prior CSS satellite ring (OrbitalAgents). */}
        <AgentNetwork />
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
          style={{ textShadow: "0 0 20px rgba(34,211,238,0.45)" }}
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

        {/* Mission rail: the goals/command dashboard merged onto the orb screen,
            docked top-left so the orb stays the centerpiece. */}
        <div className="px-10 pt-4">
          <MissionPanel />
        </div>

        <div className="flex-1" />

        {/* Bottom rail: the bet + live system line (left) · today's calendar
            (right). The system line ties the HUD to live agent state. */}
        <footer className="pointer-events-auto flex items-end justify-between gap-8 px-10 py-6">
          <div className="flex flex-col gap-3">
            <BetCard bet={bet} />
            <SystemLine />
          </div>
          {/* Center: the two-way command box — type to JARVIS. Reachable from a
              phone over Tailscale (same :3001 origin). */}
          <div className="flex flex-1 justify-center">
            <CommandBox />
          </div>
          {/* Right column, bottom-anchored: live inter-agent comms feed stacked
              above today's calendar. Docked in the lower-right corner so it
              stays clear of the centered orb (a circle curves away from the
              corner) instead of crossing it like a top-anchored panel did. */}
          <div className="flex flex-col items-end gap-3">
            <AgentCommsFeed />
            <CalendarCard events={events} />
          </div>
        </footer>
      </div>
    </main>
  );
}
