"use client";

import { useState } from "react";
import Link from "next/link";
import type { PlaygroundState, Card, SkillNode } from "@/lib/playground";
import { renderMarkdownSafe } from "../../lib/markdown.mjs";
import { cockpitFetch } from "@/lib/cockpitFetch";

type Tab = "path" | "drill" | "stats";
type Lesson = { key: string; name: string; html: string; loading: boolean; due: number; hasLesson: boolean };

const NODE_GLYPH: Record<SkillNode["state"], string> = {
  mastered: "●",
  drilling: "◐",
  available: "○",
  locked: "◌",
};

// Reuse the brief viewer's prose styling so lessons read like a real page.
const PROSE =
  "leading-relaxed text-[13px] text-[var(--text)] [&_h1]:mt-1 [&_h1]:mb-3 [&_h1]:text-[19px] [&_h1]:font-semibold [&_h2]:mt-5 [&_h2]:mb-2 [&_h2]:text-[14px] [&_h2]:font-semibold [&_h2]:text-accent [&_h3]:mt-3 [&_h3]:mb-1 [&_h3]:font-medium [&_p]:my-2.5 [&_ul]:my-2 [&_ul]:list-disc [&_ul]:pl-5 [&_ol]:my-2 [&_ol]:list-decimal [&_ol]:pl-5 [&_li]:my-1 [&_strong]:text-[var(--text)] [&_strong]:font-semibold [&_a]:text-accent [&_a]:underline [&_code]:rounded [&_code]:bg-white/5 [&_code]:px-1 [&_code]:text-[12px] [&_pre]:my-3 [&_pre]:overflow-x-auto [&_pre]:rounded-lg [&_pre]:bg-white/5 [&_pre]:p-3 [&_pre]:text-[12px] [&_blockquote]:border-l-2 [&_blockquote]:border-white/20 [&_blockquote]:pl-3 [&_blockquote]:text-[var(--text-dim)] [&_table]:my-3 [&_table]:w-full [&_table]:border-collapse [&_th]:border [&_th]:border-white/10 [&_th]:px-2 [&_th]:py-1 [&_th]:text-left [&_td]:border [&_td]:border-white/10 [&_td]:px-2 [&_td]:py-1";

function nodeColor(n: SkillNode): string {
  if (n.state === "mastered") return "var(--accent)";
  if (n.state === "locked") return "var(--text-faint)";
  return "var(--text-dim)";
}

export function LearnClient({ initial }: { initial: PlaygroundState }) {
  const [state, setState] = useState<PlaygroundState>(initial);
  const [tab, setTab] = useState<Tab>("path");
  const [lesson, setLesson] = useState<Lesson | null>(null);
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
  const skills = active?.skills ?? [];

  function resetSession() {
    setTab("path");
    setLesson(null);
    setDrillSkill(null);
    setQueue([]);
    setIdx(0);
    setHits(0);
  }

  async function loadTrack(track: string) {
    setSwitching(true);
    try {
      const r = await cockpitFetch("/api/playground/track", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ track }),
      });
      if (r.ok) {
        const d = (await r.json()) as PlaygroundState & { ok: boolean };
        if (d.ok) {
          setState(d);
          resetSession();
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
      const r = await cockpitFetch("/api/playground/new-track", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ subject }),
      });
      if (r.ok) {
        const d = (await r.json()) as PlaygroundState & { ok: boolean };
        if (d.ok) {
          setState(d);
          resetSession();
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

  async function openLesson(n: SkillNode) {
    if (!active) return;
    setLesson({ key: n.key, name: n.name, html: "", loading: true, due: n.due, hasLesson: n.hasLesson });
    try {
      const r = await fetch(
        `/api/playground/lesson?track=${encodeURIComponent(active.track)}&skill=${encodeURIComponent(n.key)}`,
        { cache: "no-store" },
      );
      const d = (await r.json()) as { ok: boolean; markdown?: string };
      const html = d.ok && d.markdown ? renderMarkdownSafe(d.markdown) : "";
      setLesson((l) => (l && l.key === n.key ? { ...l, html, loading: false } : l));
    } catch {
      setLesson((l) => (l && l.key === n.key ? { ...l, html: "", loading: false } : l));
    }
  }

  function nodeClick(n: SkillNode) {
    if (n.state === "locked") return;
    if (n.hasLesson) openLesson(n);
    else if (n.due > 0) startDrill(n.key);
  }

  function startDrill(skill: string | null) {
    const cards =
      skill === null ? state.dueCards : state.dueCards.filter((c) => (c.skill ?? null) === skill);
    setLesson(null);
    setDrillSkill(skill);
    setQueue(cards);
    setIdx(0);
    setHits(0);
    setRevealed(false);
    setTab("drill");
  }

  async function grade(correct: boolean) {
    const c = queue[idx];
    if (!c || busy) return;
    setBusy(true);
    try {
      await cockpitFetch("/api/playground/grade", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ id: c.id, correct }),
      });
    } catch {
      /* still advance — local pass */
    }
    if (correct) setHits((h) => h + 1);
    setRevealed(false);
    setBusy(false);
    const nextIdx = idx + 1;
    setIdx(nextIdx);
    if (nextIdx >= queue.length) void refresh();
  }

  const card = queue[idx];
  const done = idx >= queue.length;
  const pct = Math.round(state.stats.retention * 100);

  return (
    <main className="mx-auto flex h-screen w-full max-w-3xl flex-col overflow-hidden px-10 py-8">
      <header className="mb-5 flex shrink-0 items-center justify-between">
        <div className="flex items-baseline gap-3">
          <h1 className="text-[17px] font-medium tracking-tight text-[var(--text)]">Learn</h1>
          <span className="text-[12px] text-[var(--text-faint)]">{trackLabel}</span>
        </div>
        <div className="flex items-baseline gap-4 text-[12px]">
          {(["path", "drill", "stats"] as Tab[]).map((t) => (
            <button
              key={t}
              onClick={() => {
                setLesson(null);
                setTab(t);
              }}
              className={tab === t && !lesson ? "text-accent" : "text-[var(--text-dim)] hover:text-accent"}
            >
              {t === "path" ? "learn" : t}
            </button>
          ))}
          <Link href="/dash" className="text-[var(--text-dim)] hover:text-accent">
            dash ›
          </Link>
        </div>
      </header>

      {/* track switcher */}
      <div className="mb-4 flex shrink-0 flex-wrap items-center gap-2 text-[12px]">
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
              placeholder="teach me something new — e.g. Arabic, statistics, philosophy"
              className="w-64 rounded-full border bg-transparent px-3 py-1 text-[12px] text-[var(--text)] outline-none"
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
      <div className="mb-6 flex shrink-0 items-center gap-5 text-[12px] text-[var(--text-dim)]">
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

      {/* ---- lesson view (teach-first) takes over when open ---- */}
      {lesson ? (
        <section className="flex min-h-0 flex-1 flex-col">
          <div className="mb-4 flex shrink-0 items-center justify-between">
            <button onClick={() => setLesson(null)} className="text-[12px] text-[var(--text-dim)] hover:text-accent">
              ‹ back to path
            </button>
            <span className="text-[11px] uppercase tracking-wide2 text-[var(--text-faint)]">lesson</span>
          </div>
          <div
            className="min-h-0 flex-1 overflow-y-auto rounded-xl border p-8"
            style={{ background: "var(--bg-raised)", borderColor: "var(--accent-edge)" }}
          >
            {lesson.loading ? (
              <p className="text-[13px] text-[var(--text-faint)]">Loading the lesson…</p>
            ) : lesson.html ? (
              <article
                className={PROSE}
                // eslint-disable-next-line react/no-danger
                dangerouslySetInnerHTML={{ __html: lesson.html }}
              />
            ) : (
              <div className="flex flex-col gap-3">
                <p className="text-[14px] text-[var(--text)]">No written lesson for {lesson.name} yet.</p>
                <p className="text-[12px] leading-relaxed text-[var(--text-faint)]">
                  Tonight&apos;s loop writes one. To learn it now, run{" "}
                  <span className="text-accent">/playground {lesson.name}</span> in Claude — the tutor
                  explains it from first principles and takes your questions.
                </p>
              </div>
            )}
          </div>
          <div className="mt-4 flex shrink-0 items-center justify-between">
            <p className="text-[11px] text-[var(--text-faint)]">
              Questions or want it deeper? Run{" "}
              <span className="text-accent">/playground {lesson.name}</span> in Claude.
            </p>
            {lesson.due > 0 && (
              <button
                onClick={() => startDrill(lesson.key)}
                className="rounded-lg border px-4 py-2 text-[12px] text-accent transition-colors hover:bg-[var(--accent)]/10"
                style={{ borderColor: "var(--accent-edge)" }}
              >
                Got the idea — review it ({lesson.due}) ›
              </button>
            )}
          </div>
        </section>
      ) : seeding ? (
        /* ---- seeding placeholder ---- */
        <section className="flex min-h-0 flex-1 flex-col items-center justify-center gap-3 text-center">
          <p className="text-[14px] text-[var(--text)]">Building “{active?.title}”.</p>
          <p className="max-w-md text-[12px] leading-relaxed text-[var(--text-faint)]">
            Tonight&apos;s loop writes the lessons and maps the skill tree for this subject — it&apos;s
            ready to learn by morning. Want it now? Run{" "}
            <span className="text-accent">/playground {active?.title}</span> in Claude.
          </p>
        </section>
      ) : tab === "path" ? (
        /* ---- skill tree (learn each, then review) ---- */
        <section className="flex min-h-0 flex-1 flex-col gap-1.5 overflow-y-auto">
          {skills.length === 0 ? (
            <p className="text-[12px] text-[var(--text-faint)]">
              No skill map yet for this track. Run{" "}
              <span className="text-accent">/playground {active?.title}</span> to build one.
            </p>
          ) : (
            <>
              <div className="mb-2 flex items-center justify-between">
                <span className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">
                  skill tree — learn each, then review
                </span>
                {state.stats.due > 0 && (
                  <button onClick={() => startDrill(null)} className="text-[11px] text-accent">
                    review all due ({state.stats.due}) ›
                  </button>
                )}
              </div>
              {skills.map((n) => {
                const clickable = n.state !== "locked" && (n.hasLesson || n.due > 0);
                const action =
                  n.state === "locked"
                    ? null
                    : n.hasLesson && !n.taught
                      ? "Learn ›"
                      : n.hasLesson
                        ? "Review ›"
                        : n.due > 0
                          ? "Review ›"
                          : null;
                return (
                  <button
                    key={n.key}
                    onClick={() => nodeClick(n)}
                    disabled={!clickable}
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
                          style={{ color: n.state === "locked" ? "var(--text-faint)" : "var(--text)" }}
                        >
                          {n.name}
                        </span>
                        {n.hardest && (
                          <span className="text-[10px] uppercase tracking-wide2 text-[#f59e0b]">hardest</span>
                        )}
                        {n.current && (
                          <span className="text-[10px] uppercase tracking-wide2 text-accent">← start here</span>
                        )}
                      </div>
                      <div
                        className="mt-1.5 h-1 overflow-hidden rounded-full"
                        style={{ background: "var(--accent-edge)" }}
                      >
                        <div
                          className="h-full rounded-full"
                          style={{
                            width: `${Math.round(n.mastery * 100)}%`,
                            background: n.state === "mastered" ? "var(--accent)" : "var(--accent-deep)",
                          }}
                        />
                      </div>
                    </div>
                    <span className="shrink-0 text-right text-[11px] tabular-nums">
                      {n.state === "locked" ? (
                        <span className="text-[var(--text-faint)]">locked</span>
                      ) : (
                        <span className="flex flex-col items-end">
                          {action && <span className="text-accent">{action}</span>}
                          <span className="text-[var(--text-faint)]">
                            {n.state === "mastered"
                              ? "mastered"
                              : n.taught
                                ? `${Math.round(n.mastery * 100)}%`
                                : n.hasLesson
                                  ? "lesson ready"
                                  : "soon"}
                            {n.due > 0 ? ` · ${n.due} due` : ""}
                          </span>
                        </span>
                      )}
                    </span>
                  </button>
                );
              })}
            </>
          )}
        </section>
      ) : tab === "drill" ? (
        /* ---- review (drill what's been taught) ---- */
        <section className="flex min-h-0 flex-1 flex-col overflow-y-auto">
          {!card || done ? (
            <div className="flex flex-1 flex-col items-center justify-center gap-3 text-center">
              <p className="text-[14px] text-[var(--text)]">
                {queue.length === 0
                  ? "Nothing queued — open a skill on the path to learn it, then review."
                  : `Done — ${hits}/${queue.length} this round.`}
              </p>
              <p className="max-w-md text-[12px] leading-relaxed text-[var(--text-faint)]">
                Reviewing locks in what the lesson taught. Tonight&apos;s loop adds more for{" "}
                <span className="text-[var(--text-dim)]">{trackLabel}</span>, focused on what you
                missed. For a full explanation or a new subject, run{" "}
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
                    ? skills.find((s) => s.key === drillSkill)?.name ?? "review"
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
                    Try to answer from the lesson, then reveal.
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
                        Didn&apos;t have it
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
        <section className="flex min-h-0 flex-1 flex-col gap-6 overflow-y-auto">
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
                <div className="text-[24px] font-medium tabular-nums text-[var(--text)]">{s.value}</div>
                <div className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">{s.label}</div>
              </div>
            ))}
          </div>

          <div>
            <div className="mb-2 flex items-baseline justify-between text-[11px]">
              <span className="uppercase tracking-wide2 text-[var(--text-faint)]">retention</span>
              <span className="tabular-nums text-[var(--text-dim)]">{pct}%</span>
            </div>
            <div className="h-1.5 overflow-hidden rounded-full" style={{ background: "var(--accent-edge)" }}>
              <div className="h-full rounded-full" style={{ width: `${pct}%`, background: "var(--accent)" }} />
            </div>
          </div>

          <div>
            <h2 className="mb-2 text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">weak spots</h2>
            {state.weakSpots.length === 0 ? (
              <p className="text-[12px] text-[var(--text-faint)]">none logged yet — they appear as you miss cards.</p>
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
            <h2 className="mb-2 text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">recent sessions</h2>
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
