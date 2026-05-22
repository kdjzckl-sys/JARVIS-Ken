import { Header } from "@/components/Header";
import { OrbStage } from "@/components/OrbStage";
import { Transcript } from "@/components/Transcript";
import { BetCard } from "@/components/BetCard";
import { CalendarCard } from "@/components/CalendarCard";
import { ClientTools } from "@/components/ClientTools";
import { OrbitalAgents } from "@/components/OrbitalAgents";
import { Heartbeat } from "@/components/Heartbeat";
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
      {/* Registers client tools (vault reads, dispatch) with the ElevenLabs
          conversation. Renders nothing. */}
      <ClientTools />

      {/* Silently re-fetches the server-rendered route every 5 min so a
          long-open tab doesn't drift away from today's calendar / compass. */}
      <Heartbeat />

      {/* Decorative dotted orbital ring grid — behind everything, never interactive */}
      <div className="orbital-ring" aria-hidden />

      <div className="relative z-10 flex h-full flex-col">
        <Header />

        {/* Center stage: orb + transcript */}
        <section className="relative flex-1">
          <OrbitalAgents />
          <div className="absolute inset-0 grid place-items-center">
            <OrbStage />
          </div>
          <div
            className="absolute left-1/2 -translate-x-1/2"
            style={{ top: "calc(50% + 22vmin)" }}
          >
            <Transcript />
          </div>
        </section>

        {/* Bottom rail: the bet (left) + today's calendar (right) */}
        <footer className="relative z-10 flex items-end justify-between gap-8 px-10 py-6">
          <BetCard bet={bet} />
          <CalendarCard events={events} />
        </footer>
      </div>
    </main>
  );
}
