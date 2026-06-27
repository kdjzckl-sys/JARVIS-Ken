"use client";

import { useState } from "react";
import Link from "next/link";
import type { PlaygroundState, Card } from "@/lib/playground";

export function LearnClient({ initial }: { initial: PlaygroundState }) {
  const [state, setState] = useState<PlaygroundState>(initial);
  const [tab, setTab] = useState<"drill" | "stats">("drill");
  const [queue, setQueue] = useState<Card[]>(initial.dueCards);
  const [idx, setIdx] = useState(0);
  const [revealed, setRevealed] = useState(false);
  const [busy, setBusy] = useState(false);
  const [hits, setHits] = useState(0);

  const card = queue[idx];
  const trackLabel = state.currentTrack ?? "no track set";

  async function refresh() {
    try {
      const r = await fetch("/api/playground", { cache: "no-store" });
      if (r.ok) {
        const d = (await r.json()) as PlaygroundState & { ok: boolean };
        setState(d);
      }
    } catch {
      /* keep last */
    }
  }

  async function grade(correct: boolean) {
    if (!card || busy) return;
    setBusy(true);
    try {
      await fetch("/api/playground/grade", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ id: card.id, correct }),
      });
    } catch {
      /* still advance — local pass */
    }
    if (correct) setHits((h) => h + 1);
    setRevealed(false);
    setBusy(false);
    setIdx((i) => i + 1);
  }

  const done = idx >= queue.length;
  const pct = Math.round(state.stats.retention * 100);

  return (
    <main className="mx-auto flex h-screen w-full max-w-3xl flex-col px-10 py-8">
      <header className="mb-8 flex items-center justify-between">
        <div className="flex items-baseline gap-3">
          <h1 className="text-[17px] font-medium tracking-tight text-[var(--text)]">Learn</h1>
          <span className="text-[12px] text-[var(--text-faint)]">{trackLabel}</span>
        </div>
        <div className="flex items-baseline gap-4 text-[12px]">
          <button
            onClick={() => setTab("drill")}
            className={tab === "drill" ? "text-accent" : "text-[var(--text-dim)] hover:text-accent"}
          >
            drill
          </button>
          <button
            onClick={() => setTab("stats")}
            className={tab === "stats" ? "text-accent" : "text-[var(--text-dim)] hover:text-accent"}
          >
            stats
          </button>
          <Link href="/dash" className="text-[var(--text-dim)] hover:text-accent">
            dash ›
          </Link>
        </div>
      </header>

      {tab === "drill" ? (
        <section className="flex flex-1 flex-col">
          {!card || done ? (
            <div className="flex flex-1 flex-col items-center justify-center gap-3 text-center">
              <p className="text-[14px] text-[var(--text)]">
                {queue.length === 0
                  ? "Nothing due right now."
                  : `Done — ${hits}/${queue.length} this round.`}
              </p>
              <p className="max-w-md text-[12px] leading-relaxed text-[var(--text-faint)]">
                Tonight&apos;s loop builds more cards for{" "}
                <span className="text-[var(--text-dim)]">{trackLabel}</span>, focused on what you
                missed. For a new topic or a full explanation, run{" "}
                <span className="text-accent">/playground &lt;topic&gt;</span> in Claude.
              </p>
              {queue.length > 0 && (
                <button
                  onClick={async () => {
                    await refresh();
                    setQueue(state.dueCards);
                    setIdx(0);
                    setHits(0);
                  }}
                  className="mt-2 rounded border px-3 py-1 text-[11px] uppercase tracking-wide2 text-accent"
                  style={{ borderColor: "var(--accent-edge)" }}
                >
                  reload due
                </button>
              )}
            </div>
          ) : (
            <div className="flex flex-1 flex-col">
              <div className="mb-4 flex items-baseline justify-between text-[11px] text-[var(--text-faint)]">
                <span className="uppercase tracking-wide2">
                  card {idx + 1} / {queue.length}
                </span>
                <span>
                  {card.misses > 0 ? `missed ${card.misses}×` : "new"} · reps {card.reps}
                </span>
              </div>

              <div
                className="flex flex-1 flex-col gap-5 rounded-xl border p-8"
                style={{ background: "var(--bg-raised)", borderColor: "var(--accent-edge)" }}
              >
                <p className="text-[18px] font-medium leading-snug text-[var(--text)]">{card.q}</p>

                {revealed ? (
                  <p className="text-[15px] leading-relaxed text-[var(--text-dim)]">{card.a}</p>
                ) : (
                  <p className="text-[13px] text-[var(--text-faint)]">
                    Recall it, then reveal — retrieval is the point.
                  </p>
                )}

                <div className="mt-auto">
                  {!revealed ? (
                    <button
                      onClick={() => setRevealed(true)}
                      className="w-full rounded-lg border py-3 text-[13px] tracking-wide text-[var(--text)] transition-colors hover:border-[var(--text-dim)]"
                      style={{ borderColor: "var(--accent-edge)" }}
                    >
                      Reveal answer
                    </button>
                  ) : (
                    <div className="flex gap-3">
                      <button
                        onClick={() => grade(false)}
                        disabled={busy}
                        className="flex-1 rounded-lg border py-3 text-[13px] text-[#f59e0b] transition-colors hover:bg-[#f59e0b]/10 disabled:opacity-50"
                        style={{ borderColor: "rgba(245,158,11,0.35)" }}
                      >
                        Missed
                      </button>
                      <button
                        onClick={() => grade(true)}
                        disabled={busy}
                        className="flex-1 rounded-lg border py-3 text-[13px] text-accent transition-colors hover:bg-[var(--accent)]/10 disabled:opacity-50"
                        style={{ borderColor: "var(--accent-edge)" }}
                      >
                        Got it
                      </button>
                    </div>
                  )}
                </div>
              </div>
            </div>
          )}
        </section>
      ) : (
        <section className="flex flex-col gap-6">
          <div className="grid grid-cols-3 gap-3">
            {[
              { label: "cards", value: state.stats.total },
              { label: "due now", value: state.stats.due },
              { label: "learned", value: state.stats.learned },
            ].map((s) => (
              <div
                key={s.label}
                className="rounded-lg border p-4"
                style={{ background: "var(--bg-raised)", borderColor: "var(--accent-edge)" }}
              >
                <div className="text-[24px] font-medium tabular-nums text-[var(--text)]">
                  {s.value}
                </div>
                <div className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">
                  {s.label}
                </div>
              </div>
            ))}
          </div>

          <div>
            <div className="mb-2 flex items-baseline justify-between text-[11px]">
              <span className="uppercase tracking-wide2 text-[var(--text-faint)]">retention</span>
              <span className="tabular-nums text-[var(--text-dim)]">{pct}%</span>
            </div>
            <div
              className="h-1.5 overflow-hidden rounded-full"
              style={{ background: "var(--accent-edge)" }}
            >
              <div className="h-full rounded-full" style={{ width: `${pct}%`, background: "var(--accent)" }} />
            </div>
          </div>

          <div>
            <h2 className="mb-2 text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">
              weak spots
            </h2>
            {state.weakSpots.length === 0 ? (
              <p className="text-[12px] text-[var(--text-faint)]">
                none logged yet — they appear as you miss cards.
              </p>
            ) : (
              <ul className="flex flex-col gap-1">
                {state.weakSpots.map((w, i) => (
                  <li key={i} className="text-[12px] text-[var(--text-dim)]">
                    • {w}
                  </li>
                ))}
              </ul>
            )}
          </div>

          <div>
            <h2 className="mb-2 text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">
              recent sessions
            </h2>
            {state.recentSessions.length === 0 ? (
              <p className="text-[12px] text-[var(--text-faint)]">no sessions logged yet.</p>
            ) : (
              <ul className="flex flex-col gap-1">
                {state.recentSessions.map((s, i) => (
                  <li key={i} className="font-mono text-[11px] text-[var(--text-dim)]">
                    {s}
                  </li>
                ))}
              </ul>
            )}
          </div>
        </section>
      )}
    </main>
  );
}
