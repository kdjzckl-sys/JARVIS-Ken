"use client";

import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import Link from "next/link";
import type { NetworkSnapshot } from "@/lib/network";
import type { DecisionValue } from "@/lib/network-parse.mjs";
import { cockpitFetch } from "@/lib/cockpitFetch";
import { ContactDrawer } from "./ContactDrawer";
import { DeskSwitch, type DeskDef } from "./DeskSwitch";
import type { Desk } from "./desk";
import { DraftPane } from "./DraftPane";
import { FundDesk } from "./FundDesk";
import { HunterDesk } from "./HunterDesk";
import { Roster } from "./Roster";
import { RunStrip } from "./RunStrip";
import { Chevron, ErrorBanner, Note } from "./ui";
import { Worklist } from "./Worklist";
import { buildWorklist, worklistCounts } from "./work";

/**
 * The /network board — Kenneth's relationship CRM, read from markdown.
 *
 * Same server-component → client-component → /api/* shape as /pipeline: the page
 * server-renders `readNetwork()` so the board paints instantly, then this
 * component polls and persists decisions through `/api/network/*`.
 *
 * THE BOARD ANSWERS ONE QUESTION FIRST: who do I contact right now, and what do
 * I say. That question gets the whole NOW desk as a master/detail — a queue on
 * the left, the draft and the research behind it on the right — because the
 * previous build asked it across three competing panels of identical visual
 * weight and a contact could appear in two of them at once. The other two desks
 * are reference, and they are one tab away rather than one scroll down.
 *
 * The poll runs at 20s rather than /pipeline's 6s: the underlying files change
 * on an agent pass (a few times a day), not on a drag. It pauses while a
 * decision is in flight so a tick can never overwrite the response to a click.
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
  const [selectedId, setSelectedId] = useState<string | null>(null);
  const [openSlug, setOpenSlug] = useState<string | null>(null);
  const [pending, setPending] = useState<string | null>(null);
  const [flash, setFlash] = useState<{ text: string; bad: boolean } | null>(null);
  const busy = useRef(false);
  const lastJson = useRef("");

  const [query, setQuery] = useState("");
  const [readyOnly, setReadyOnly] = useState(false);

  const items = useMemo(() => buildWorklist(snapshot), [snapshot]);
  const counts = useMemo(() => worklistCounts(items), [items]);

  /**
   * The queue Kenneth is actually looking at.
   *
   * Filtering happens HERE rather than inside `Worklist` so the arrow keys, the
   * "next row after a verdict" fall-through and the rendered list all agree on
   * what the queue is. Filtered inside the list, a keyboard `move(1)` would walk
   * to a row that is not on screen.
   *
   * `counts` above stays on the UNFILTERED list on purpose — the desk tab is
   * how much work exists, and a number that shrank when Kenneth typed a name
   * would misreport the size of the job.
   */
  const visible = useMemo(() => {
    const q = query.trim().toLowerCase();
    return items.filter((i) => {
      if (readyOnly) {
        const sendable = i.draft !== null && i.draft.quality.ok && i.contact.canApprove;
        if (!sendable) return false;
      }
      if (!q) return true;
      return (
        i.contact.name.toLowerCase().includes(q) ||
        i.contact.firm.toLowerCase().includes(q) ||
        i.contact.role.toLowerCase().includes(q)
      );
    });
  }, [items, query, readyOnly]);

  /**
   * Selection is DERIVED during render, not set in an effect.
   *
   * `selectedId` holds only what Kenneth explicitly picked; everything else
   * falls through to the top of the queue. Two things depend on this being a
   * derivation:
   *
   *   1. First byte. An effect does not run on the server, so seeding the
   *      selection in one made the whole reading pane render as "select a row"
   *      in the server HTML — the board would have shipped answering its own
   *      question only after hydration.
   *   2. Working the queue down. When a verdict removes the selected row, the
   *      next row is already selected, so a run of decisions costs no clicks in
   *      between.
   */
  const effectiveId = useMemo(() => {
    if (selectedId && visible.some((i) => i.id === selectedId)) return selectedId;
    return visible.length ? visible[0].id : null;
  }, [selectedId, visible]);

  const selected = visible.find((i) => i.id === effectiveId) ?? null;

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
        // never re-renders the board under Kenneth's cursor.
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
        // A refusal must be visible. Swallowing it would make a blocked or
        // unresearched draft look approved, which is the exact failure both
        // gates exist to prevent.
        if (!res.ok || !data.ok || !data.snapshot) {
          setFlash({ text: `refused (${res.status}) — ${data.error ?? "unknown error"}`, bad: true });
          return;
        }
        lastJson.current = JSON.stringify(data.snapshot);
        setSnapshot(data.snapshot);
        setFlash({
          text: data.queued
            ? `queued to draft-queue.jsonl — ${slug}. Nothing was sent; send it by hand.`
            : `recorded ${decision} — ${slug}`,
          bad: false,
        });
      } catch (e) {
        setFlash({ text: `failed — ${e instanceof Error ? e.message : String(e)}`, bad: true });
      } finally {
        busy.current = false;
        setPending(null);
      }
    },
    [],
  );

  useEffect(() => {
    if (!flash) return;
    // A refusal names what to fix and is worth reading twice; a confirmation is
    // not, so it clears sooner.
    const id = window.setTimeout(() => setFlash(null), flash.bad ? 12000 : 5000);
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
      { id: "now", label: "now", count: counts.total, unit: "to work" },
      { id: "extro", label: "extro", count: snapshot.contacts.length, unit: "contacts" },
      { id: "pirate", label: "fund", count: snapshot.alumni.length, unit: "alumni" },
      /**
       * hunter counts DOORS HE DOESN'T HAVE, not roles.
       *
       * The tab number is load, and on this board load means "relationships to
       * build". Counting the 34 role files would make the tab read as a job
       * board — the surface `/roles` already is — and the number would barely
       * move from pass to pass. The gap count is the thing this desk is for and
       * the thing that changes when hunter finds something.
       */
      { id: "hunter", label: "hunter", count: snapshot.career.gaps.length, unit: "no door" },
    ],
    [counts.total, snapshot.contacts.length, snapshot.alumni.length, snapshot.career.gaps.length],
  );

  return (
    <main className="nw flex h-screen w-screen flex-col overflow-hidden">
      <header className="shrink-0 px-5 pt-3">
        <div className="flex flex-wrap items-baseline justify-between gap-x-6 gap-y-1">
          <div className="flex items-baseline gap-5">
            <Link
              href="/dash"
              className="nw-label flex items-center gap-1.5 hover:text-[var(--nw-ink)]"
            >
              <Chevron dir="left" />
              dashboards
            </Link>
            <h1 className="nw-label" style={{ color: "var(--nw-ink)" }}>
              network
            </h1>
            <span className="nw-meta" style={{ color: "var(--nw-mute)" }}>
              {snapshot.today}
            </span>
          </div>
          {/* The doctrine sentence that used to sit here ("markdown is the
              source of truth · this board records decisions and queues
              drafts, it never sends") was a full line of the masthead spent
              restating an invariant that never changes and that Kenneth
              already knows. The half that is a live promise — nothing sends
              from here — is stated at the point of action, above the buttons,
              where it is a fact about the click he is about to make. */}
          <span className="nw-meta" style={{ color: "var(--nw-mute)" }}>
            nothing sends from this board
          </span>
        </div>

        <div className="mt-3" style={{ borderBottom: "1px solid var(--nw-rule-strong)" }}>
          <DeskSwitch desks={desks} active={desk} onSelect={selectDesk} />
        </div>
      </header>

      <div className="shrink-0 px-5 pt-2">
        <ErrorBanner errors={snapshot.errors} />
        {flash && (
          <div className="mb-2">
            <Note tone={flash.bad ? "flag" : "ok"} role="status">
              <span className="nw-body nw-measure" style={{ color: "var(--nw-ink)" }}>
                {flash.text}
              </span>
            </Note>
          </div>
        )}
      </div>

      <div
        className="min-h-0 flex-1"
        id={`desk-panel-${desk}`}
        role="tabpanel"
        aria-labelledby={`desk-tab-${desk}`}
      >
        {desk === "now" && (
          <div className="grid h-full min-h-0 grid-rows-[minmax(0,40%)_minmax(0,60%)] lg:grid-cols-[minmax(280px,26%)_minmax(0,1fr)] lg:grid-rows-1">
            <div
              className="min-h-0 lg:h-full"
              style={{ borderRight: "1px solid var(--nw-rule-strong)" }}
            >
              <Worklist
                items={visible}
                total={items.length}
                selectedId={effectiveId}
                onSelect={setSelectedId}
                lateCount={counts.late}
                query={query}
                onQuery={setQuery}
                readyOnly={readyOnly}
                onReadyOnly={setReadyOnly}
              />
            </div>
            <div className="min-h-0">
              <DraftPane
                item={selected}
                onDecide={decide}
                pending={pending}
                onOpenContact={setOpenSlug}
              />
            </div>
          </div>
        )}

        {desk === "extro" && (
          <div className="rail-scroll h-full overflow-y-auto">
            <Roster snapshot={snapshot} onOpen={setOpenSlug} />
          </div>
        )}

        {desk === "pirate" && (
          <div className="rail-scroll h-full overflow-y-auto">
            <FundDesk snapshot={snapshot} />
          </div>
        )}

        {desk === "hunter" && (
          <div className="rail-scroll h-full overflow-y-auto">
            <HunterDesk snapshot={snapshot} onOpen={setOpenSlug} />
          </div>
        )}
      </div>

      <RunStrip snapshot={snapshot} />

      <ContactDrawer
        contact={openContact}
        hunter={openSlug ? (snapshot.career.referrals[openSlug] ?? []) : []}
        onClose={() => setOpenSlug(null)}
      />
    </main>
  );
}
