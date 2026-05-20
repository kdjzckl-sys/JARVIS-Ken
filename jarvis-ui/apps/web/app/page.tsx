import { Header } from "@/components/Header";
import { Orb } from "@/components/Orb";
import { Transcript } from "@/components/Transcript";
import { BetCard } from "@/components/BetCard";
import { CalendarCard } from "@/components/CalendarCard";
import { parseBet, readCompass } from "@/lib/vault";

export const dynamic = "force-dynamic";

export default async function Page() {
  const compass = await readCompass();
  const bet = parseBet(compass);

  return (
    <main className="relative h-screen w-screen overflow-hidden">
      {/* Decorative dotted orbital ring grid — behind everything, never interactive */}
      <div className="orbital-ring" aria-hidden />

      <div className="relative z-10 flex h-full flex-col">
        <Header />

        {/* Center stage: orb + transcript */}
        <section className="relative flex flex-1 flex-col items-center justify-center">
          <Orb />
          <Transcript />
        </section>

        {/* Bottom rail: the bet (left) + today's calendar (right) */}
        <footer className="relative z-10 flex items-end justify-between gap-8 px-10 py-6">
          <BetCard bet={bet} />
          <CalendarCard events={[]} />
        </footer>
      </div>
    </main>
  );
}
