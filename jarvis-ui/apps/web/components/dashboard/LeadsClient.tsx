"use client";

import { useEffect, useMemo, useState } from "react";
import Link from "next/link";
import type { Lead, LeadsSummary, D2dLead, D2dSummary } from "@/lib/leads";
import { BAND_COLOR, PRIORITY_COLOR, type Band } from "@/config/pipelines";
import { etToday } from "@/lib/day.mjs";

type Source = "all" | "bmw" | "d2d";

/**
 * The leads table inside the agent dashboard. Two sources behind one search box:
 * BMW's B2B real-estate leads and Kenneth's own D2D field-sales tracker (Lambo's
 * `internships` deals). Seeded server-side, then polls /api/leads and filters
 * both lists client-side. The source switcher scopes which table(s) show; the
 * search box always filters whatever is visible, so "all" searches both at once.
 */
export function LeadsClient({
  initialLeads,
  initialSummary,
  initialD2d,
  initialD2dSummary,
}: {
  initialLeads: Lead[];
  initialSummary: LeadsSummary;
  initialD2d: D2dLead[];
  initialD2dSummary: D2dSummary;
}) {
  const [leads, setLeads] = useState(initialLeads);
  const [summary, setSummary] = useState(initialSummary);
  const [d2d, setD2d] = useState(initialD2d);
  const [d2dSummary, setD2dSummary] = useState(initialD2dSummary);
  const [source, setSource] = useState<Source>("all");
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
            d2d?: { leads?: D2dLead[]; summary?: D2dSummary };
          };
          if (!cancelled) {
            if (d.leads && d.summary) {
              setLeads(d.leads);
              setSummary(d.summary);
            }
            if (d.d2d?.leads && d.d2d.summary) {
              setD2d(d.d2d.leads);
              setD2dSummary(d.d2d.summary);
            }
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

  const showBmw = source === "all" || source === "bmw";
  const showD2d = source === "all" || source === "d2d";

  const filteredBmw = useMemo(() => {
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

  const filteredD2d = useMemo(() => {
    const needle = q.trim().toLowerCase();
    return d2d.filter((l) => {
      if (needle) {
        const hay = `${l.name} ${l.where} ${l.stage} ${l.nextAction} ${l.area} ${l.notes}`.toLowerCase();
        if (!hay.includes(needle)) return false;
      }
      return true;
    });
  }, [d2d, q]);

  const shownCount = (showBmw ? filteredBmw.length : 0) + (showD2d ? filteredD2d.length : 0);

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
            Leads
          </h1>
          <span className="text-[11px] text-[var(--text-faint)]">
            {summary.total} BMW · {d2dSummary.total} D2D
          </span>
        </div>
        <div className="flex items-center gap-4">
          <Link
            href="/pipeline"
            className="text-[12px] uppercase tracking-wide2 text-[var(--text-dim)] hover:text-accent"
          >
            pipeline ›
          </Link>
          <Link
            href="/"
            className="text-[12px] uppercase tracking-wide2 text-[var(--text-dim)] hover:text-accent"
          >
            orb ›
          </Link>
        </div>
      </header>

      {/* Source switcher */}
      <div className="flex items-center gap-1 px-8 pb-3">
        {(["all", "bmw", "d2d"] as Source[]).map((s) => (
          <button
            key={s}
            onClick={() => setSource(s)}
            className="rounded px-3 py-1 text-[11px] uppercase tracking-wide2 transition-colors"
            style={{
              color: source === s ? "var(--bg)" : "var(--text-dim)",
              background: source === s ? "var(--accent)" : "transparent",
              border: `1px solid ${source === s ? "var(--accent)" : "var(--accent-edge)"}`,
            }}
          >
            {s === "all" ? "all" : s === "bmw" ? "BMW · B2B" : "D2D · field"}
          </button>
        ))}
        <span className="ml-2 text-[11px] text-[var(--text-faint)]">{shownCount} shown</span>
      </div>

      {/* Summary chips — scoped to visible source(s) */}
      <div className="flex flex-wrap gap-2 px-8 pb-3">
        {showBmw ? (
          <>
            <Stat label="bmw total" value={summary.total} />
            <Stat label="named DM" value={summary.withDm} />
            <Stat label="phone" value={summary.withPhone} />
            <Stat label="outbound-ready" value={summary.outboundReady} accent />
          </>
        ) : null}
        {showD2d ? (
          <>
            <Stat label="d2d open" value={d2dSummary.open} />
            <Stat label="hot" value={d2dSummary.hot} accent />
            <Stat label="overdue" value={d2dSummary.overdue} />
            <Stat label="closed" value={d2dSummary.closed} />
          </>
        ) : null}
      </div>

      {/* Controls */}
      <div className="flex flex-wrap items-center gap-3 px-8 pb-3">
        <input
          value={q}
          onChange={(e) => setQ(e.target.value)}
          placeholder={
            source === "d2d"
              ? "search name, where, stage, area…"
              : source === "bmw"
                ? "search company, DM, city, signal…"
                : "search both — company, name, signal, area…"
          }
          className="w-72 rounded-md border bg-transparent px-3 py-1.5 text-[13px] text-[var(--text)] outline-none focus:border-accent"
          style={{ borderColor: "var(--accent-edge)" }}
        />
        {showBmw ? (
          <>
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
          </>
        ) : null}
      </div>

      {/* Tables */}
      <section className="flex-1 overflow-auto px-8 pb-6">
        {showBmw ? (
          <>
            {source === "all" ? (
              <SectionLabel label="BMW · B2B" count={filteredBmw.length} />
            ) : null}
            <BmwTable leads={filteredBmw} />
          </>
        ) : null}

        {showD2d ? (
          <>
            {source === "all" ? (
              <SectionLabel label="D2D · field sales" count={filteredD2d.length} top={showBmw} />
            ) : null}
            <D2dTable leads={filteredD2d} />
          </>
        ) : null}
      </section>
    </main>
  );
}

function SectionLabel({ label, count, top }: { label: string; count: number; top?: boolean }) {
  return (
    <div className={`flex items-baseline gap-2 pb-2 ${top ? "pt-6" : ""}`}>
      <span className="text-[11px] uppercase tracking-wide2 text-accent">{label}</span>
      <span className="text-[10px] text-[var(--text-faint)]">{count}</span>
    </div>
  );
}

function BmwTable({ leads }: { leads: Lead[] }) {
  return (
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
        {leads.map((l, i) => (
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
                    <div className="text-[10px] text-[var(--text-faint)]">{l.phoneConfidence}</div>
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
              <div className="max-w-md text-[var(--text-dim)] line-clamp-2">{l.signal || "—"}</div>
              {l.signalDate ? <div className="text-[10px] text-accent">{l.signalDate}</div> : null}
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
        {leads.length === 0 ? (
          <tr>
            <td colSpan={6} className="py-8 text-center text-[var(--text-faint)]">
              no BMW leads match
            </td>
          </tr>
        ) : null}
      </tbody>
    </table>
  );
}

function D2dTable({ leads }: { leads: D2dLead[] }) {
  // Hoisted out of the row loop: it is one value for the whole table, and
  // recomputing an Intl formatter per row is pure waste.
  const today = etToday();
  return (
    <table className="w-full border-collapse text-[12px]">
      <thead className="sticky top-0" style={{ background: "var(--bg)" }}>
        <tr className="text-left text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">
          <Th>Name</Th>
          <Th>Where</Th>
          <Th>Stage</Th>
          <Th>Next action</Th>
          <Th>Value</Th>
          <Th>Area</Th>
        </tr>
      </thead>
      <tbody>
        {leads.map((l, i) => {
          // ET, not the browser's UTC. `nextTouch` is written server-side as an
          // ET day, so comparing it against a UTC day marked leads overdue a
          // day early every evening from 20:00 ET - on the phone, mid-block.
          const overdue = l.nextTouch && l.nextTouch < today;
          const dimmed = l.terminal || l.disqualified;
          return (
            <tr
              key={`${l.id}-${i}`}
              className="border-t align-top hover:bg-[var(--bg-raised)]"
              style={{ borderColor: "var(--accent-edge)", opacity: dimmed ? 0.55 : 1 }}
            >
              <td className="py-2 pr-3">
                <div className="flex items-center gap-1.5">
                  {l.priority ? (
                    <span
                      className="inline-block h-2 w-2 shrink-0 rounded-full"
                      style={{ background: PRIORITY_COLOR[l.priority] }}
                      title={l.priority}
                    />
                  ) : null}
                  <span className="text-[var(--text)]">{l.name || "—"}</span>
                </div>
                {l.disqualified ? (
                  <div className="text-[10px] text-[var(--text-faint)] line-through">disqualified</div>
                ) : (
                  <div className="text-[10px]" style={{ color: BAND_COLOR[l.band as Band] }}>
                    {l.band}
                  </div>
                )}
              </td>
              <td className="py-2 pr-3 text-[var(--text-dim)]">{l.where || "—"}</td>
              <td className="py-2 pr-3 whitespace-nowrap">
                <span
                  className="text-[11px]"
                  style={{ color: l.terminal === "won" ? "var(--accent)" : "var(--text-dim)" }}
                >
                  {l.stage}
                </span>
              </td>
              <td className="py-2 pr-3">
                <div className="max-w-md text-[var(--text-dim)] line-clamp-2">{l.nextAction || "—"}</div>
                {l.nextTouch ? (
                  <div className="text-[10px]" style={{ color: overdue ? "#fbbf24" : "var(--text-faint)" }}>
                    {overdue ? "overdue " : "next "}
                    {l.nextTouch}
                  </div>
                ) : null}
              </td>
              <td className="py-2 pr-3 tabular-nums text-[var(--text-dim)] whitespace-nowrap">
                {l.value ? `$${(l.value / 1000).toFixed(l.value >= 1000 ? 0 : 1)}k` : "—"}
              </td>
              <td className="py-2 pr-1 whitespace-nowrap">
                <span className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">
                  {l.area || "—"}
                </span>
              </td>
            </tr>
          );
        })}
        {leads.length === 0 ? (
          <tr>
            <td colSpan={6} className="py-8 text-center text-[var(--text-faint)]">
              no D2D leads match
            </td>
          </tr>
        ) : null}
      </tbody>
    </table>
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
