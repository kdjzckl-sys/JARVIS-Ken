import Link from "next/link";
import { getTodayWorkout, type Intensity } from "@/lib/workout";
import { renderMarkdownSafe } from "@/lib/markdown.mjs";
import { TrainClient } from "./TrainClient";

// Recompute on every request so the session is always today's, even if the box
// was asleep at the 5am file-writer's fire. Read-only, server-side.
export const dynamic = "force-dynamic";

export default async function TrainPage() {
  const w = await getTodayWorkout();

  // Render each intensity's markdown to safe HTML on the SERVER (keeps the
  // renderer off the client bundle and the trusted-render path unchanged). The
  // client component only toggles which pre-rendered block is shown + logs.
  const render = (md: string | null): string | null =>
    md ? renderMarkdownSafe(md) : null;

  const variantHtml: Record<Intensity, string | null> = {
    high: render(w.variants?.high ?? null),
    moderate: render(w.variants?.moderate ?? null),
    low: render(w.variants?.low ?? null),
  };

  const fallbackMd =
    w.sectionMarkdown ??
    (w.briefRel
      ? `No session found for **${w.dayFull}** in the current block.`
      : "No training block found yet. Run `/dispatch bolt program …` to build one.");
  const fallbackHtml = renderMarkdownSafe(fallbackMd);

  return (
    <main className="min-h-screen w-full overflow-x-hidden">
      <header className="mx-auto flex max-w-2xl items-center justify-between px-5 py-4">
        <Link
          href="/"
          className="text-[12px] uppercase tracking-wide2 text-[var(--text-dim)] hover:text-accent"
        >
          ‹ bridge
        </Link>
        <span className="text-[11px] uppercase tracking-wide2 text-[var(--text-faint)]">
          {w.phase} phase
        </span>
      </header>

      <section className="mx-auto max-w-2xl px-5 pb-20">
        <div className="mb-1 text-[11px] uppercase tracking-[0.3em] text-accent/70">
          Today&rsquo;s Training
        </div>
        <h1 className="mb-5 text-[22px] font-semibold text-[var(--text)]">
          {w.dayFull} <span className="text-[var(--text-faint)]">· {w.date}</span>
        </h1>

        <TrainClient
          date={w.date}
          dayAbbr={w.dayAbbr}
          variantHtml={variantHtml}
          fallbackHtml={fallbackHtml}
          prescribed={w.prescribed}
          blockSlug={w.blockSlug}
          initialWeek={w.week}
        />

        <div className="mt-6 rounded border border-white/10 bg-white/5 p-3 text-[12px] leading-relaxed text-[var(--text-dim)]">
          <span className="text-[var(--text)]">Daily non-negotiable:</span> weak-hand
          2-ball series first on every court day.
          <br />
          <span className="text-[var(--text)]">Fuel:</span> hold your macros — the cut
          is ~50% of the result.
        </div>

        {w.briefRel ? (
          <Link
            href={`/brief?path=${encodeURIComponent(w.briefRel)}`}
            className="mt-4 inline-block text-[12px] text-accent underline"
          >
            full training block ›
          </Link>
        ) : null}
      </section>
    </main>
  );
}
