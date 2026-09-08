"use client";

import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import Link from "next/link";
import type { NetworkSnapshot } from "@/lib/network";
import type { DecisionValue } from "@/lib/network-parse.mjs";
import { cockpitFetch } from "@/lib/cockpitFetch";
import { ContactDrawer } from "./ContactDrawer";
import { ContactsView } from "./ContactsView";
import type { Desk } from "./desk";
import { DetailPanel } from "./DetailPanel";
import { Callout, ErrorBanner, Icon } from "./ds";
import { FundView } from "./FundView";
import { HunterView } from "./HunterView";
import { QueueList } from "./QueueList";
import { StatusBar } from "./StatusBar";
import { buildWorklist, worklistCounts } from "./work";

/**
 * Network CRM — the application shell.
 *
 * Same server-component -> client-component -> /api/* shape as /pipeline: the
 * page server-renders `readNetwork()` so the board paints on first byte, then
 * this component polls and persists decisions through `/api/network/*`.
 *
 * THE SHELL ANSWERS ONE QUESTION FIRST: who do I contact right now, and what do
 * I say. That gets the whole Queue view as a master/detail — an ordered list on
 * the left, the message and the research behind it on the right. The other three
 * views are reference and live one click away in the rail rather than one scroll
 * down.
 *
 * The rail carries each view's load as a count, so "how much is waiting where"
 * is legible without opening anything. Those counts are computed from the
 * UNFILTERED data on purpose — a number that shrank when Kenneth typed into the
 * queue search would misreport the size of the job.
 *
 * The poll runs at 20s rather than /pipeline's 6s: the underlying files change
 * on an agent pass, a few times a day, not on a drag. It pauses while a decision
 * is in flight so a tick can never overwrite the response to a click.
 */
/**
 * The recruiting command sheet — the same contacts, drafts and roles this
 * cockpit reads, projected into Google Sheets by `bin/sheets/sync.mjs`.
 *
 * Hard-coded on purpose: it is one stable document in Kenneth's own Drive, and
 * routing it through an env var would make a broken link a runtime surprise
 * rather than a compile-time one.
 */
const SHEET_URL =
  "https://docs.google.com/spreadsheets/d/10lXHi53unpihRyETFq7GrCbIvyLRlmluNM4dP6IxLCE/edit";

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
  const [query, setQuery] = useState("");
  const [readyOnly, setReadyOnly] = useState(false);
  const busy = useRef(false);
  const lastJson = useRef("");

  const items = useMemo(() => buildWorklist(snapshot), [snapshot]);
  const counts = useMemo(() => worklistCounts(items), [items]);

  /**
   * The queue Kenneth is actually looking at.
   *
   * Filtering happens HERE rather than inside `QueueList` so the arrow keys, the
   * "next row after a verdict" fall-through and the rendered list all agree on
   * what the queue is. Filtered inside the list, a keyboard `move(1)` would walk
   * the selection to a row that is not on screen.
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
   * falls through to the top of the queue. Two things depend on this:
   *
   *   1. First byte. An effect does not run on the server, so seeding the
   *      selection in one made the whole reading panel render as "nothing
   *      selected" in the server HTML — the board would answer its own question
   *      only after hydration.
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
          setFlash({ text: `Refused (${res.status}) — ${data.error ?? "unknown error"}`, bad: true });
          return;
        }
        lastJson.current = JSON.stringify(data.snapshot);
        setSnapshot(data.snapshot);
        setFlash({
          text: data.queued
            ? `Queued — ${slug}. Nothing was sent; send it by hand.`
            : `Recorded ${decision} — ${slug}`,
          bad: false,
        });
      } catch (e) {
        setFlash({ text: `Failed — ${e instanceof Error ? e.message : String(e)}`, bad: true });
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
   * The view lives in the URL so it can be linked and reloaded onto. Swapped
   * with replaceState rather than a router push: this is which pane you are
   * looking at, not a place in history, and pushing would make Back walk the
   * views instead of leaving the board.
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

  const NAV = [
    { id: "now" as Desk, label: "Queue", icon: "inbox" as const, count: counts.total },
    { id: "extro" as Desk, label: "Contacts", icon: "users" as const, count: snapshot.contacts.length },
    { id: "pirate" as Desk, label: "Hall Street Fund", icon: "building" as const, count: snapshot.alumni.length },
    /**
     * hunter counts DOORS HE DOESN'T HAVE, not roles. On this board a count is
     * load, and load here means "relationships to build". Counting the role
     * files would make it read as a job board — the surface `/roles` already is
     * — and the number would barely move from pass to pass. The gap count is the
     * thing this view is for and the thing that changes when hunter finds
     * something.
     */
    { id: "hunter" as Desk, label: "Hunter", icon: "compass" as const, count: snapshot.career.gaps.length },
  ];

  const TITLES: Record<Desk, { title: string; sub: string }> = {
    now: { title: "Queue", sub: "Who to contact now, and what to say" },
    extro: { title: "Contacts", sub: "The 1:1 relationship roster, by lane" },
    pirate: { title: "Hall Street Fund", sub: "The institutional alumni ask" },
    hunter: { title: "Hunter", sub: "Live roles with nobody in the CRM to ask" },
  };

  return (
    <main className="nx flex h-screen w-screen overflow-hidden">
      {/* ── navigation rail ────────────────────────────────────────────── */}
      <nav className="nx-rail flex flex-col" aria-label="Network CRM sections">
        <div className="px-3 py-4">
          <Link
            href="/dash"
            className="nx-meta mb-4 flex items-center gap-1.5 px-1 hover:text-[var(--nx-fg)]"
          >
            <Icon name="chevron-left" className="!h-3.5 !w-3.5" />
            Dashboards
          </Link>
          <div className="px-1">
            <div className="nx-h1">Network CRM</div>
            <div className="nx-mono mt-0.5">{snapshot.today}</div>
          </div>
        </div>

        <div className="flex flex-col gap-0.5 px-2">
          {NAV.map((n) => (
            <button
              key={n.id}
              type="button"
              onClick={() => selectDesk(n.id)}
              aria-current={desk === n.id ? "page" : undefined}
              className="nx-nav"
            >
              <span className="nx-nav-dot" />
              <Icon name={n.icon} />
              <span style={{ fontSize: 13 }}>{n.label}</span>
              <span className="nx-nav-count nx-num">{n.count}</span>
            </button>
          ))}
        </div>

        <div className="mt-auto px-4 py-4">
          <p className="nx-meta">
            Markdown is the source of truth. This board records decisions and queues messages —
            nothing sends from here.
          </p>
        </div>
      </nav>

      {/* ── working area ───────────────────────────────────────────────── */}
      <div className="flex min-w-0 flex-1 flex-col">
        <header className="nx-header">
          <div className="min-w-0">
            <h1 className="nx-h1">{TITLES[desk].title}</h1>
            <p className="nx-meta">{TITLES[desk].sub}</p>
          </div>
          {desk === "now" && counts.ready > 0 && (
            <span className="nx-meta ml-auto">
              <b style={{ color: "var(--nx-fg)" }}>{counts.ready}</b> ready to send ·{" "}
              <b style={{ color: "var(--nx-fg)" }}>{counts.late}</b> late
            </span>
          )}
          {/*
            The sheet is a third renderer of this same markdown, not a second
            store — see bin/sheets/README.md. It is where the whole board is
            workable off this box (phone, library, a recruiting event), which
            the cockpit is not.
          */}
          <a
            href={SHEET_URL}
            target="_blank"
            rel="noreferrer"
            className={`nx-meta ${desk === "now" && counts.ready > 0 ? "ml-3" : "ml-auto"} hover:underline`}
            style={{ color: "var(--nx-fg)" }}
            title="People, messages, applications and the action queue — synced daily from these same files"
          >
            Open in Sheets ↗
          </a>
        </header>

        {(snapshot.errors.length > 0 || flash) && (
          <div className="shrink-0 px-5 pt-3">
            <ErrorBanner errors={snapshot.errors} />
            {flash && (
              <div className={snapshot.errors.length ? "mt-2" : ""}>
                <Callout tone={flash.bad ? "danger" : "ok"} role="status">
                  <p className="nx-body" style={{ color: "var(--nx-fg)" }}>
                    {flash.text}
                  </p>
                </Callout>
              </div>
            )}
          </div>
        )}

        <div className="min-h-0 flex-1">
          {desk === "now" && (
            <div className="grid h-full min-h-0 grid-rows-[minmax(0,42%)_minmax(0,58%)] lg:grid-cols-[minmax(300px,26%)_minmax(0,1fr)] lg:grid-rows-1">
              <div className="min-h-0 lg:h-full" style={{ borderRight: "1px solid var(--nx-line-2)" }}>
                <QueueList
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
                <DetailPanel
                  item={selected}
                  onDecide={decide}
                  pending={pending}
                  onOpenContact={setOpenSlug}
                />
              </div>
            </div>
          )}

          {desk === "extro" && <ContactsView snapshot={snapshot} onOpen={setOpenSlug} />}
          {desk === "pirate" && <FundView snapshot={snapshot} />}
          {desk === "hunter" && <HunterView snapshot={snapshot} onOpen={setOpenSlug} />}
        </div>

        <StatusBar snapshot={snapshot} />
      </div>

      <ContactDrawer
        contact={openContact}
        hunter={openSlug ? (snapshot.career.referrals[openSlug] ?? []) : []}
        onClose={() => setOpenSlug(null)}
      />
    </main>
  );
}
