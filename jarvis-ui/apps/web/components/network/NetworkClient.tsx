"use client";

import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import Link from "next/link";
import type { NetworkSnapshot } from "@/lib/network";
import type { DecisionValue } from "@/lib/network-parse.mjs";
import { cockpitFetch } from "@/lib/cockpitFetch";
import { ContactDrawer } from "./ContactDrawer";
import { DeskSwitch, type DeskDef } from "./DeskSwitch";
import type { Desk } from "./desk";
import { ExtroView } from "./ExtroView";
import { NowView } from "./NowView";
import { PirateView } from "./PirateView";
import { ErrorBanner } from "./Primitives";
import { RunStrip } from "./RunStrip";

/**
 * The /network board — Kenneth's relationship CRM, read from markdown.
 *
 * Same server-component → client-component → /api/* shape as /pipeline: the page
 * server-renders `readNetwork()` so the board paints instantly, then this
 * component polls and persists decisions through `/api/network/*`.
 *
 * ORGANIZED AS DESKS, NOT AS A SCROLL. extro and pirate are different shapes of
 * problem — many independent clocks versus one institutional ask blocked on a
 * single missing date — and interleaving them in one column meant neither read.
 * NOW holds the cross-cutting work (what is due, what needs a verdict, and where
 * the two lanes are about to collide on the same person); each desk holds its
 * own. Run health is pinned to the chrome rather than living at the bottom of
 * the scroll, because a lane that has not run makes everything above it stale
 * and that fact should never be off-screen.
 *
 * The poll runs at 20s rather than /pipeline's 6s: the underlying files change
 * on an agent pass (a few times a day), not on a drag, so a faster poll would
 * only re-parse eleven markdown files for nothing. It pauses while a decision is
 * in flight so a tick can never overwrite the response to a click.
 */
export function NetworkClient({
  initial,
  initialDesk = "now",
}: {
  initial: NetworkSnapshot;
  initialDesk?: Desk;
}) {
  const [snapshot, setSnapshot] = useState<NetworkSnapshot>(initial);
  const [desk, setDesk] = useState<Desk>(initialDesk);
  const [openSlug, setOpenSlug] = useState<string | null>(null);
  const [pending, setPending] = useState<string | null>(null);
  const [flash, setFlash] = useState<string>("");
  const busy = useRef(false);
  const lastJson = useRef("");

  useEffect(() => {
    let cancelled = false;
    const load = async () => {
      if (busy.current) return;
      try {
        const res = await fetch("/api/network", { cache: "no-store" });
        if (!res.ok) return;
        const data = (await res.json()) as { ok: boolean; snapshot?: NetworkSnapshot };
        if (cancelled || !data.ok || !data.snapshot) return;
        // Skip the setState when a tick brings nothing new, so an idle poll
        // never re-renders the board.
        const json = JSON.stringify(data.snapshot);
        if (json === lastJson.current) return;
        lastJson.current = json;
        setSnapshot(data.snapshot);
      } catch {
        // keep the last good snapshot
      }
    };
    const id = window.setInterval(load, 20000);
    return () => {
      cancelled = true;
      window.clearInterval(id);
    };
  }, []);

  const decide = useCallback(
    async (slug: string, draftIndex: number, decision: DecisionValue, note: string) => {
      const key = `${slug}:${draftIndex}`;
      setPending(key);
      busy.current = true;
      try {
        const res = await cockpitFetch("/api/network/decision", {
          method: "POST",
          headers: { "content-type": "application/json" },
          body: JSON.stringify({ slug, draftIndex, decision, note }),
        });
        const data = (await res.json().catch(() => ({ ok: false, error: "unreadable response" }))) as {
          ok: boolean;
          queued?: boolean;
          snapshot?: NetworkSnapshot;
          error?: string;
        };
        // A refusal must be visible. Silently swallowing it would make a blocked
        // contact look approved, which is the exact failure the gate exists to
        // prevent.
        if (!res.ok || !data.ok || !data.snapshot) {
          setFlash(`refused (${res.status}): ${data.error ?? "unknown error"}`);
          return;
        }
        lastJson.current = JSON.stringify(data.snapshot);
        setSnapshot(data.snapshot);
        setFlash(
          data.queued
            ? `queued to draft-queue.jsonl — ${slug}. Nothing sent; send it by hand.`
            : `recorded ${decision} — ${slug}`,
        );
      } catch (e) {
        setFlash(`failed: ${e instanceof Error ? e.message : String(e)}`);
      } finally {
        busy.current = false;
        setPending(null);
      }
    },
    [],
  );

  useEffect(() => {
    if (!flash) return;
    const id = window.setTimeout(() => setFlash(""), 6000);
    return () => window.clearTimeout(id);
  }, [flash]);

  /**
   * The desk lives in the URL so it can be linked and reloaded onto. Swapped
   * with replaceState rather than a router push: this is which pane you are
   * looking at, not a place in history, and pushing would make Back walk the
   * tabs instead of leaving the board.
   */
  const selectDesk = useCallback((d: Desk) => {
    setDesk(d);
    if (typeof window === "undefined") return;
    const url = new URL(window.location.href);
    if (d === "now") url.searchParams.delete("desk");
    else url.searchParams.set("desk", d);
    window.history.replaceState(null, "", url.toString());
  }, []);

  const openContact = snapshot.contacts.find((c) => c.slug === openSlug) ?? null;

  const desks: DeskDef[] = useMemo(
    () => [
      {
        id: "now",
        label: "Now",
        // What is actionable today, from both lanes — the count Kenneth can
        // actually work down to zero.
        job: "due today + waiting on a verdict",
        count: snapshot.dueNow.length + snapshot.awaiting.length,
        unit: "to work",
        color: "var(--text)",
      },
      {
        id: "extro",
        label: "extro",
        job: "1:1 relationships, on their own clocks",
        count: snapshot.contacts.length,
        unit: "contacts",
        color: "var(--accent)",
      },
      {
        id: "pirate",
        label: "pirate",
        job: "Hall Street Fund — one institutional ask",
        count: snapshot.alumni.length,
        unit: "alumni",
        color: "var(--accent-2)",
      },
    ],
    [snapshot.dueNow.length, snapshot.awaiting.length, snapshot.contacts.length, snapshot.alumni.length],
  );

  return (
    <main className="flex h-screen w-screen flex-col overflow-hidden">
      <header className="shrink-0 px-6 pt-3">
        <div className="flex flex-wrap items-baseline justify-between gap-x-4 gap-y-1">
          <div className="flex items-baseline gap-4">
            <Link
              href="/dash"
              className="text-[12px] uppercase tracking-wide2 text-[var(--text-dim)] hover:text-accent"
            >
              ‹ dashboards
            </Link>
            <h1 className="text-accent text-[16px] font-medium uppercase tracking-wide2">Network</h1>
          </div>
          <span className="text-[11px] text-[var(--text-faint)]">
            markdown is the source of truth · this board records decisions and queues drafts, it
            never sends
          </span>
        </div>

        <div className="mt-2" style={{ borderBottom: "1px solid var(--accent-edge)" }}>
          <DeskSwitch desks={desks} active={desk} onSelect={selectDesk} />
        </div>
      </header>

      <div
        className="rail-scroll flex-1 space-y-3 overflow-y-auto px-6 pt-3 pb-6"
        id={`desk-panel-${desk}`}
        role="tabpanel"
        aria-labelledby={`desk-tab-${desk}`}
      >
        <ErrorBanner errors={snapshot.errors} />

        {flash && (
          <div
            className="rounded px-3 py-2 text-[11px]"
            style={{
              border: "1px solid var(--accent-edge)",
              background: "var(--bg-raised)",
              color: "var(--text-dim)",
            }}
            role="status"
          >
            {flash}
          </div>
        )}

        {desk === "now" && (
          <NowView
            snapshot={snapshot}
            onOpen={setOpenSlug}
            onDecide={decide}
            pending={pending}
          />
        )}
        {desk === "extro" && <ExtroView snapshot={snapshot} onOpen={setOpenSlug} />}
        {desk === "pirate" && <PirateView snapshot={snapshot} />}
      </div>

      <RunStrip snapshot={snapshot} />

      <ContactDrawer contact={openContact} onClose={() => setOpenSlug(null)} />
    </main>
  );
}
