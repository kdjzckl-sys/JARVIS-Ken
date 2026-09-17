"use client";

import { useCallback, useEffect, useRef, useState } from "react";
import Link from "next/link";
import { buildRollup } from "@/lib/rollup";
import { GoalsBoard } from "@/components/dashboard/GoalsBoard";
import { NonNegotiablesPanel } from "@/components/dashboard/NonNegotiablesPanel";
import type { AgentActivity } from "@/lib/agentsActivity";
import type { KpiBoard } from "@/lib/kpis";
import type { Goal } from "@/lib/goals";
import type { VaultSearchResult } from "@/lib/vault";
import { cockpitFetch } from "@/lib/cockpitFetch";

/** "2026-06-06 15:18" → "Jun 6, 15:18"; "2026-06-05" → "Jun 5". */
function fmt(ts: string | null): string {
  if (!ts) return "—";
  const m = /^(\d{4})-(\d{2})-(\d{2})(?:[ T](\d{2}:\d{2}))?/.exec(ts);
  if (!m) return ts;
  const months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  const mon = months[Number(m[2]) - 1] ?? m[2];
  return m[4] ? `${mon} ${Number(m[3])}, ${m[4]}` : `${mon} ${Number(m[3])}`;
}

/**
 * The cockpit index: one cross-business rollup screen. Server seeds it with a
 * snapshot; this client polls /api/agents + /api/kpis (all businesses) every 4s
 * and recomputes the rollup, so the home view is live without per-tile polling.
 */
export function RollupClient({
  initialAgents,
  initialBoards,
  initialGoals = [],
}: {
  initialAgents: AgentActivity[];
  initialBoards: KpiBoard[];
  initialGoals?: Goal[];
}) {
  const [agents, setAgents] = useState(initialAgents);
  const [boards, setBoards] = useState(initialBoards);
  const [goals, setGoals] = useState<Goal[]>(initialGoals);

  type Escalation = { id: string; from: string; severity: string; surface: string; headline: string; brief: string; relay_to?: string; ts: string };
  type PendingQuestion = { id: string; from: string; question: string; brief: string; ts: string };
  const [escalations, setEscalations] = useState<Escalation[]>([]);
  const [pendingQuestions, setPendingQuestions] = useState<PendingQuestion[]>([]);
  // Answer-a-flag state (shared by escalations + questions). answerText = the
  // decision; answerTo = comma-separated agent codename(s) to relay it to.
  const [answerText, setAnswerText] = useState<Record<string, string>>({});
  const [answerTo, setAnswerTo] = useState<Record<string, string>>({});
  const [answerStatus, setAnswerStatus] = useState<Record<string, "idle" | "sending" | "sent">>({});
  // Escalations answered this session — filtered out of the poll so an answered
  // flag card disappears (status.json keeps it in its last-10 until it ages out).
  const [answeredIds, setAnsweredIds] = useState<Set<string>>(new Set());

  // Immediate goals re-fetch — called by GoalsBoard right after a create/assign/
  // remove/run so the card reflects the mutation without waiting for the 4s tick.
  const refreshGoals = useCallback(async () => {
    try {
      const r = await fetch("/api/goals", { cache: "no-store" });
      if (r.ok) {
        const d = (await r.json()) as { goals?: Goal[] };
        if (d.goals) setGoals(d.goals);
      }
    } catch {
      /* keep last good snapshot */
    }
  }, []);

  useEffect(() => {
    let cancelled = false;
    const tick = async () => {
      try {
        const [aRes, kRes, sRes, gRes] = await Promise.all([
          fetch("/api/agents", { cache: "no-store" }),
          fetch("/api/kpis", { cache: "no-store" }),
          fetch("/api/status", { cache: "no-store" }),
          fetch("/api/goals", { cache: "no-store" }),
        ]);
        if (aRes.ok) {
          const d = (await aRes.json()) as { agents?: AgentActivity[] };
          if (!cancelled && d.agents) setAgents(d.agents);
        }
        if (kRes.ok) {
          const d = (await kRes.json()) as { boards?: KpiBoard[] };
          if (!cancelled && d.boards) setBoards(d.boards);
        }
        if (gRes.ok) {
          const d = (await gRes.json()) as { goals?: Goal[] };
          if (!cancelled && d.goals) setGoals(d.goals);
        }
        if (sRes.ok) {
          const d = (await sRes.json()) as { pending_escalations?: Escalation[]; pending_questions?: PendingQuestion[] };
          if (!cancelled) {
            setEscalations(d.pending_escalations ?? []);
            setPendingQuestions(d.pending_questions ?? []);
          }
        }
      } catch {
        // keep last good snapshot
      }
    };
    const id = window.setInterval(tick, 4000);
    tick();
    return () => {
      cancelled = true;
      window.clearInterval(id);
    };
  }, []);

  // Answer a Chairman flag (escalation or question) and relay the decision to
  // the named agent(s). One endpoint handles both: it closes the question loop
  // (if any) AND fires an agent.dispatch carrying the answer. `kind` only drives
  // the optimistic client cleanup.
  async function submitAnswer(id: string, kind: "escalation" | "question") {
    const text = answerText[id]?.trim();
    if (!text) return;
    const to = (answerTo[id] ?? "").trim(); // "" → recorded, no relay
    setAnswerStatus((s) => ({ ...s, [id]: "sending" }));
    try {
      const res = await cockpitFetch("/api/flag-answer", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ id, text, to }),
      });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      setAnswerStatus((s) => ({ ...s, [id]: "sent" }));
      if (kind === "question") {
        setPendingQuestions((qs) => qs.filter((q) => q.id !== id));
      } else {
        setAnsweredIds((prev) => new Set(prev).add(id));
      }
    } catch {
      setAnswerStatus((s) => ({ ...s, [id]: "idle" }));
    }
  }

  // Vault search state
  const [query, setQuery] = useState("");
  const [searchResults, setSearchResults] = useState<VaultSearchResult[]>([]);
  const [searching, setSearching] = useState(false);
  const debounceRef = useRef<ReturnType<typeof setTimeout> | null>(null);

  useEffect(() => {
    if (debounceRef.current) clearTimeout(debounceRef.current);
    if (!query || query.trim().length < 2) { setSearchResults([]); return; }
    debounceRef.current = setTimeout(async () => {
      setSearching(true);
      try {
        const res = await fetch(`/api/vault/search?q=${encodeURIComponent(query)}&limit=5`);
        if (res.ok) {
          const d = (await res.json()) as { results?: VaultSearchResult[] };
          setSearchResults(d.results ?? []);
        }
      } catch { /* keep last */ }
      setSearching(false);
    }, 300);
  }, [query]);

  const { businesses, briefs, errors } = buildRollup(agents, boards);

  return (
    <main className="flex h-screen w-screen flex-col overflow-hidden">
      <header className="flex items-center justify-between px-10 py-5">
        <h1 className="text-[17px] font-medium tracking-tight text-[var(--text)]">
          Command
          <span className="ml-2 text-[var(--text-faint)]">· dashboards</span>
        </h1>
        <div className="flex items-baseline gap-4">
          <Link
            href="/learn"
            className="text-[12px] uppercase tracking-wide2 text-[var(--text-dim)] hover:text-accent"
          >
            learn ›
          </Link>
          <Link
            href="/markets"
            className="text-[12px] uppercase tracking-wide2 text-[var(--text-dim)] hover:text-accent"
          >
            markets ›
          </Link>
          <Link
            href="/dash/leads"
            className="text-[12px] uppercase tracking-wide2 text-[var(--text-dim)] hover:text-accent"
          >
            leads ›
          </Link>
          <Link
            href="/"
            className="text-[12px] uppercase tracking-wide2 text-[var(--text-dim)] hover:text-accent"
          >
            orb ›
          </Link>
        </div>
      </header>

      <section className="flex-1 overflow-y-auto px-8 pb-8">
        {/* Goals — the morning lead: what the loops advanced overnight */}
        <GoalsBoard goals={goals} onChanged={refreshGoals} />

        {/* Self — the non-negotiables. Self-fetching, so the dashboard's server
            payload is unchanged. It sits above the business panels on purpose:
            every other OS borrows against this one, and it is the only number
            that cannot be made up later. */}
        <NonNegotiablesPanel />

        {/* Agent escalations — answerable: type a decision + relay it to an agent */}
        {escalations.filter((esc) => !answeredIds.has(esc.id)).map((esc) => (
          <div key={esc.id} className="mb-3 flex flex-col gap-1 rounded-lg border border-red-500/60 bg-red-950/40 p-4">
            <div className="flex items-baseline justify-between">
              <span className="text-[11px] font-semibold uppercase tracking-wide2 text-red-300">
                [{esc.severity}] {esc.from} — {esc.surface}
              </span>
              <span className="text-[10px] text-red-400/60">{fmt(esc.ts)}</span>
            </div>
            <span className="text-[12px] text-red-100">{esc.headline}</span>
            <span className="truncate text-[10px] text-red-400/70">Brief: {esc.brief}</span>
            {answerStatus[esc.id] === "sent" ? (
              <span className="mt-1 text-[11px] text-green-400">answered ✓ {answerTo[esc.id] ? `→ ${answerTo[esc.id]}` : ""}</span>
            ) : (
              <div className="mt-2 flex flex-col gap-2 sm:flex-row">
                <input
                  type="text"
                  value={answerText[esc.id] ?? ""}
                  onChange={(e) => setAnswerText((r) => ({ ...r, [esc.id]: e.target.value }))}
                  onKeyDown={(e) => e.key === "Enter" && submitAnswer(esc.id, "escalation")}
                  placeholder="Your decision…"
                  className="flex-1 rounded border border-red-500/50 bg-transparent px-2 py-1 text-[12px] text-red-50 placeholder-red-400/50 outline-none focus:border-red-300"
                />
                <input
                  type="text"
                  value={answerTo[esc.id] ?? esc.relay_to ?? ""}
                  onChange={(e) => setAnswerTo((r) => ({ ...r, [esc.id]: e.target.value }))}
                  onKeyDown={(e) => e.key === "Enter" && submitAnswer(esc.id, "escalation")}
                  placeholder="relay to (agent)"
                  className="w-full rounded border border-red-500/50 bg-transparent px-2 py-1 text-[12px] text-red-50 placeholder-red-400/50 outline-none focus:border-red-300 sm:w-40"
                />
                <button
                  onClick={() => submitAnswer(esc.id, "escalation")}
                  disabled={answerStatus[esc.id] === "sending"}
                  className="rounded border border-red-400/70 px-3 py-1 text-[11px] uppercase tracking-wide2 text-red-100 disabled:opacity-50"
                >
                  {answerStatus[esc.id] === "sending" ? "…" : "answer + relay"}
                </button>
              </div>
            )}
          </div>
        ))}

        {/* Agent questions awaiting reply — answering also relays to the asker */}
        {pendingQuestions.map((q) => (
          <div key={q.id} className="mb-3 rounded-lg border p-4" style={{ borderColor: "var(--accent-edge)", background: "var(--bg-raised)" }}>
            <div className="flex items-baseline justify-between mb-1">
              <span className="text-[11px] uppercase tracking-wide2 text-accent">question from {q.from}</span>
              <span className="text-[10px] text-[var(--text-faint)]">{fmt(q.ts)}</span>
            </div>
            <p className="text-[12px] text-[var(--text)] mb-2">{q.question}</p>
            {answerStatus[q.id] === "sent" ? (
              <span className="text-[11px] text-green-400">answered ✓ {answerTo[q.id] ? `→ ${answerTo[q.id]}` : ""}</span>
            ) : (
              <div className="flex flex-col gap-2 sm:flex-row">
                <input
                  type="text"
                  value={answerText[q.id] ?? ""}
                  onChange={(e) => setAnswerText((r) => ({ ...r, [q.id]: e.target.value }))}
                  onKeyDown={(e) => e.key === "Enter" && submitAnswer(q.id, "question")}
                  placeholder="Your answer…"
                  className="flex-1 rounded border bg-transparent px-2 py-1 text-[12px] text-[var(--text)] placeholder-[var(--text-faint)] outline-none focus:border-accent"
                  style={{ borderColor: "var(--accent-edge)" }}
                />
                <input
                  type="text"
                  value={answerTo[q.id] ?? q.from ?? ""}
                  onChange={(e) => setAnswerTo((r) => ({ ...r, [q.id]: e.target.value }))}
                  onKeyDown={(e) => e.key === "Enter" && submitAnswer(q.id, "question")}
                  placeholder="relay to (agent)"
                  className="w-full rounded border bg-transparent px-2 py-1 text-[12px] text-[var(--text)] placeholder-[var(--text-faint)] outline-none focus:border-accent sm:w-40"
                  style={{ borderColor: "var(--accent-edge)" }}
                />
                <button
                  onClick={() => submitAnswer(q.id, "question")}
                  disabled={answerStatus[q.id] === "sending"}
                  className="rounded px-3 py-1 text-[11px] uppercase tracking-wide2 text-accent border disabled:opacity-50"
                  style={{ borderColor: "var(--accent-edge)" }}
                >
                  {answerStatus[q.id] === "sending" ? "…" : "answer + relay"}
                </button>
              </div>
            )}
          </div>
        ))}

        {errors.length > 0 ? (
          <div className="mb-4 flex flex-col gap-1 rounded-lg border border-red-500/40 bg-red-950/30 p-4">
            <span className="text-[10px] uppercase tracking-wide2 text-red-300">
              {errors.length} agent{errors.length > 1 ? "s" : ""} in error
            </span>
            {errors.map((e) => (
              <span key={e.codename} className="text-[12px] text-red-200">
                <span className="uppercase tracking-wide2">{e.label}</span>
                <span className="text-red-300/70"> — {e.message}</span>
              </span>
            ))}
          </div>
        ) : null}

        <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-4">
          {businesses.map((b) => (
            <Link
              key={b.business}
              href={`/dash/${b.business}`}
              className="flex flex-col gap-2 rounded-lg border p-5 transition-colors hover:border-accent"
              style={{ background: "var(--bg-raised)", borderColor: "var(--accent-edge)" }}
            >
              <div className="flex items-baseline justify-between">
                <span className="text-accent text-[15px] font-medium tracking-wide2 uppercase">
                  {b.label}
                </span>
                {b.error > 0 ? (
                  <span className="text-[11px] text-red-400">{b.error} err</span>
                ) : b.working > 0 ? (
                  <span className="text-[11px] text-accent">{b.working} live</span>
                ) : null}
              </div>
              <span className="text-[12px] text-[var(--text-dim)]">
                {b.total} agents · {b.working > 0 ? `${b.working} working` : "all idle"}
              </span>
              {b.headlineKpi ? (
                <span className="text-[12px] text-[var(--text)]">
                  {b.headlineKpi.label}:{" "}
                  <span className="tabular-nums">{b.headlineKpi.value}</span>
                </span>
              ) : null}
              <span className="text-[11px] text-[var(--text-faint)]">
                last activity {fmt(b.lastActivity)}
              </span>
            </Link>
          ))}
        </div>

        <div className="mt-6">
          <h2 className="mb-2 text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">
            recent briefs
          </h2>
          {briefs.length === 0 ? (
            <span className="text-[12px] text-[var(--text-faint)]">
              no briefs yet
            </span>
          ) : (
            <div className="flex flex-col divide-y" style={{ borderColor: "var(--accent-edge)" }}>
              {briefs.map((br) => (
                <Link
                  key={`${br.codename}-${br.path}`}
                  href={`/brief?path=${encodeURIComponent(br.path)}`}
                  className="flex items-center gap-3 py-2 hover:text-accent"
                  style={{ borderColor: "var(--accent-edge)" }}
                >
                  <span
                    className="inline-block h-2 w-2 shrink-0 rounded-full"
                    style={{ background: br.color }}
                  />
                  <span
                    className="w-20 shrink-0 text-[12px] uppercase tracking-wide2"
                    style={{ color: br.color }}
                  >
                    {br.label}
                  </span>
                  <span className="flex-1 truncate text-[12px] text-[var(--text-dim)]">
                    {br.path.split("/").slice(-2, -1)[0]?.replace(/^\d{4}-\d{2}-\d{2}-/, "") ??
                      br.path}
                  </span>
                  <span className="shrink-0 text-[10px] text-[var(--text-faint)]">
                    {fmt(br.ts)}
                  </span>
                </Link>
              ))}
            </div>
          )}
        </div>
        <div className="mt-6">
          <h2 className="mb-2 text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">
            vault search
          </h2>
          <input
            type="text"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="search wiki + briefs…"
            className="w-full rounded border bg-transparent px-3 py-1.5 text-[12px] text-[var(--text)] placeholder-[var(--text-faint)] outline-none focus:border-accent"
            style={{ borderColor: "var(--accent-edge)" }}
          />
          {searchResults.length > 0 && (
            <div className="mt-2 flex flex-col divide-y" style={{ borderColor: "var(--accent-edge)" }}>
              {searchResults.map((r) => (
                <div key={`${r.file}-${r.line}`} className="py-2">
                  <div className="truncate text-[11px] text-accent">{r.file}</div>
                  <div className="mt-0.5 truncate text-[11px] text-[var(--text-dim)]">{r.snippet}</div>
                </div>
              ))}
            </div>
          )}
          {searching && (
            <span className="mt-1 block text-[10px] text-[var(--text-faint)]">searching…</span>
          )}
          {!searching && query.trim().length >= 2 && searchResults.length === 0 && (
            <span className="mt-1 block text-[10px] text-[var(--text-faint)]">no results</span>
          )}
        </div>
      </section>
    </main>
  );
}
