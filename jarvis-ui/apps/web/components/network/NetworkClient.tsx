"use client";

import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import Link from "next/link";
import type { NetworkSnapshot } from "@/lib/network";
import type { DecisionValue } from "@/lib/network-parse.mjs";
import type { WorkbookMeta } from "@/lib/st-workbook";
import { cockpitFetch } from "@/lib/cockpitFetch";
import { ContactDrawer, type CrmAssignRequest } from "./ContactDrawer";
import { ContactsView } from "./ContactsView";
import { CRM_IDS, CRM_META, scopeSnapshot, secondaryIn, unclassified, type CrmId } from "./crm";
import { deskFor, desksFor, type Desk } from "./desk";
import { DetailPanel } from "./DetailPanel";
import { DraftsView } from "./DraftsView";
import { Callout, ErrorBanner, Icon } from "./ds";
import { FundView } from "./FundView";
import { HunterView } from "./HunterView";
import { QueueList } from "./QueueList";
import { StatusBar } from "./StatusBar";
import { UnclassifiedView } from "./UnclassifiedView";
import { buildWorklist, worklistCounts } from "./work";

/**
 * Network CRM — the application shell.
 *
 * Same server-component -> client-component -> /api/* shape as /pipeline: the
 * page server-renders `readNetwork()` so the board paints on first byte, then
 * this component polls and persists decisions through `/api/network/*`.
 *
 * FOUR CRMs, ONE SNAPSHOT (2026-10-15). The rail opens with a CRM switcher —
 * S&T, Auctus, Alt. Ego, Entrepreneurship — and every desk below it works inside
 * the selected CRM: its own queue, roster, drafts and funnel. The CRMs are
 * scopes over one parsed snapshot (`scopeSnapshot`), not four stores, so a
 * contact can never drift between two copies of itself. Unclassified contacts
 * belong to none of them and have their own view, where Kenneth assigns them.
 *
 * THE SHELL ANSWERS ONE QUESTION FIRST: who do I contact right now, and what do
 * I say. That gets the whole Queue view as a master/detail — an ordered list on
 * the left, the message and the research behind it on the right.
 *
 * The rail carries each view's load as a count. Those counts are computed from
 * the UNFILTERED (but CRM-scoped) data on purpose — a number that shrank when
 * Kenneth typed into the queue search would misreport the size of the job.
 *
 * The poll runs at 20s: the underlying files change on an agent pass, a few
 * times a day. It pauses while a write is in flight so a tick can never
 * overwrite the response to a click.
 */
/**
 * The recruiting command sheet — the same contacts, drafts and roles this
 * cockpit reads, projected into Google Sheets by `bin/sheets/sync.mjs`.
 */
const SHEET_URL =
  "https://docs.google.com/spreadsheets/d/10lXHi53unpihRyETFq7GrCbIvyLRlmluNM4dP6IxLCE/edit";

/** Build time in ET, the cockpit's day clock. Fixed locale + zone so SSR and hydration agree. */
const fmtBuilt = (iso: string) =>
  new Intl.DateTimeFormat("en-US", {
    timeZone: "America/New_York",
    month: "short",
    day: "numeric",
    hour: "numeric",
    minute: "2-digit",
  }).format(new Date(iso));

export function NetworkClient({
  initial,
  initialCrm = "st",
  initialDesk = "now",
  initialContact = null,
  initialWorkbook = null,
}: {
  initial: NetworkSnapshot;
  initialCrm?: CrmId;
  initialDesk?: Desk;
  /** `?contact=` from the URL, already isSafeSlug-validated on the server. */
  initialContact?: string | null;
  /** S&T workbook build meta, read on the server. Null when the read failed. */
  initialWorkbook?: WorkbookMeta | null;
}) {
  const contactFound = initialContact !== null && initial.contacts.some((c) => c.slug === initialContact);
  const [snapshot, setSnapshot] = useState<NetworkSnapshot>(initial);
  const [crm, setCrm] = useState<CrmId>(initialCrm);
  const [desk, setDesk] = useState<Desk>(initialDesk);
  const [selectedId, setSelectedId] = useState<string | null>(null);
  const [openSlug, setOpenSlug] = useState<string | null>(contactFound ? initialContact : null);
  const [pending, setPending] = useState<string | null>(null);
  // A deep link to a slug that no longer exists (renamed, merged) must say so,
  // not quietly paint the queue as if the link had worked.
  const [flash, setFlash] = useState<{ text: string; bad: boolean } | null>(
    initialContact !== null && !contactFound
      ? { text: `No contact "${initialContact}" on file — the link may be stale (renamed or merged).`, bad: true }
      : null,
  );
  const [workbook, setWorkbook] = useState<WorkbookMeta | null>(initialWorkbook);
  const [query, setQuery] = useState("");
  const [readyOnly, setReadyOnly] = useState(false);
  const busy = useRef(false);
  const lastJson = useRef("");

  /** The selected CRM's slice of the snapshot. Every CRM-scoped desk reads this. */
  const scoped = useMemo(() => scopeSnapshot(snapshot, crm), [snapshot, crm]);
  const unsorted = useMemo(() => unclassified(snapshot), [snapshot]);
  const alsoTagged = useMemo(() => secondaryIn(snapshot, crm), [snapshot, crm]);

  const items = useMemo(() => buildWorklist(scoped), [scoped]);
  const counts = useMemo(() => worklistCounts(items), [items]);

  /**
   * The queue Kenneth is actually looking at. Filtering happens HERE rather than
   * inside `QueueList` so the arrow keys, the "next row after a verdict"
   * fall-through and the rendered list all agree on what the queue is.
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
   * Selection is DERIVED during render, not set in an effect — so the server
   * HTML already shows the top row selected, and when a verdict removes the
   * selected row the next one is selected with no click in between.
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

  /**
   * The workbook's build time and reconcile count change only when OUTCRY's
   * build runs (~30 s, by hand). A 60 s stat poll, only while the S&T rail —
   * the one that shows it — is up.
   */
  useEffect(() => {
    if (crm !== "st") return;
    let cancelled = false;
    const load = async () => {
      try {
        const res = await fetch("/api/network/workbook/meta", { cache: "no-store" });
        if (!res.ok) return;
        const data = (await res.json()) as { ok: boolean; meta?: WorkbookMeta };
        if (!cancelled && data.ok && data.meta) setWorkbook(data.meta);
      } catch {
        // keep the last good read
      }
    };
    const id = window.setInterval(load, 60000);
    return () => {
      cancelled = true;
      window.clearInterval(id);
    };
  }, [crm]);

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
        // unresearched draft look approved.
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

  /**
   * Put a contact in a CRM. Writes only `crm-overrides.json` — never the contact
   * file, which is extro's. Nothing is queued or sent.
   */
  const assign = useCallback(async (req: CrmAssignRequest) => {
    setPending(`crm:${req.slug}`);
    busy.current = true;
    try {
      const res = await cockpitFetch("/api/network/crm", {
        method: "POST",
        headers: { "content-type": "application/json" },
        body: JSON.stringify(req),
      });
      const data = (await res.json().catch(() => ({ ok: false, error: "unreadable response" }))) as {
        ok: boolean;
        snapshot?: NetworkSnapshot;
        error?: string;
      };
      if (!res.ok || !data.ok || !data.snapshot) {
        setFlash({ text: `Refused (${res.status}) — ${data.error ?? "unknown error"}`, bad: true });
        return;
      }
      lastJson.current = JSON.stringify(data.snapshot);
      setSnapshot(data.snapshot);
      const where = req.clear
          ? "override cleared — the classifier decides again"
          : req.crm === "unclassified"
            ? "held unclassified"
            : req.secondary
              ? `tags saved (primary ${req.crm === undefined ? "unchanged" : CRM_META[req.crm as CrmId]?.label ?? "unclassified"} pinned)`
              : `moved to ${CRM_META[req.crm as CrmId].label}`;
      setFlash({ text: `${req.slug} — ${where}. Contact file untouched.`, bad: false });
    } catch (e) {
      setFlash({ text: `Failed — ${e instanceof Error ? e.message : String(e)}`, bad: true });
    } finally {
      busy.current = false;
      setPending(null);
    }
  }, []);

  useEffect(() => {
    if (!flash) return;
    const id = window.setTimeout(() => setFlash(null), flash.bad ? 12000 : 5000);
    return () => window.clearTimeout(id);
  }, [flash]);

  /**
   * CRM and desk live in the URL so they can be linked and reloaded onto. Swapped
   * with replaceState: this is which pane you are looking at, not history.
   */
  const writeUrl = useCallback((c: CrmId, d: Desk) => {
    if (typeof window === "undefined") return;
    const url = new URL(window.location.href);
    url.searchParams.set("crm", c);
    if (d === "now") url.searchParams.delete("desk");
    else url.searchParams.set("desk", d);
    window.history.replaceState(null, "", url.toString());
  }, []);

  const selectDesk = useCallback(
    (d: Desk) => {
      setDesk(d);
      writeUrl(crm, d);
    },
    [crm, writeUrl],
  );

  const selectCrm = useCallback(
    (c: CrmId) => {
      // A desk that does not exist in the new CRM (the fund desk under Auctus)
      // falls back to the queue rather than rendering an empty pane.
      const d = deskFor(desk, c);
      setCrm(c);
      setDesk(d);
      setSelectedId(null);
      setQuery("");
      writeUrl(c, d);
    },
    [desk, writeUrl],
  );

  /**
   * The open contact lives in the URL too (`?contact=<slug>`), so a drawer can be
   * linked — the S&T workbook's "Open in /network" cell does exactly that — and
   * closing it drops the param. replaceState, same reason as writeUrl.
   */
  useEffect(() => {
    const url = new URL(window.location.href);
    if (openSlug) url.searchParams.set("contact", openSlug);
    else url.searchParams.delete("contact");
    if (url.toString() !== window.location.href) window.history.replaceState(null, "", url.toString());
  }, [openSlug]);

  // The drawer opens from ANY view, including Unclassified — so it looks in the
  // full snapshot, not the CRM slice.
  const openContact = snapshot.contacts.find((c) => c.slug === openSlug) ?? null;

  const DESK_NAV: Record<Exclude<Desk, "sort">, { label: string; icon: Parameters<typeof Icon>[0]["name"]; count: number }> = {
    now: { label: "Queue", icon: "inbox", count: counts.total },
    extro: { label: "Contacts", icon: "users", count: scoped.contacts.length },
    drafts: {
      label: "Drafts",
      icon: "file",
      count: scoped.contacts.reduce((n, c) => n + c.drafts.filter((d) => !d.retired).length, 0),
    },
    pirate: { label: "Hall Street Fund", icon: "building", count: snapshot.alumni.length },
    /** hunter counts DOORS HE DOESN'T HAVE, not roles — load here means relationships to build. */
    hunter: { label: "Hunter", icon: "compass", count: snapshot.career.gaps.length },
  };

  const crmName = CRM_META[crm].label;
  const TITLES: Record<Desk, { title: string; sub: string }> = {
    now: { title: `${crmName} · Queue`, sub: "Who to contact now, and what to say" },
    extro: { title: `${crmName} · Contacts`, sub: CRM_META[crm].game },
    drafts: { title: `${crmName} · Drafts`, sub: "Every message on file, its verdict, and the funnel" },
    pirate: { title: "S&T · Hall Street Fund", sub: "The institutional alumni ask" },
    hunter: { title: "S&T · Hunter", sub: "Live roles with nobody in the CRM to ask" },
    sort: { title: "Unclassified", sub: "Contacts no rule could place — assign each to a CRM" },
  };

  return (
    <main className="nx flex h-screen w-screen overflow-hidden">
      {/* ── navigation rail ────────────────────────────────────────────── */}
      <nav className="nx-rail nx-scroll flex flex-col overflow-y-auto" aria-label="Network CRM sections">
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

        <div className="px-2" role="group" aria-label="Choose a CRM">
          <div className="nx-label mb-1.5 px-2">CRM</div>
          <div className="flex flex-col gap-0.5">
            {CRM_IDS.map((id) => (
              <button
                key={id}
                type="button"
                onClick={() => selectCrm(id)}
                aria-pressed={crm === id && desk !== "sort"}
                className="nx-crm"
                title={CRM_META[id].game}
              >
                <span>{CRM_META[id].label}</span>
                <span className="nx-nav-count nx-num">{snapshot.crm.counts[id]}</span>
              </button>
            ))}
          </div>
        </div>

        <div className="mt-4 flex flex-col gap-0.5 px-2">
          <div className="nx-label mb-1 px-2">{crmName}</div>
          {desksFor(crm).map((id) => {
            const n = DESK_NAV[id as Exclude<Desk, "sort">];
            return (
              <button
                key={id}
                type="button"
                onClick={() => selectDesk(id)}
                aria-current={desk === id ? "page" : undefined}
                className="nx-nav"
              >
                <span className="nx-nav-dot" />
                <Icon name={n.icon} />
                <span style={{ fontSize: 13 }}>{n.label}</span>
                <span className="nx-nav-count nx-num">{n.count}</span>
              </button>
            );
          })}
        </div>

        {crm === "st" && (
          <div className="mt-4 px-2" aria-label="S&T recruiting workbook">
            <div className="nx-label mb-1 px-2">Workbook</div>
            {workbook?.exists ? (
              <div className="px-2">
                <a
                  href="/api/network/workbook"
                  download
                  className="nx-nav"
                  style={{ paddingLeft: 0 }}
                  title="Download OUTCRY's S&T recruiting workbook (os/career/st-workbook). Read-only here — this board never writes or rebuilds it."
                >
                  <Icon name="file" />
                  <span style={{ fontSize: 13 }}>S&amp;T workbook ↓</span>
                </a>
                {/* Browser ICU may emit U+202F before "PM" where Node emits a space. */}
                <div className="nx-mono mt-0.5" suppressHydrationWarning>built {workbook.builtAt ? fmtBuilt(workbook.builtAt) : "—"}</div>
                {workbook.servedNew && (
                  <div className="nx-meta" style={{ color: "var(--nx-warn)" }}>
                    Excel held the workbook at last build — this is the .NEW copy.
                  </div>
                )}
                {workbook.openInExcel && !workbook.servedNew && (
                  <div className="nx-meta">Open in Excel now; a rebuild writes a .NEW copy.</div>
                )}
                {workbook.reconcile.exists && (
                  <div
                    className="nx-meta"
                    title="os/career/st-workbook/RECONCILE.md — Yes marks typed in the workbook that the outcome ledger lacks, each with its mark_sent / mark_reply command"
                    style={workbook.reconcile.open > 0 ? { color: "var(--nx-fg)" } : undefined}
                  >
                    {workbook.reconcile.open > 0 ? (
                      <>
                        <b className="nx-num">{workbook.reconcile.open}</b> to reconcile (RECONCILE.md)
                      </>
                    ) : (
                      "Ledger reconciled"
                    )}
                  </div>
                )}
              </div>
            ) : (
              <p className="nx-meta px-2">
                {workbook ? "Not built yet — py -3 os/career/st-workbook/build.py" : "Workbook status unreadable"}
              </p>
            )}
          </div>
        )}

        <div className="mt-4 flex flex-col gap-0.5 px-2">
          <button
            type="button"
            onClick={() => selectDesk("sort")}
            aria-current={desk === "sort" ? "page" : undefined}
            className="nx-nav"
            title="Contacts that belong to no CRM yet"
          >
            <span className="nx-nav-dot" />
            <Icon name="tag" />
            <span style={{ fontSize: 13 }}>Unclassified</span>
            <span className="nx-nav-count nx-num">{unsorted.length}</span>
          </button>
        </div>

        <div className="mt-auto px-4 py-4">
          <p className="nx-meta">
            Markdown is the source of truth. This board records decisions, CRM assignments and queues
            messages — nothing sends from here.
          </p>
        </div>
      </nav>

      {/* ── working area ───────────────────────────────────────────────── */}
      <div className="flex min-w-0 flex-1 flex-col">
        <header className="nx-header">
          <div className="min-w-0">
            <h1 className="nx-h1">{TITLES[desk].title}</h1>
            <p className="nx-meta truncate">{TITLES[desk].sub}</p>
          </div>
          {desk === "now" && counts.ready > 0 && (
            <span className="nx-meta ml-auto">
              <b style={{ color: "var(--nx-fg)" }}>{counts.ready}</b> ready to send ·{" "}
              <b style={{ color: "var(--nx-fg)" }}>{counts.late}</b> late
            </span>
          )}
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

        {(snapshot.errors.length > 0 || snapshot.crm.errors.length > 0 || flash) && (
          <div className="shrink-0 px-5 pt-3">
            <ErrorBanner errors={snapshot.errors} />
            {snapshot.crm.errors.length > 0 && (
              <div className={snapshot.errors.length ? "mt-2" : ""}>
                <Callout tone="warn" role="alert" title="CRM overrides unreadable">
                  {snapshot.crm.errors.map((e, i) => (
                    <div key={i} className="nx-mono mt-1" style={{ color: "var(--nx-fg)" }}>
                      {e}
                    </div>
                  ))}
                </Callout>
              </div>
            )}
            {flash && (
              <div className={snapshot.errors.length || snapshot.crm.errors.length ? "mt-2" : ""}>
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

          {desk === "extro" && (
            <ContactsView snapshot={scoped} onOpen={setOpenSlug} also={alsoTagged} crmLabel={crmName} />
          )}
          {desk === "drafts" && <DraftsView snapshot={scoped} crm={crm} onOpen={setOpenSlug} />}
          {desk === "pirate" && <FundView snapshot={snapshot} />}
          {desk === "hunter" && <HunterView snapshot={snapshot} onOpen={setOpenSlug} />}
          {desk === "sort" && (
            <UnclassifiedView
              snapshot={snapshot}
              contacts={unsorted}
              onOpen={setOpenSlug}
              onAssign={assign}
              pending={pending}
              disabled={snapshot.crm.errors.length > 0}
            />
          )}
        </div>

        <StatusBar snapshot={snapshot} />
      </div>

      <ContactDrawer
        contact={openContact}
        hunter={openSlug ? (snapshot.career.referrals[openSlug] ?? []) : []}
        onClose={() => setOpenSlug(null)}
        onAssign={assign}
        assignPending={openSlug ? pending === `crm:${openSlug}` : false}
        assignDisabled={snapshot.crm.errors.length > 0}
      />
    </main>
  );
}
