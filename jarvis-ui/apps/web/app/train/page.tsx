import Link from "next/link";
import { getTodayWorkout } from "@/lib/workout";
import { renderMarkdownSafe } from "@/lib/markdown.mjs";

// Recompute on every request so the session is always today's, even if the box
// was asleep at the 5am file-writer's fire. Read-only, server-side.
export const dynamic = "force-dynamic";

// Same markdown-prose styling the /brief viewer uses, tuned a touch larger for
// phone reading.
const PROSE =
  "brief-prose text-[14px] leading-relaxed text-[var(--text)] " +
  "[&_h1]:mt-4 [&_h1]:mb-2 [&_h1]:text-[16px] [&_h1]:font-semibold " +
  "[&_h2]:mt-4 [&_h2]:mb-2 [&_h2]:text-[14px] [&_h2]:font-semibold " +
  "[&_h3]:mt-3 [&_h3]:mb-1 [&_h3]:font-medium [&_p]:my-2 " +
  "[&_ul]:my-2 [&_ul]:list-disc [&_ul]:pl-5 [&_ol]:my-2 [&_ol]:list-decimal [&_ol]:pl-5 " +
  "[&_li]:my-1 [&_a]:text-accent [&_a]:underline [&_strong]:text-[var(--text)] " +
  "[&_code]:rounded [&_code]:bg-white/5 [&_code]:px-1 " +
  "[&_pre]:my-2 [&_pre]:overflow-x-auto [&_pre]:rounded [&_pre]:bg-white/5 [&_pre]:p-3 " +
  "[&_blockquote]:border-l-2 [&_blockquote]:border-white/20 [&_blockquote]:pl-3 [&_blockquote]:text-[var(--text-dim)]";

export default async function TrainPage() {
  const w = await getTodayWorkout();
  const body =
    w.sectionMarkdown ??
    (w.briefRel
      ? `No session found for **${w.dayFull}** in the current block.`
      : "No training block found yet. Run `/dispatch bolt program ...` to build one.");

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

        <article
          className={PROSE}
          // renderMarkdownSafe escapes the source and emits only a fixed safe-tag
          // whitelist (no raw author HTML reaches the DOM) — same trusted path the
          // /brief viewer uses. See lib/markdown.mjs + the 2026-06-09 Odysseus audit.
          // eslint-disable-next-line react/no-danger
          dangerouslySetInnerHTML={{ __html: renderMarkdownSafe(body) }}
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
