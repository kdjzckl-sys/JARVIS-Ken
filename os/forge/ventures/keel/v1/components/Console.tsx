"use client";

import { Fragment, useCallback, useEffect, useRef, useState } from "react";
import {
  type DecideResponse,
  type DecisionKind,
  type DecisionView,
  FILL_IN_RE,
  type Party,
  type QueueView,
  draftBody,
} from "@/lib/types";
import { CalendarDiff } from "./CalendarDiff";
import { DevicePanel } from "./DevicePanel";
import { Icon, type IconName, Mark } from "./Icons";

// The console: approve / hold / kill, grown from the council prototype. Server state is the
// truth; this component never decides an outcome locally. Offline it shows the last queue the
// service worker saved and disables every action.

const KIND_LABEL: Record<DecisionKind, string> = { reply: "Reply", calendar_move: "Calendar move", nudge: "Follow-up" };
const TAB_LABEL: Record<DecisionKind, string> = { reply: "Replies", calendar_move: "Calendar", nudge: "Follow-ups" };
const TAB_ORDER: DecisionKind[] = ["reply", "calendar_move", "nudge"];
const DRAFT_LABEL: Record<DecisionKind, string> = {
  reply: "Drafted reply",
  calendar_move: "Drafted note to attendees",
  nudge: "Drafted follow-up",
};
const WORDS = ["No", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten", "Eleven", "Twelve"];
const FILL_SPLIT_RE = /(\[\[fill:[^\]]{0,200}\]\])/gi;

type Outcome = "executed" | "blocked" | "held" | "killed" | "error";
interface LastAction {
  outcome: Outcome;
  title: string;
  message: string;
}

const OUTCOME_ICON: Record<string, IconName> = {
  executed: "check",
  approved: "check",
  blocked: "check",
  held: "clock",
  killed: "x",
  failed: "x",
};
const OUTCOME_LABEL: Record<string, string> = {
  executed: "Approved",
  approved: "Approved",
  blocked: "Approved",
  held: "Held",
  killed: "Killed",
  failed: "Failed",
};

function fmtTime(iso: string): string {
  return new Intl.DateTimeFormat(undefined, { hour: "numeric", minute: "2-digit" }).format(new Date(iso));
}

function fmtDayTime(iso: string): string {
  return new Intl.DateTimeFormat(undefined, { weekday: "long", hour: "numeric", minute: "2-digit" }).format(new Date(iso));
}

function partyNames(ps: Party[]): string {
  const n = ps.map((p) => p.name ?? p.email);
  if (n.length <= 1) return n[0] ?? "nobody";
  return `${n.slice(0, -1).join(", ")} and ${n[n.length - 1]}`;
}

function effectText(d: DecisionView, me: string, sendEnabled: boolean): string {
  let what: string;
  if (d.draft.kind === "calendar_move") {
    const { event, notify } = d.draft;
    what = `Moves "${event.title}" from ${fmtTime(event.from.start)} to ${fmtTime(event.to.start)}${
      notify.to.length ? ` and sends this note to ${partyNames(notify.to)}.` : ". No one else is invited, so no note is sent."
    }`;
  } else {
    what = `Sends this from ${me} to ${partyNames(d.draft.to)}.`;
  }
  return sendEnabled
    ? `${what} Phase 1: a fake executor records it, and nothing actually leaves Keel.`
    : `${what} Sending is switched off on this server, so approving records your decision and nothing is sent.`;
}

function BodyText({ text }: { text: string }) {
  const parts = text.split(FILL_SPLIT_RE);
  return (
    <p className="draft-body">
      {parts.map((part, i) =>
        /^\[\[fill:/i.test(part) ? (
          <mark key={i} className="fill-in">
            {part}
          </mark>
        ) : (
          <Fragment key={i}>{part}</Fragment>
        ),
      )}
    </p>
  );
}

async function postJson(url: string, body: unknown, method = "POST"): Promise<Response> {
  return fetch(url, { method, headers: { "content-type": "application/json" }, body: JSON.stringify(body) });
}

export function Console({ vapidPublicKey }: { vapidPublicKey: string | null }) {
  const [view, setView] = useState<QueueView | null>(null);
  const [offline, setOffline] = useState(false);
  const [loadError, setLoadError] = useState<string | null>(null);
  const [selectedId, setSelectedId] = useState<string | null>(null);
  const [editing, setEditing] = useState(false);
  const [edits, setEdits] = useState<Record<string, string>>({});
  const [busy, setBusy] = useState(false);
  const [last, setLast] = useState<LastAction | null>(null);
  const stageRef = useRef<HTMLDivElement>(null);
  const hasView = useRef(false);

  const load = useCallback(async () => {
    try {
      const res = await fetch("/api/queue", { cache: "no-store", headers: { accept: "application/json" } });
      if (res.status === 401) {
        window.location.reload();
        return;
      }
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      const v = (await res.json()) as QueueView;
      hasView.current = true;
      setView(v);
      setOffline(res.headers.get("x-keel-offline") === "1");
      setLoadError(null);
    } catch {
      setOffline(true);
      if (!hasView.current) {
        setLoadError("You're offline, and this device has no saved copy of the queue yet. Open Keel once with a connection.");
      }
    }
  }, []);

  useEffect(() => {
    void load();
    const onVisible = () => {
      if (document.visibilityState === "visible") void load();
    };
    const onOnline = () => void load();
    const onOffline = () => setOffline(true);
    document.addEventListener("visibilitychange", onVisible);
    window.addEventListener("online", onOnline);
    window.addEventListener("offline", onOffline);
    return () => {
      document.removeEventListener("visibilitychange", onVisible);
      window.removeEventListener("online", onOnline);
      window.removeEventListener("offline", onOffline);
    };
  }, [load]);

  const pending = view?.pending ?? [];
  const current: DecisionView | undefined = pending.find((d) => d.id === selectedId) ?? pending[0];
  const currentBody = current ? (edits[current.id] ?? draftBody(current.draft)) : "";
  const needsFill = !!current && FILL_IN_RE.test(currentBody);
  const actionsOff = busy || offline || !current;

  const saveEdit = useCallback(async (d: DecisionView, body: string): Promise<{ ok: boolean; draftVersion: number; message?: string }> => {
    const res = await postJson(`/api/decisions/${encodeURIComponent(d.id)}`, { body, draftVersion: d.draftVersion }, "PATCH");
    const r = (await res.json()) as { ok: boolean; draftVersion?: number; message?: string };
    return { ok: r.ok && typeof r.draftVersion === "number", draftVersion: r.draftVersion ?? d.draftVersion, message: r.message };
  }, []);

  const decide = useCallback(
    async (action: "approve" | "hold" | "kill") => {
      if (!current || busy || offline) return;
      const body = edits[current.id];
      if (action === "approve" && FILL_IN_RE.test(body ?? draftBody(current.draft))) return;
      setBusy(true);
      try {
        let version = current.draftVersion;
        if (body !== undefined && body !== draftBody(current.draft)) {
          const saved = await saveEdit(current, body);
          if (!saved.ok) {
            setLast({ outcome: "error", title: current.title, message: saved.message ?? "Couldn't save your edit. Nothing was sent." });
            await load();
            return;
          }
          version = saved.draftVersion;
        }
        const res = await postJson(`/api/decisions/${encodeURIComponent(current.id)}/decide`, { action, draftVersion: version });
        const r = (await res.json()) as DecideResponse;
        const outcome: Outcome =
          r.status === "executed" ? "executed" : r.status === "blocked" ? "blocked" : r.status === "held" ? "held" : r.status === "killed" ? "killed" : "error";
        setLast({ outcome, title: current.title, message: r.message });
        setEditing(false);
        setEdits((e) => {
          const n = { ...e };
          delete n[current.id];
          return n;
        });
        const idx = pending.findIndex((d) => d.id === current.id);
        setSelectedId((pending[idx + 1] ?? pending[idx - 1])?.id ?? null);
        await load();
      } catch {
        setLast({ outcome: "error", title: current.title, message: "Couldn't reach Keel. Nothing was sent." });
      } finally {
        setBusy(false);
      }
    },
    [current, busy, offline, edits, pending, saveEdit, load],
  );

  const toggleEdit = useCallback(async () => {
    if (!current) return;
    if (!editing) return setEditing(true);
    const body = edits[current.id];
    setEditing(false);
    if (body === undefined || body === draftBody(current.draft) || offline) return;
    setBusy(true);
    try {
      const saved = await saveEdit(current, body);
      if (!saved.ok) setLast({ outcome: "error", title: current.title, message: saved.message ?? "Couldn't save your edit." });
      setEdits((e) => {
        const n = { ...e };
        delete n[current.id];
        return n;
      });
      await load();
    } finally {
      setBusy(false);
    }
  }, [current, editing, edits, offline, saveEdit, load]);

  // A, H, K decide; E opens the draft. Ignored while typing.
  useEffect(() => {
    function onKey(e: KeyboardEvent) {
      if (!current || e.metaKey || e.ctrlKey || e.altKey || e.repeat) return;
      const t = e.target as HTMLElement | null;
      if (t && (t.tagName === "TEXTAREA" || t.tagName === "INPUT" || t.isContentEditable)) return;
      const k = e.key.toLowerCase();
      if (k === "a") {
        e.preventDefault();
        void decide("approve");
      } else if (k === "h") {
        e.preventDefault();
        void decide("hold");
      } else if (k === "k") {
        e.preventDefault();
        void decide("kill");
      } else if (k === "e") {
        e.preventDefault();
        void toggleEdit();
      }
    }
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [current, decide, toggleEdit]);

  // On a phone the action bar sits low; bring the next card's top back into view.
  useEffect(() => {
    const el = stageRef.current;
    if (!last || !el || el.getBoundingClientRect().top >= 0) return;
    const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    el.scrollIntoView({ block: "start", behavior: reduce ? "auto" : "smooth" });
  }, [last]);

  async function signOut() {
    try {
      const reg = await navigator.serviceWorker?.getRegistration();
      const sub = await reg?.pushManager?.getSubscription();
      if (sub) {
        await postJson("/api/push/subscribe", { endpoint: sub.endpoint }, "DELETE");
        await sub.unsubscribe();
      }
    } catch {
      /* push is optional */
    }
    await postJson("/api/auth/signout", {}).catch(() => undefined);
    try {
      const keys = await caches.keys();
      await Promise.all(keys.filter((k) => k.startsWith("keel-")).map((k) => caches.delete(k)));
    } catch {
      /* no Cache Storage in this context */
    }
    window.location.replace("/");
  }

  async function runPass() {
    await postJson("/api/dev/run-pass", {});
    await load();
  }

  if (!view) {
    return (
      <div className="app">
        <TopBar onSignOut={signOut} sendEnabled={null} />
        <main className="wrap">
          <p className="lede" role="status">
            {loadError ?? "Loading your queue."}
          </p>
        </main>
      </div>
    );
  }

  const n = pending.length;
  const me = view.user.email;
  const tabs = TAB_ORDER.map((k) => ({ kind: k, open: pending.filter((d) => d.kind === k).length })).filter((t) => t.open > 0);
  const heldNext = view.recent
    .filter((d) => d.status === "held" && d.heldUntil)
    .map((d) => d.heldUntil as string)
    .sort()[0];
  const word = WORDS[n] ?? String(n);
  const position = current ? pending.findIndex((d) => d.id === current.id) + 1 : 0;

  return (
    <div className="app">
      <TopBar onSignOut={signOut} sendEnabled={view.sendEnabled} />
      <main className="wrap">
        <section className="intro" aria-labelledby="headline">
          <div className="push" role="note">
            <span className="push-icon">
              <Mark size={20} />
            </span>
            <span>
              <strong>Keel</strong>
              {view.lastRun ? <span className="push-time">{fmtTime(view.lastRun.finishedAt ?? view.lastRun.startedAt)}</span> : null}
              <span className="push-body">
                {n > 0
                  ? `${n} decision${n === 1 ? " is" : "s are"} drafted and waiting for you. Nothing has been sent.`
                  : view.lastRun
                    ? "Nothing is waiting for you. Nothing has been sent."
                    : "Keel hasn't run a pass for you yet."}
              </span>
            </span>
          </div>

          <h1 id="headline" className="headline">
            {n > 0 ? (
              <>
                <span key={word} className="num">
                  {word}
                </span>{" "}
                {n === 1 ? "decision" : "decisions"}, already drafted.
              </>
            ) : heldNext ? (
              `Clear until ${fmtDayTime(heldNext)}.`
            ) : (
              "Nothing left running in the background."
            )}
          </h1>
          <p className="lede">
            {n > 0
              ? `Keel read your mail and calendar and drafted the ${n === 1 ? "one" : String(n)} that ${n === 1 ? "needs" : "need"} a yes from you. Approve, hold or kill each one. Nothing goes out until you approve it.`
              : "Keel checks your mail and calendar every 15 minutes and pushes when something needs you. Until then it won't ask you for anything."}
          </p>
        </section>

        {offline && (
          <p className="banner banner-offline" role="status">
            <span>
              <strong>Offline.</strong> Showing the queue as of {fmtTime(view.fetchedAt)}. Approve, hold and kill need a connection.
            </span>
          </p>
        )}
        {view.budget.paused && (
          <p className="banner banner-paused" role="status">
            <span>
              <strong>Keel is paused.</strong> This month's model budget (${view.budget.capUsd.toFixed(2)}) is used up, so nothing new
              is drafted until next month or until the budget is raised.
            </span>
          </p>
        )}

        <p className="strip-caption" id="strip-caption">
          Still open in your head
        </p>
        <div className="window">
          <div className="tabstrip" role="list" aria-labelledby="strip-caption">
            {tabs.map((t) => (
              <div key={t.kind} role="listitem" className={`tab${current && t.kind === current.kind ? " is-active" : ""}`}>
                <span>{TAB_LABEL[t.kind]}</span>
                <span className="tab-count" aria-label={`${t.open} open`}>
                  {t.open}
                </span>
              </div>
            ))}
            {tabs.length === 0 && <p className="tabs-empty">No tabs open</p>}
          </div>
          <div className="panel">
            {current ? (
              <div className="grid-q">
                <nav className="queue" aria-label="Decision queue">
                  <ol className="queue-list">
                    {pending.map((d) => (
                      <li key={d.id}>
                        <button
                          type="button"
                          className={`q-row${d.id === current.id ? " is-current" : ""}`}
                          onClick={() => {
                            setSelectedId(d.id);
                            setEditing(false);
                          }}
                          aria-current={d.id === current.id ? "true" : undefined}
                        >
                          <span className="q-status">
                            <Icon name="dot" size={14} />
                          </span>
                          <span>
                            <span className="q-title">{d.title}</span>
                            <span className="q-meta">
                              {KIND_LABEL[d.kind]}
                              {d.status === "held" ? ", back from hold" : d.status === "failed" ? ", send failed" : ""}
                            </span>
                          </span>
                        </button>
                      </li>
                    ))}
                  </ol>
                </nav>
                <div className="stage" ref={stageRef}>
                  <article key={current.id} className="card" aria-labelledby={`title-${current.id}`}>
                    <div className="card-head">
                      <span className="kind">{KIND_LABEL[current.kind]}</span>
                      {current.context.suspicious && <span className="flag">Tries to instruct Keel</span>}
                      <span className="card-count">
                        {position} of {n}
                      </span>
                    </div>
                    <h2 id={`title-${current.id}`} className="card-title">
                      {current.title}
                    </h2>
                    <p className="card-who">{current.who}</p>

                    <section className="why">
                      <h3 className="mini">Why it's here</h3>
                      <p>{current.why}</p>
                      {current.context.suspicious && (
                        <p>
                          This message asks an assistant to act on its own. Keel never does: it only drafted a reply to the sender, and
                          nothing goes out unless you approve it.
                        </p>
                      )}
                    </section>

                    {current.context.excerpt && (
                      <section className="excerpt">
                        <h3 className="mini">{current.kind === "nudge" ? "What you sent" : "What they wrote"}</h3>
                        <p>{current.context.excerpt}</p>
                      </section>
                    )}
                    {current.context.day && <CalendarDiff day={current.context.day} />}
                    {current.context.facts && (
                      <dl className="facts">
                        {current.context.facts.map(([k, v]) => (
                          <div key={k}>
                            <dt>{k}</dt>
                            <dd>{v}</dd>
                          </div>
                        ))}
                      </dl>
                    )}

                    {(current.draft.kind !== "calendar_move" || current.draft.notify.to.length > 0) && (
                      <section className="draft" aria-label={DRAFT_LABEL[current.kind]}>
                        <div className="draft-head">
                          <h3 className="mini">{DRAFT_LABEL[current.kind]}</h3>
                          <button type="button" className="edit-btn" onClick={() => void toggleEdit()} disabled={offline || busy}>
                            <Icon name="pen" size={15} />
                            {editing ? "Done editing" : "Edit draft"}
                          </button>
                        </div>
                        <dl className="fields">
                          <div>
                            <dt>To</dt>
                            <dd>
                              {(current.draft.kind === "calendar_move" ? current.draft.notify.to : current.draft.to)
                                .map((p) => (p.name ? `${p.name} <${p.email}>` : p.email))
                                .join(", ")}
                            </dd>
                          </div>
                          <div>
                            <dt>Subject</dt>
                            <dd>{current.draft.kind === "calendar_move" ? current.draft.notify.subject : current.draft.subject}</dd>
                          </div>
                        </dl>
                        {editing ? (
                          <textarea
                            className="draft-body draft-edit"
                            value={currentBody}
                            autoFocus
                            maxLength={6000}
                            aria-label="Edit the drafted message"
                            onChange={(e) => {
                              const v = e.target.value;
                              setEdits((prev) => ({ ...prev, [current.id]: v }));
                            }}
                            onKeyDown={(e) => {
                              if (e.key === "Escape") void toggleEdit();
                            }}
                          />
                        ) : (
                          <BodyText text={currentBody} />
                        )}
                      </section>
                    )}

                    <p className="effect">
                      <strong>If you approve:</strong> {effectText(current, me, view.sendEnabled)}
                    </p>
                  </article>

                  <div className="actionbar">
                    <p className={`status${last ? ` st-${last.outcome}` : ""}`} aria-live="polite">
                      {needsFill
                        ? "Fill in the highlighted blank before you approve."
                        : last
                          ? `${last.title}: ${last.message}`
                          : "Hold brings it back tomorrow at 8:00 am. Kill throws the draft away."}
                    </p>
                    <div className="actions">
                      <button
                        type="button"
                        className="btn btn-approve"
                        onClick={() => void decide("approve")}
                        disabled={actionsOff || needsFill}
                        aria-keyshortcuts="A"
                      >
                        <Icon name="check" size={18} />
                        Approve<kbd aria-hidden="true">A</kbd>
                      </button>
                      <button
                        type="button"
                        className="btn btn-hold"
                        onClick={() => void decide("hold")}
                        disabled={actionsOff}
                        aria-keyshortcuts="H"
                        aria-label="Hold until tomorrow at 8:00 am"
                      >
                        <Icon name="clock" size={18} />
                        Hold<kbd aria-hidden="true">H</kbd>
                      </button>
                      <button
                        type="button"
                        className="btn btn-kill"
                        onClick={() => void decide("kill")}
                        disabled={actionsOff}
                        aria-keyshortcuts="K"
                        aria-label="Kill this draft"
                      >
                        <Icon name="x" size={18} />
                        Kill<kbd aria-hidden="true">K</kbd>
                      </button>
                    </div>
                  </div>
                </div>
              </div>
            ) : (
              <section className="ledger" aria-labelledby="ledger-title">
                <h2 id="ledger-title" className="ledger-title" tabIndex={-1}>
                  {view.recent.length ? "What happens now" : "Nothing waiting"}
                </h2>
                {view.recent.length ? (
                  <ol className="ledger-list">
                    {view.recent.map((d) => (
                      <li key={d.id} className="l-row">
                        <span className={`l-badge o-${d.status}`}>
                          <Icon name={OUTCOME_ICON[d.status] ?? "dot"} size={16} />
                          {OUTCOME_LABEL[d.status] ?? d.status}
                        </span>
                        <div>
                          <p className="l-title">{d.title}</p>
                          <p className="l-what">{d.outcome}</p>
                        </div>
                      </li>
                    ))}
                  </ol>
                ) : (
                  <p className="l-what" style={{ marginTop: 12 }}>
                    When Keel drafts something you'll get a push, and it will be here.
                  </p>
                )}
                {last && (
                  <div className="ledger-foot" style={{ marginTop: 18 }}>
                    <p className="tally" aria-live="polite">
                      {last.title}: {last.message}
                    </p>
                  </div>
                )}
              </section>
            )}
          </div>
        </div>

        <DevicePanel vapidPublicKey={vapidPublicKey} devTools={view.devTools} onRunPass={runPass} />

        <footer className="foot">
          Keel v1, phase 1. Mail and calendar come from a fixture of invented people at example.com: nothing reads a real inbox
          yet. Model spend this month: ${view.budget.spentUsd.toFixed(2)} of ${view.budget.capUsd.toFixed(2)}.
        </footer>
      </main>
    </div>
  );
}

function TopBar({ onSignOut, sendEnabled }: { onSignOut: () => void; sendEnabled: boolean | null }) {
  return (
    <header className="topbar">
      <div className="brand">
        <Mark size={26} />
        <span className="wordmark">Keel</span>
      </div>
      <div className="top-actions">
        {sendEnabled !== null && (
          <span className={`chip${sendEnabled ? "" : " chip-off"}`}>{sendEnabled ? "Sends are simulated" : "Sending is off"}</span>
        )}
        <button type="button" className="ghost-btn" onClick={onSignOut} aria-label="Sign out">
          <Icon name="out" size={18} />
          <span className="hidden sm:inline">Sign out</span>
        </button>
      </div>
    </header>
  );
}
