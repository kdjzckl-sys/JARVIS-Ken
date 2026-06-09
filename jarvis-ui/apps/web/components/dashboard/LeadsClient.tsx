"use client";

import { useEffect, useMemo, useState } from "react";
import Link from "next/link";
import type { Lead, LeadsSummary } from "@/lib/leads";

/**
 * The BMW leads table inside the agent dashboard. Seeded server-side, then
 * polls /api/leads (slow — leads change only when BMW ships a run) and handles
 * search, the outbound-ready / new-50 filters, state filter, and sort entirely
 * client-side over the in-memory list.
 */
export function LeadsClient({
  initialLeads,
  initialSummary,
}: {
  initialLeads: Lead[];
  initialSummary: LeadsSummary;
}) {
  const [leads, setLeads] = useState(initialLeads);
  const [summary, setSummary] = useState(initialSummary);
  const [q, setQ] = useState("");
  const [readyOnly, setReadyOnly] = useState(false);
  const [newOnly, setNewOnly] = useState(false);
  const [state, setState] = useState<string>("");

  useEffect(() => {
    let cancelled = false;
    const tick = async () => {
      try {
        const res = await fetch("/api/leads", { cache: "no-store" });
        if (res.ok) {
          const d = (await res.json()) as {
            leads?: Lead[];
            summary?: LeadsSummary;
          };
          if (!cancelled && d.leads && d.summary) {
            setLeads(d.leads);
            setSummary(d.summary);
          }
        }
      } catch {
        // keep last good snapshot
      }
    };
    const id = window.setInterval(tick, 30000);
    return () => {
      cancelled = true;
      window.clearInterval(id);
    };
  }, []);

  const states = useMemo(
    () => Object.keys(summary.byState).sort((a, b) => summary.byState[b] - summary.byState[a]),
    [summary.byState],
  );

  const filtered = useMemo(() => {
    const needle = q.trim().toLowerCase();
    return leads.filter((l) => {
      if (readyOnly && !(l.dmName && l.phone)) return false;
      if (newOnly && l.source !== "new-50") return false;
      if (state && l.hqState !== state) return false;
      if (needle) {
        const hay = `${l.company} ${l.dmName} ${l.hqCity} ${l.hqState} ${l.title} ${l.signal}`.toLowerCase();
        if (!hay.includes(needle)) return false;
      }
      return true;
    });
  }, [leads, q, readyOnly, newOnly, state]);

  return (
    <main className="flex h-screen w-screen flex-col overflow-hidden">
      <header className="flex items-center justify-between px-8 py-4">
        <div className="flex items-baseline gap-3">
          <Link
            href="/dash"
            className="text-[12px] uppercase tracking-wide2 text-[var(--text-dim)] hover:text-accent"
          >
            ‹ dashboards
          </Link>
          <h1 className="text-accent text-[18px] font-medium tracking-wide2 uppercase">
            BMW Leads
          </h1>
          <span className="text-[11px] text-[var(--text-faint)]">
            {summary.fromMaster} master · {summary.fromNew50} new-50
            {summary.new50Overlap > 0 ? ` · ${summary.new50Overlap} dup dropped` : ""}
          </span>
        </div>
        <Link
          href="/"
          className="text-[12px] uppercase tracking-wide2 text-[var(--text-dim)] hover:text-accent"
        >
          orb ›
        </Link>
      </header>

      {/* Summary chips */}
      <div className="flex flex-wrap gap-2 px-8 pb-3">
        <Stat label="total" value={summary.total} />
        <Stat label="named DM" value={summary.withDm} />
        <Stat label="phone" value={summary.withPhone} />
        <Stat label="outbound-ready" value={summary.outboundReady} accent />
        <Stat label="dated signal" value={summary.withSignalDate} />
      </div>

      {/* Controls */}
      <div className="flex flex-wrap items-center gap-3 px-8 pb-3">
        <input
          value={q}
          onChange={(e) => setQ(e.target.value)}
          placeholder="search company, DM, city, signal…"
          className="w-72 rounded-md border bg-transparent px-3 py-1.5 text-[13px] text-[var(--text)] outline-none focus:border-accent"
          style={{ borderColor: "var(--accent-edge)" }}
        />
        <Toggle on={readyOnly} onClick={() => setReadyOnly((v) => !v)} label="outbound-ready only" />
        <Toggle on={newOnly} onClick={() => setNewOnly((v) => !v)} label="new-50 only" />
        <select
          value={state}
          onChange={(e) => setState(e.target.value)}
          className="rounded-md border bg-transparent px-2 py-1.5 text-[12px] text-[var(--text)] outline-none focus:border-accent"
          style={{ borderColor: "var(--accent-edge)" }}
        >
          <option value="" style={{ background: "var(--bg-raised)" }}>
            all states
          </option>
          {states.map((s) => (
            <option key={s} value={s} style={{ background: "var(--bg-raised)" }}>
              {s} ({summary.byState[s]})
            </option>
          ))}
        </select>
        <span className="text-[11px] text-[var(--text-faint)]">
          {filtered.length} shown
        </span>
      </div>

      {/* Table */}
      <section className="flex-1 overflow-auto px-8 pb-6">
        <table className="w-full border-collapse text-[12px]">
          <thead className="sticky top-0" style={{ background: "var(--bg)" }}>
            <tr className="text-left text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">
              <Th>Company</Th>
              <Th>Decision-maker</Th>
              <Th>Phone</Th>
              <Th>Loc</Th>
              <Th>Signal</Th>
              <Th>Src</Th>
            </tr>
          </thead>
          <tbody>
            {filtered.map((l, i) => (
              <tr
                key={`${l.company}-${i}`}
                className="border-t align-top hover:bg-[var(--bg-raised)]"
                style={{ borderColor: "var(--accent-edge)" }}
              >
                <td className="py-2 pr-3">
                  <div className="text-[var(--text)]">{l.company}</div>
                  <div className="text-[10px] text-[var(--text-faint)]">
                    {l.industry}
                    {l.headcount ? ` · ${l.headcount}` : ""}
                  </div>
                </td>
                <td className="py-2 pr-3">
                  {l.dmName ? (
                    <>
                      <div className="text-[var(--text-dim)]">{l.dmName}</div>
                      <div className="text-[10px] text-[var(--text-faint)]">{l.title}</div>
                    </>
                  ) : (
                    <span className="text-[var(--text-faint)]">—</span>
                  )}
                </td>
                <td className="py-2 pr-3 tabular-nums">
                  {l.phone ? (
                    <>
                      <div className="text-[var(--text-dim)]">{l.phone}</div>
                      {l.phoneConfidence ? (
                        <div className="text-[10px] text-[var(--text-faint)]">
                          {l.phoneConfidence}
                        </div>
                      ) : null}
                    </>
                  ) : (
                    <span className="text-[var(--text-faint)]">—</span>
                  )}
                </td>
                <td className="py-2 pr-3 text-[var(--text-dim)] whitespace-nowrap">
                  {[l.hqCity, l.hqState].filter(Boolean).join(", ") || "—"}
                </td>
                <td className="py-2 pr-3">
                  <div className="max-w-md text-[var(--text-dim)] line-clamp-2">
                    {l.signal || "—"}
                  </div>
                  {l.signalDate ? (
                    <div className="text-[10px] text-accent">{l.signalDate}</div>
                  ) : null}
                </td>
                <td className="py-2 pr-1 whitespace-nowrap">
                  <span
                    className="text-[10px] uppercase tracking-wide2"
                    style={{ color: l.source === "new-50" ? "var(--accent)" : "var(--text-faint)" }}
                  >
                    {l.source}
                  </span>
                </td>
              </tr>
            ))}
            {filtered.length === 0 ? (
              <tr>
                <td colSpan={6} className="py-8 text-center text-[var(--text-faint)]">
                  no leads match
                </td>
              </tr>
            ) : null}
          </tbody>
        </table>
      </section>
    </main>
  );
}

function Stat({ label, value, accent }: { label: string; value: number; accent?: boolean }) {
  return (
    <div
      className="flex items-baseline gap-1.5 rounded-md border px-3 py-1"
      style={{ background: "var(--bg-raised)", borderColor: "var(--accent-edge)" }}
    >
      <span
        className="text-[15px] font-medium tabular-nums"
        style={{ color: accent ? "var(--accent)" : "var(--text)" }}
      >
        {value}
      </span>
      <span className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">
        {label}
      </span>
    </div>
  );
}

function Toggle({ on, onClick, label }: { on: boolean; onClick: () => void; label: string }) {
  return (
    <button
      onClick={onClick}
      className="rounded-md border px-3 py-1.5 text-[12px] uppercase tracking-wide2 transition-colors"
      style={{
        borderColor: on ? "var(--accent)" : "var(--accent-edge)",
        color: on ? "var(--accent)" : "var(--text-dim)",
        background: on ? "var(--bg-raised)" : "transparent",
      }}
    >
      {label}
    </button>
  );
}

function Th({ children }: { children: React.ReactNode }) {
  return <th className="py-2 pr-3 font-normal">{children}</th>;
}
