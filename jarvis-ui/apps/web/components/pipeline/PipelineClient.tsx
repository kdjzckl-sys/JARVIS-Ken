"use client";

import { useDeferredValue, useEffect, useMemo, useRef, useState } from "react";
import Link from "next/link";
import { PipelineBoard } from "./PipelineBoard";
import { DealEditor } from "./DealEditor";
import { ScriptPanel } from "./ScriptPanel";
import { KpiStrip } from "./KpiStrip";
import { ChannelBand } from "./ChannelBand";
import { NeedsLine } from "./NeedsLine";
import { type OutboundChannelKey } from "./channels";
import {
  PIPELINES,
  PIPELINE_KEYS,
  emptyDeal,
  type Deal,
  type DealsFile,
  type PipelineKey,
  type Priority,
} from "@/config/pipelines";
import { fmtMoney, pipelineStats } from "@/lib/pipelineStats.mjs";
import type { OutboundReport } from "@/lib/outbound";
import type { DeliverabilityReport } from "@/lib/deliverability";
import { cockpitFetch } from "@/lib/cockpitFetch";

type Store = Record<PipelineKey, DealsFile>;

function todayStr(): string {
  const d = new Date();
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
}

/**
 * Headline stats above each board — open deals, hot count, weighted pipeline.
 *
 * The arithmetic moved to lib/pipelineStats.mjs so the handset can quote the
 * SAME numbers off /api/dial/stages instead of growing a second definition of
 * "open". This wrapper stays because the board calls it twice with different
 * inputs (filtered vs full) and the name reads better at the call sites.
 */
function summarize(file: DealsFile, key: PipelineKey) {
  return pipelineStats(file, PIPELINES[key], todayStr());
}

/**
 * The interactive sales pipeline — Lambo's two funnels (Auctus B2B + D2D field
 * sales) as draggable Kanban boards. Reads/writes `deals.json` through the
 * /api/lambo routes; Lambo (the agent) stays the brain and recomputes funnel
 * KPIs from the append-only log. Polls every 6s, but pauses the merge while the
 * editor is open or a save is in flight so it never clobbers an in-progress edit.
 */
/** Normalized company key — mirrors `lib/leads.ts` so the BMW phone join matches
 * the dashboard's own dedupe. */
function companyKey(name: string): string {
  return name
    .toLowerCase()
    .replace(/[^a-z0-9\s]/g, "")
    .replace(/\s+/g, " ")
    .trim();
}

export function PipelineClient({ initial }: { initial: Store }) {
  const [store, setStore] = useState<Store>(initial);
  const [active, setActive] = useState<PipelineKey>("auctus");
  const [query, setQuery] = useState("");
  const [editing, setEditing] = useState<Deal | null>(null);
  const [scripting, setScripting] = useState<Deal | null>(null);
  const [phoneByCompany, setPhoneByCompany] = useState<
    Record<string, { phone: string; confidence: string }>
  >({});
  /**
   * bosch's harvested numbers, keyed by lead id — the same join the dial queue
   * makes. Without it a lead whose only phone came from enrichment looked
   * phone-less here and sank to the bottom of its priority tier, while the
   * handset ranked it correctly. Keyed by ID, unlike `phoneByCompany` which is
   * a fuzzy company-name join from the BMW CSVs.
   */
  const [enrichedPhones, setEnrichedPhones] = useState<
    Record<string, { phone: string; confidence: string }>
  >({});
  /**
   * lead id -> logged call attempts. The last input the dial queue had and this
   * board did not; with it, both surfaces run the shared comparator on
   * identical data and produce identical order by construction rather than by
   * coincidence.
   */
  const [callAttempts, setCallAttempts] = useState<Record<string, number>>({});
  /**
   * lead id -> open-today status + badge (Kenneth 11-14: open businesses at the
   * top). Same reader as the dial queue, so both surfaces agree on who is open.
   */
  const [openToday, setOpenToday] = useState<Record<string, { s: string; b: string | null }>>({});
  /**
   * stage key -> dialable-now count, from the dial lane's own endpoint rather
   * than recomputed here. Recomputing it would put a second copy of the
   * eligibility rules (no phone / DNC / enterprise / corporate / dead number /
   * shared switchboard) in the codebase, and the board would drift from the
   * console the first time one of them changed. A few hundred bytes on a 30s
   * poll is cheaper than that.
   */
  const [dialableByStage, setDialableByStage] = useState<Record<string, number>>({});
  // Outbound engine state (Auctus only): dyno's routing snapshot + per-lead
  // verdicts + cruise deliverability, merged into the header strip + the cards.
  const [outbound, setOutbound] = useState<OutboundReport | null>(null);
  const [deliverability, setDeliverability] = useState<DeliverabilityReport | null>(null);
  const [obLoading, setObLoading] = useState(true); // first outbound fetch → skeletons
  const [channelFilter, setChannelFilter] = useState<OutboundChannelKey | null>(null);
  // Dial view (Auctus): hide corporate-owned offices — off-target for Auctus, so
  // the board defaults to the clean dial pool (independents + franchisees). Toggle
  // to reveal them (they render flagged in rose).
  const [hideCorporate, setHideCorporate] = useState(true);
  const [running, setRunning] = useState(false); // Run Dyno in flight
  const busy = useRef(false); // suppress poll-merge during edit/save
  // Last JSON seen per poll — skip setState when a tick brings nothing new, so an
  // idle poll never re-renders the board (keeps the memoized cards memoized).
  // Seeded with what the page rendered, so the first poll (which has no ETag yet) doesn't read the
  // same book as a change and redraw every card 6 s after load.
  const [initialJson] = useState(() => JSON.stringify(initial));
  const lastDealsJson = useRef(initialJson);
  const dealsEtag = useRef(""); // ETag of the last /api/lambo/deals 200
  const lastOutboundJson = useRef("");

  // BMW phone-confidence join for the Auctus board. The deal's own `channels.phone`
  // is the canonical number now (BMW enriches it from every CSV), but this join —
  // from the two named lead files — supplies the confidence label (verified /
  // main-line / guessed) the card shows next to it. Refreshed on the leads cadence;
  // Auctus only.
  useEffect(() => {
    let cancelled = false;
    const load = async () => {
      try {
        const res = await fetch("/api/leads", { cache: "no-store" });
        if (!res.ok) return;
        const data = (await res.json()) as {
          leads?: { company: string; phone: string; phoneConfidence: string }[];
        };
        const map: Record<string, { phone: string; confidence: string }> = {};
        for (const lead of data.leads ?? []) {
          if (lead.company && lead.phone) {
            map[companyKey(lead.company)] = {
              phone: lead.phone,
              confidence: lead.phoneConfidence ?? "",
            };
          }
        }
        if (!cancelled) setPhoneByCompany(map);
      } catch {
        // keep last good snapshot
      }
      // Dialable-now per stage, from the dial lane itself. Separate try/catch:
      // the phone join above must not be lost because this one 404s, and the
      // board is fully usable without it (the header just shows one number).
      try {
        const r = await fetch("/api/dial/stages", { cache: "no-store" });
        if (!r.ok) return;
        const d = (await r.json()) as { stages?: { key: string; count: number }[] };
        if (!cancelled && d.stages) {
          setDialableByStage(Object.fromEntries(d.stages.map((x) => [x.key, x.count])));
        }
      } catch {
        // same — last good snapshot stands
      }
    };
    load();
    const id = window.setInterval(load, 30000);
    return () => {
      cancelled = true;
      window.clearInterval(id);
    };
  }, []);

  // Outbound snapshot for the rail — dyno's routing + cruise deliverability +
  // the live first-two-stage window. Auctus only; polled on the slow cadence.
  useEffect(() => {
    let cancelled = false;
    const load = async () => {
      try {
        const res = await fetch("/api/outbound?business=auctus", { cache: "no-store" });
        if (!res.ok) return;
        const data = (await res.json()) as {
          report?: OutboundReport | null;
          deliverability?: DeliverabilityReport | null;
        };
        if (cancelled) return;
        const json = JSON.stringify({ r: data.report ?? null, d: data.deliverability ?? null });
        if (json !== lastOutboundJson.current) {
          lastOutboundJson.current = json;
          setOutbound(data.report ?? null);
          setDeliverability(data.deliverability ?? null);
        }
      } catch {
        // keep last good snapshot
      } finally {
        if (!cancelled) setObLoading(false);
      }
    };
    load();
    const id = window.setInterval(load, 30000);
    return () => {
      cancelled = true;
      window.clearInterval(id);
    };
  }, []);

  useEffect(() => {
    let cancelled = false;
    const tick = async () => {
      if (busy.current || editing) return;
      try {
        // Send back the ETag from the last answer: an unchanged book comes back
        // as an empty 304 (res.ok is false), so an idle tick moves no data.
        const res = await fetch("/api/lambo/deals", {
          cache: "no-store",
          headers: dealsEtag.current ? { "If-None-Match": dealsEtag.current } : undefined,
        });
        if (!res.ok) return;
        const etag = res.headers.get("etag") ?? "";
        const data = (await res.json()) as {
          pipelines?: Store;
          enrichedPhones?: Record<string, { phone: string; confidence: string }>;
          callAttempts?: Record<string, number>;
          openToday?: Record<string, { s: string; b: string | null }>;
        };
        if (!cancelled && data.enrichedPhones) setEnrichedPhones(data.enrichedPhones);
        if (!cancelled && data.callAttempts) setCallAttempts(data.callAttempts);
        if (!cancelled && data.openToday) setOpenToday(data.openToday);
        if (!cancelled && data.pipelines && !busy.current && !editing) {
          // Skip the merge when the board hasn't changed — preserves deal object
          // identity so memoized cards don't re-render on an idle poll.
          const json = JSON.stringify(data.pipelines);
          if (json !== lastDealsJson.current) {
            lastDealsJson.current = json;
            setStore((cur) => ({ ...cur, ...data.pipelines }));
          }
          // Remember the ETag only once this answer is on the board. A tick that
          // lands mid-edit skips the merge, so it must not mark the data as seen,
          // or every later tick would 304 and the board would never catch up.
          dealsEtag.current = etag;
        }
      } catch {
        // keep last good snapshot on a read hiccup
      }
    };
    const id = window.setInterval(tick, 6000);
    return () => {
      cancelled = true;
      window.clearInterval(id);
    };
  }, [editing]);

  function replaceDeal(key: PipelineKey, deal: Deal) {
    setStore((cur) => {
      const file = cur[key];
      const idx = file.deals.findIndex((d) => d.id === deal.id);
      const deals = idx === -1 ? [...file.deals, deal] : file.deals.map((d) => (d.id === deal.id ? deal : d));
      return { ...cur, [key]: { ...file, deals } };
    });
  }

  // Optimistic drag-move, then persist. Reverts to server truth on failure.
  async function handleMove(id: string, toStage: string) {
    const key = active;
    const before = store[key];
    setStore((cur) => ({
      ...cur,
      [key]: { ...cur[key], deals: cur[key].deals.map((d) => (d.id === id ? { ...d, stage: toStage } : d)) },
    }));
    busy.current = true;
    try {
      const res = await cockpitFetch("/api/lambo/move", {
        method: "POST",
        headers: { "content-type": "application/json" },
        body: JSON.stringify({ pipeline: key, id, toStage }),
      });
      const data = (await res.json()) as { ok: boolean; deal?: Deal };
      if (data.ok && data.deal) replaceDeal(key, data.deal);
      else setStore((cur) => ({ ...cur, [key]: before }));
    } catch {
      setStore((cur) => ({ ...cur, [key]: before }));
    } finally {
      busy.current = false;
    }
  }

  // Optimistic priority set, then persist. Reverts to server truth on failure.
  // Doesn't set `busy` (no editor/save in flight) but skips the log — priority
  // is a work-order flag, not a funnel event.
  async function handlePriority(id: string, priority: Priority) {
    const key = active;
    const before = store[key];
    setStore((cur) => ({
      ...cur,
      [key]: { ...cur[key], deals: cur[key].deals.map((d) => (d.id === id ? { ...d, priority } : d)) },
    }));
    busy.current = true;
    try {
      const res = await cockpitFetch("/api/lambo/priority", {
        method: "POST",
        headers: { "content-type": "application/json" },
        body: JSON.stringify({ pipeline: key, id, priority }),
      });
      const data = (await res.json()) as { ok: boolean; deal?: Deal };
      if (data.ok && data.deal) replaceDeal(key, data.deal);
      else setStore((cur) => ({ ...cur, [key]: before }));
    } catch {
      setStore((cur) => ({ ...cur, [key]: before }));
    } finally {
      busy.current = false;
    }
  }

  async function handleSave(deal: Deal) {
    const key = active;
    busy.current = true;
    try {
      const res = await cockpitFetch("/api/lambo/deal", {
        method: "POST",
        headers: { "content-type": "application/json" },
        body: JSON.stringify({ pipeline: key, deal }),
      });
      const data = (await res.json().catch(() => ({ ok: false }))) as { ok: boolean; deal?: Deal };
      // A failed save (server 500 on a contended write, 403 from the CSRF guard,
      // a network drop) must NOT close the drawer as if it worked — that is how a
      // dropped write reads as "my notes didn't save". Throw so the editor keeps
      // the drawer open with the note intact and shows the failure; only a real
      // success closes it.
      if (!res.ok || !data.ok || !data.deal) {
        throw new Error(`save failed (${res.status})`);
      }
      replaceDeal(key, data.deal);
      setEditing(null);
    } finally {
      busy.current = false;
    }
  }

  async function handleDelete(id: string) {
    const key = active;
    busy.current = true;
    try {
      await cockpitFetch("/api/lambo/deal", {
        method: "POST",
        headers: { "content-type": "application/json" },
        body: JSON.stringify({ pipeline: key, delete: true, id }),
      });
      setStore((cur) => ({ ...cur, [key]: { ...cur[key], deals: cur[key].deals.filter((d) => d.id !== id) } }));
    } finally {
      busy.current = false;
      setEditing(null);
    }
  }

  // Run Dyno: re-run the verification/routing engine server-side (dyno's own
  // write), then refresh the snapshot so the strip + cards update live.
  async function handleRunDyno() {
    if (running) return;
    setRunning(true);
    try {
      await cockpitFetch("/api/outbound/run?business=auctus", { method: "POST" });
      const res = await fetch("/api/outbound?business=auctus", { cache: "no-store" });
      if (res.ok) {
        const data = (await res.json()) as {
          report?: OutboundReport | null;
          deliverability?: DeliverabilityReport | null;
        };
        setOutbound(data.report ?? null);
        setDeliverability(data.deliverability ?? null);
      }
    } catch {
      // leave the last snapshot in place on failure
    } finally {
      setRunning(false);
    }
  }

  // A reply hands the lead to lambo — it moves out of the outbound window to
  // `replied`, and the channel agents go silent on it.
  const handleReply = (deal: Deal) => handleMove(deal.id, "replied");

  const cfg = PIPELINES[active];
  const rawFile = store[active];
  const auctusActive = active === "auctus";

  // Corporate-owned offices hidden from the Auctus dial view (see hideCorporate).
  const corporateHidden = auctusActive
    ? rawFile.deals.filter((d) => d.segment === "corporate").length
    : 0;

  // Board filter: name search (company/contact/source, case-insensitive substring)
  // AND the dial-view corporate hide. Applied together so the board shows only
  // dialable, matching leads across every stage.
  //
  // The board filters on a DEFERRED copy of the query: the search box repaints on the keystroke, and
  // the board re-render that follows runs at low priority in interruptible slices. Measured 2026-11-12:
  // a keystroke that changes which cards show cost 0.4-1.2 s of blocked main thread, so typing lagged.
  const deferredQuery = useDeferredValue(query);
  const q = deferredQuery.trim().toLowerCase();
  const dropCorporate = auctusActive && hideCorporate;
  const file = useMemo(
    () =>
      q || dropCorporate
        ? {
            ...rawFile,
            deals: rawFile.deals.filter((d) => {
              if (dropCorporate && d.segment === "corporate") return false;
              if (q && ![d.title, d.subtitle, d.source].some((f) => f?.toLowerCase().includes(q))) return false;
              return true;
            }),
          }
        : rawFile,
    [rawFile, q, dropCorporate],
  );
  const stats = summarize(file, active);

  // Strip metrics come from the FULL pipeline (not the search filter) so the
  // command numbers stay stable while you search the board.
  const isAuctus = active === "auctus";
  const fullStats = summarize(rawFile, active);
  const routedTotal = outbound
    ? (["cruise", "apex", "paddock", "spark"] as const).reduce(
        (s, c) => s + (outbound.routed[c]?.count ?? 0),
        0,
      )
    : 0;
  const kpi = {
    openDeals: fullStats.open,
    verified: outbound?.verified ?? 0,
    routed: routedTotal,
    blocked: outbound?.blocked ?? 0,
    handedToLambo: outbound?.handedToLambo ?? 0,
    pipelineAcv: fullStats.pipelineAcv,
  };
  const daysSince = (d: string): number => {
    if (!d) return Infinity;
    const t = Date.parse(`${d}T00:00:00`);
    return Number.isNaN(t) ? Infinity : Math.floor((Date.now() - t) / 86_400_000);
  };
  const staleContacted = isAuctus
    ? rawFile.deals.filter((d) => d.stage === "contacted" && daysSince(d.last_contacted || "") > 7).length
    : 0;
  const sourcedUncontacted = isAuctus ? rawFile.deals.filter((d) => d.stage === "sourced").length : 0;

  return (
    <main className="flex h-screen w-screen flex-col overflow-hidden">
      <header className="flex items-center justify-between px-6 py-3">
        <div className="flex items-center gap-4">
          <Link href="/dash" className="text-[12px] uppercase tracking-wide2 text-[var(--text-dim)] hover:text-accent">
            ‹ dashboards
          </Link>
          <h1 className="text-accent text-[16px] font-medium uppercase tracking-wide2">Pipeline</h1>
          <div className="flex gap-1" role="tablist" aria-label="Pipeline view">
            {PIPELINE_KEYS.map((k) => (
              <button
                key={k}
                role="tab"
                aria-selected={active === k}
                onClick={() => setActive(k)}
                className="rounded px-2.5 py-1 text-[11px] uppercase tracking-wide2 transition-colors"
                style={{
                  color: active === k ? "var(--bg)" : "var(--text-dim)",
                  background: active === k ? "var(--accent)" : "transparent",
                  border: `1px solid ${active === k ? "var(--accent)" : "var(--accent-edge)"}`,
                }}
              >
                {PIPELINES[k].label}
              </button>
            ))}
          </div>
        </div>
        <div className="flex items-center gap-4 text-[11px] text-[var(--text-faint)]">
          <div className="relative">
            <input
              type="text"
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              placeholder="Search leads…"
              className="w-44 rounded bg-transparent px-2.5 py-1 text-[11px] text-[var(--text-dim)] placeholder:text-[var(--text-faint)] focus:outline-none"
              style={{ border: "1px solid var(--accent-edge)" }}
            />
            {query ? (
              <button
                onClick={() => setQuery("")}
                className="absolute right-1.5 top-1/2 -translate-y-1/2 text-[12px] text-[var(--text-faint)] hover:text-accent"
                aria-label="Clear search"
              >
                ×
              </button>
            ) : null}
          </div>
          {auctusActive && corporateHidden > 0 ? (
            <button
              onClick={() => setHideCorporate((v) => !v)}
              className="rounded px-2 py-1 text-[10px] uppercase tracking-wide2 transition-colors"
              title={
                hideCorporate
                  ? `${corporateHidden} corporate-owned offices hidden (off-target). Click to show them, flagged.`
                  : `Showing ${corporateHidden} corporate-owned offices (flagged in rose). Click to hide.`
              }
              style={{
                color: hideCorporate ? "var(--accent)" : "var(--text-faint)",
                border: `1px solid ${hideCorporate ? "var(--accent-edge)" : "var(--accent-edge)"}`,
                background: hideCorporate ? "color-mix(in srgb, var(--accent) 10%, transparent)" : "transparent",
              }}
            >
              {hideCorporate ? `dial view · −${corporateHidden} corp` : `showing corp`}
            </button>
          ) : null}
          <span className="tabular-nums">{stats.open} open</span>
          <span className="tabular-nums" style={{ color: stats.hot > 0 ? "#fb7185" : undefined }}>
            {stats.hot} hot
          </span>
          {stats.overdue > 0 ? (
            <span className="tabular-nums" style={{ color: "#fbbf24" }}>
              {stats.overdue} overdue
            </span>
          ) : null}
          {stats.pipelineAcv > 0 ? (
            <span className="tabular-nums text-[var(--text-dim)]">
              {fmtMoney(stats.pipelineAcv)} pipeline
            </span>
          ) : null}
          <button
            onClick={() => setEditing(emptyDeal(active, todayStr()))}
            className="rounded px-3 py-1 text-[11px] font-medium"
            style={{ background: "var(--accent)", color: "var(--bg)" }}
          >
            + deal
          </button>
        </div>
      </header>

      {isAuctus ? (
        <>
          <KpiStrip data={kpi} loading={obLoading && !outbound} />
          <ChannelBand
            report={outbound}
            deliverability={deliverability}
            activeFilter={channelFilter}
            onFilter={setChannelFilter}
            onRunDyno={handleRunDyno}
            onReset={() => setChannelFilter(null)}
            running={running}
            loading={obLoading && !outbound}
          />
          <NeedsLine staleContacted={staleContacted} sourcedUncontacted={sourcedUncontacted} />
        </>
      ) : null}

      <section className="flex-1 overflow-hidden px-6 pb-4 pt-4">
        {file.deals.length === 0 && q ? (
          <div className="flex h-full flex-col items-center justify-center gap-2 text-[var(--text-faint)]">
            <span className="text-[13px]">No leads match “{query.trim()}”.</span>
            <button
              onClick={() => setQuery("")}
              className="mt-1 rounded px-3 py-1 text-[11px] font-medium"
              style={{ border: "1px solid var(--accent-edge)", color: "var(--text-dim)" }}
            >
              Clear search
            </button>
          </div>
        ) : file.deals.length === 0 ? (
          <div className="flex h-full flex-col items-center justify-center gap-2 text-[var(--text-faint)]">
            <span className="text-[13px]">No deals in {cfg.label} yet.</span>
            <span className="text-[11px]">
              {active === "auctus"
                ? "Leads enter from a BMW list — or add one to start the funnel."
                : "Named appointments & follow-ups appear here once you log them."}
            </span>
            <button
              onClick={() => setEditing(emptyDeal(active, todayStr()))}
              className="mt-2 rounded px-3 py-1 text-[11px] font-medium"
              style={{ background: "var(--accent)", color: "var(--bg)" }}
            >
              + add deal
            </button>
          </div>
        ) : (
          <PipelineBoard
            config={cfg}
            deals={file.deals}
            onMove={handleMove}
            onEdit={setEditing}
            onPriority={handlePriority}
            onScript={setScripting}
            interactive
            phoneByCompany={isAuctus ? phoneByCompany : undefined}
            enrichedPhones={isAuctus ? enrichedPhones : undefined}
            callAttempts={isAuctus ? callAttempts : undefined}
            openToday={isAuctus ? openToday : undefined}
            dialableByStage={isAuctus ? dialableByStage : undefined}
            perLead={isAuctus ? outbound?.perLead : undefined}
            channelFilter={isAuctus ? channelFilter : null}
            onReply={isAuctus ? handleReply : undefined}
          />
        )}
      </section>

      {editing ? (
        <DealEditor
          pipeline={active}
          deal={editing}
          onClose={() => setEditing(null)}
          onSave={handleSave}
          onDelete={handleDelete}
        />
      ) : null}

      {scripting ? (
        <ScriptPanel pipeline={active} deal={scripting} onClose={() => setScripting(null)} />
      ) : null}
    </main>
  );
}
