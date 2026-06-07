import { Header } from "@/components/Header";
import { OrbStage } from "@/components/OrbStage";
import { Transcript } from "@/components/Transcript";
import { BetCard } from "@/components/BetCard";
import { CalendarCard } from "@/components/CalendarCard";
import { AgentNetwork } from "@/components/AgentNetwork";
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

      <div className="relative z-10 flex h-full flex-col">
        <Header />

        {/* Center stage: orb + transcript */}
        <section className="relative flex-1">
          {/* 3D agent network — full-viewport canvas behind the central orb.
              Replaces the prior CSS satellite ring (OrbitalAgents). */}
          <AgentNetwork />
          <div className="absolute inset-0 grid place-items-center">
            <OrbStage />
          </div>
          {/* Live speech-to-text transcript — anchored to the bottom of the
              stage, just above the footer rail, in small 12px type so both
              Kenneth's and JARVIS's lines stay readable without crowding the orb. */}
          <div className="absolute bottom-4 left-1/2 -translate-x-1/2">
            <Transcript />
          </div>
        </section>

        {/* Bottom rail: the bet + live system line (left) · today's calendar
            (right). The system line ties the HUD to live agent state. */}
        <footer className="relative z-10 flex items-end justify-between gap-8 px-10 py-6">
          <div className="flex flex-col gap-3">
            <BetCard bet={bet} />
            <SystemLine />
          </div>
          <CalendarCard events={events} />
        </footer>
      </div>
    </main>
  );
}
