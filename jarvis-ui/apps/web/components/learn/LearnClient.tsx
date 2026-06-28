"use client";

import { useState } from "react";
import Link from "next/link";
import type { PlaygroundState, Card, SkillNode } from "@/lib/playground";

type Tab = "path" | "drill" | "stats";

const NODE_GLYPH: Record<SkillNode["state"], string> = {
  mastered: "●",
  drilling: "◐",
  available: "○",
  locked: "◌",
};

function nodeColor(n: SkillNode): string {
  if (n.state === "mastered") return "var(--accent)";
  if (n.state === "locked") return "var(--text-faint)";
  return "var(--text-dim)";
}

function nodeLabel(n: SkillNode): string {
  if (n.state === "locked") return "locked";
  if (n.state === "mastered") return "mastered";
  if (n.state === "available") return n.cardCount ? "ready" : "no cards yet";
  return `${Math.round(n.mastery * 100)}%`;
}

export function LearnClient({ initial }: { initial: PlaygroundState }) {
  const [state, setState] = useState<PlaygroundState>(initial);
  const [tab, setTab] = useState<Tab>("path");
  const [drillSkill, setDrillSkill] = useState<string | null>(null);
  const [queue, setQueue] = useState<Card[]>([]);
  const [idx, setIdx] = useState(0);
  const [revealed, setRevealed] = useState(false);
  const [busy, setBusy] = useState(false);
  const [hits, setHits] = useState(0);
  const [newOpen, setNewOpen] = useState(false);
  const [newText, setNewText] = useState("");
  const [switching, setSwitching] = useState(false);

  const active = state.active;
  const seeding = active?.status === "seeding";
  const trackLabel = active?.title ?? state.currentTrack ?? "no track";

  async function loadTrack(track: string) {
    setSwitching(true);
    try {
      const r = await fetch("/api/playground/track", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ track }),
      });
      if (r.ok) {
        const d = (await r.json()) as PlaygroundState & { ok: boolean };
        if (d.ok) {
          setState(d);
          setTab("path");
          setDrillSkill(null);
          setQueue([]);
          setIdx(0);
          setHits(0);
        }
      }
    } catch {
      /* keep last */
    }
    setSwitching(false);
  }

  async function createTrack() {
    const subject = newText.trim();
    if (!subject) return;
    setSwitching(true);
    try {
      const r = await fetch("/api/playground/new-track", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ subject }),
      });
      if (r.ok) {
        const d = (await r.json()) as PlaygroundState & { ok: boolean };
        if (d.ok) {
          setState(d);
          setTab("path");
          setDrillSkill(null);
          setQueue([]);
          setIdx(0);
          setHits(0);
        }
      }
    } catch {
      /* keep last */
    }
    setNewText("");
    setNewOpen(false);
    setSwitching(false);
  }

  async function refresh() {
    try {
      const q = active ? `?track=${encodeURIComponent(active.track)}` : "";
      const r = await fetch(`/api/playground${q}`, { cache: "no-store" });
      if (r.ok) {
        const d = (await r.json()) as PlaygroundState & { ok: boolean };
        if (d.ok) setState(d);
      }
    } catch {
      /* keep last */
    }
  }

  function startDrill(skill: string | null) {
    const cards =
      skill === null ? state.dueCards : state.dueCards.filter((c) => (c.skill ?? null) === skill);
    setDrillSkill(skill);
    setQueue(cards);
    setIdx(0);
    setHits(0);
    setRevealed(false);
    setTab("drill");
  }

  async function grade(correct: boolean) {
    const card = queue[idx];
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
    const nextIdx = idx + 1;
    setIdx(nextIdx);
    if (nextIdx >= queue.length) void refresh(); // refresh tree/stats when the round ends
  }

  const card = queue[idx];
  const done = idx >= queue.length;
  const pct = Math.round(state.stats.retention * 100);
  const skills = active?.skills ?? [];

  return (
    <main className="mx-auto flex min-h-screen w-full max-w-3xl flex-col px-10 py-8">
      <header className="mb-5 flex items-center justify-between">
        <div className="flex items-baseline gap-3">
          <h1 className="text-[17px] font-medium tracking-tight text-[var(--text)]">Learn</h1>
          <span className="text-[12px] text-[var(--text-faint)]">{trackLabel}</span>
        </div>
        <div className="flex items-baseline gap-4 text-[12px]">
          {(["path", "drill", "stats"] as Tab[]).map((t) => (
            <button
              key={t}
              onClick={() => setTab(t)}
              className={tab === t ? "text-accent" : "text-[var(--text-dim)] hover:text-accent"}
            >
              {t}
            </button>
          ))}
          <Link href="/dash" className="text-[var(--text-dim)] hover:text-accent">
            dash ›
          </Link>
        </div>
      </header>

      {/* track switcher */}
      <div className="mb-4 flex flex-wrap items-center gap-2 text-[12px]">
        {state.tracks.map((t) => {
          const on = t.track === active?.track;
          return (
            <button
              key={t.track}
              onClick={() => !on && loadTrack(t.track)}
              disabled={switching}
              className="rounded-full border px-3 py-1 transition-colors disabled:opacity-50"
              style={{
                borderColor: on ? "var(--accent-edge)" : "transparent",
                background: on ? "var(--bg-raised)" : "transparent",
                color: on ? "var(--accent)" : "var(--text-dim)",
              }}
            >
              {t.title}
              {t.status === "seeding" && (
                <span className="ml-1 text-[10px] text-[var(--text-faint)]">building…</span>
              )}
            </button>
          );
        })}
        {newOpen ? (
          <span className="flex items-center gap-1">
            <input
              autoFocus
              value={newText}
              onChange={(e) => setNewText(e.target.value)}
              onKeyDown={(e) => {
                if (e.key === "Enter") void createTrack();
                if (e.key === "Escape") {
                  setNewOpen(false);
                  setNewText("");
                }
              }}
              placeholder="new subject — e.g. Arabic verb roots"
              className="w-56 rounded-full border bg-transparent px-3 py-1 text-[12px] text-[var(--text)] outline-none"
              style={{ borderColor: "var(--accent-edge)" }}
            />
            <button
              onClick={() => void createTrack()}
              disabled={switching || !newText.trim()}
              className="text-accent disabled:opacity-40"
            >
              add
            </button>
          </span>
        ) : (
          <button
            onClick={() => setNewOpen(true)}
            className="rounded-full border border-dashed px-3 py-1 text-[var(--text-faint)] hover:text-accent"
            style={{ borderColor: "var(--accent-edge)" }}
          >
            + new
          </button>
        )}
      </div>

      {/* progress strip — progress, not points */}
      <div className="mb-6 flex items-center gap-5 text-[12px] text-[var(--text-dim)]">
        <span className="tabular-nums">
          retention <span className="text-[var(--text)]">{pct}%</span>
        </span>
        <span className="tabular-nums">
          {state.streak.current > 0 ? "🔥" : "·"} {state.streak.current}d streak
        </span>
        <span className="tabular-nums">
          <span className="text-[var(--text)]">{state.stats.due}</span> due
        </span>
        <span className="tabular-nums text-[var(--text-faint)]">
          {state.stats.learned}/{state.stats.total} learned
        </span>
      </div>

      {/* ---- seeding placeholder ---- */}
      {seeding ? (
        <section className="flex flex-1 flex-col items-center justify-center gap-3 text-center">
          <p className="text-[14px] text-[var(--text)]">Building “{active?.title}”.</p>
          <p className="max-w-md text-[12px] leading-relaxed text-[var(--text-faint)]">
            Tonight&apos;s loop maps the skill tree and seeds the deck for this subject — it&apos;s
            ready to drill by morning. Want it now? Run{" "}
            <span className="text-accent">/playground {active?.title}</span> in Claude.
          </p>
        </section>
      ) : tab === "path" ? (
        /* ---- skill tree ---- */
        <section className="flex flex-col gap-1.5">
          {skills.length === 0 ? (
            <p className="text-[12px] text-[var(--text-faint)]">
              No skill map yet for this track. Run{" "}
              <span className="text-accent">/playground {active?.title}</span> to build one.
            </p>
          ) : (
            <>
              <div className="mb-2 flex items-center justify-between">
                <span className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">
                  skill tree
                </span>
                {state.stats.due > 0 && (
                  <button onClick={() => startDrill(null)} className="text-[11px] text-accent">
                    drill all due ({state.stats.due}) ›
                  </button>
                )}
              </div>
              {skills.map((n) => {
                const drillable = n.state !== "locked" && n.due > 0;
                return (
                  <button
                    key={n.key}
                    onClick={() => drillable && startDrill(n.key)}
                    disabled={!drillable}
                    className="group flex items-center gap-3 rounded-lg border px-4 py-3 text-left transition-colors disabled:cursor-default"
                    style={{
                      background: n.current ? "var(--bg-raised)" : "transparent",
                      borderColor: n.current ? "var(--accent-edge)" : "transparent",
                    }}
                  >
                    <span className="text-[15px]" style={{ color: nodeColor(n) }}>
                      {NODE_GLYPH[n.state]}
                    </span>
                    <div className="min-w-0 flex-1">
                      <div className="flex items-baseline gap-2">
                        <span
                          className="truncate text-[14px]"
                          style={{
                            color:
                              n.state === "locked" ? "var(--text-faint)" : "var(--text)",
                          }}
                        >
                          {n.name}
                        </span>
                        {n.hardest && (
                          <span className="text-[10px] uppercase tracking-wide2 text-[#f59e0b]">
                            hardest
                          </span>
                        )}
                        {n.current && (
                          <span className="text-[10px] uppercase tracking-wide2 text-accent">
                            ← drilling
                          </span>
                        )}
                      </div>
                      <div className="mt-1.5 h-1 overflow-hidden rounded-full" style={{ background: "var(--accent-edge)" }}>
                        <div
                          className="h-full rounded-full"
                          style={{
                            width: `${Math.round(n.mastery * 100)}%`,
                            background: n.state === "mastered" ? "var(--accent)" : "var(--accent-deep)",
                          }}
                        />
                      </div>
                    </div>
                    <span className="shrink-0 text-right text-[11px] tabular-nums text-[var(--text-faint)]">
                      {nodeLabel(n)}
                      {n.due > 0 && n.state !== "locked" && (
                        <span className="ml-1 text-accent">· {n.due} due</span>
                      )}
                    </span>
                  </button>
                );
              })}
            </>
          )}
        </section>
      ) : tab === "drill" ? (
        /* ---- drill ---- */
        <section className="flex flex-1 flex-col">
          {!card || done ? (
            <div className="flex flex-1 flex-col items-center justify-center gap-3 text-center">
              <p className="text-[14px] text-[var(--text)]">
                {queue.length === 0
                  ? "Nothing queued — tap a skill on the path to drill it."
                  : `Done — ${hits}/${queue.length} this round.`}
              </p>
              <p className="max-w-md text-[12px] leading-relaxed text-[var(--text-faint)]">
                Tonight&apos;s loop builds more cards for{" "}
                <span className="text-[var(--text-dim)]">{trackLabel}</span>, focused on what you
                missed. For a new topic or a full explanation, run{" "}
                <span className="text-accent">/playground &lt;topic&gt;</span> in Claude.
              </p>
              <button onClick={() => setTab("path")} className="mt-1 text-[12px] text-accent">
                ‹ back to the path
              </button>
            </div>
          ) : (
            <div className="flex flex-1 flex-col">
              <div className="mb-4 flex items-baseline justify-between text-[11px] text-[var(--text-faint)]">
                <span className="uppercase tracking-wide2">
                  {drillSkill
                    ? skills.find((s) => s.key === drillSkill)?.name ?? "drill"
                    : "all due"}{" "}
                  · {idx + 1} / {queue.length}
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
        /* ---- stats ---- */
        <section className="flex flex-col gap-6">
          <div className="grid grid-cols-4 gap-3">
            {[
              { label: "cards", value: state.stats.total },
              { label: "due now", value: state.stats.due },
              { label: "learned", value: state.stats.learned },
              { label: "best streak", value: state.streak.longest },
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
