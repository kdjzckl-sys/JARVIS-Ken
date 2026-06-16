"use client";

import { useEffect, useRef, useState } from "react";
import Link from "next/link";
import { buildRollup } from "@/lib/rollup";
import type { AgentActivity } from "@/lib/agentsActivity";
import type { KpiBoard } from "@/lib/kpis";
import type { VaultSearchResult } from "@/lib/vault";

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
}: {
  initialAgents: AgentActivity[];
  initialBoards: KpiBoard[];
}) {
  const [agents, setAgents] = useState(initialAgents);
  const [boards, setBoards] = useState(initialBoards);

  useEffect(() => {
    let cancelled = false;
    const tick = async () => {
      try {
        const [aRes, kRes] = await Promise.all([
          fetch("/api/agents", { cache: "no-store" }),
          fetch("/api/kpis", { cache: "no-store" }),
        ]);
        if (aRes.ok) {
          const d = (await aRes.json()) as { agents?: AgentActivity[] };
          if (!cancelled && d.agents) setAgents(d.agents);
        }
        if (kRes.ok) {
          const d = (await kRes.json()) as { boards?: KpiBoard[] };
          if (!cancelled && d.boards) setBoards(d.boards);
        }
      } catch {
        // keep last good snapshot
      }
    };
    const id = window.setInterval(tick, 4000);
    return () => {
      cancelled = true;
      window.clearInterval(id);
    };
  }, []);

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
      <header className="flex items-center justify-between px-8 py-4">
        <h1 className="text-accent text-[18px] font-medium tracking-wide2 uppercase">
          Agent Dashboards
        </h1>
        <div className="flex items-baseline gap-4">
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
