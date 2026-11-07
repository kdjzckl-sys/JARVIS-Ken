"use client";

import { Fragment, type ReactNode, useCallback, useEffect, useMemo, useRef, useState } from "react";
import { BULB_D, FIN_D, WATERLINE_RECT } from "@/lib/brand/icons";
import { findClaims, unseenClaims } from "@/lib/claims";
import { afterDecide } from "@/lib/client/after-decide";
import { deviceHandoffPath } from "@/lib/client/device";
import { ACTIVITY_EVENTS, type ActivityClock, POLL_MS, activityClock } from "@/lib/client/poll";
import {
  APPROVE_SUB_BY_PATH,
  type HandoffPath,
  chipText,
  decidedElsewhereLine,
  effectSuffix,
  handoffChip,
  handoffEffect,
  handoffWaitingLine,
  waitingLine,
} from "@/lib/copy";
import {
  type DecideResponse,
  type DecisionKind,
  type DecisionView,
  type ExecutorName,
  FILL_IN_RE,
  FILL_IN_SPAN_RE,
  type HandoffLinks,
  type Party,
  type QueueView,
  draftBody,
} from "@/lib/types";
import { CalendarDiff } from "./CalendarDiff";
import { DevicePanel } from "./DevicePanel";
import { Icon, type IconName, Mark } from "./Icons";
import { PermissionsPanel } from "./Permissions";
import { TopBar } from "./TopBar";
import { UseOnPhone } from "./UseOnPhone";

// The console: approve / hold / kill, grown from the council prototype. Server state is the
// truth; this component never decides an outcome locally. Offline it shows the last queue the
// service worker saved and disables every action.
//
// Approve is the one human control in front of a real send (ultron P2-4), so it is deliberately
// harder than hold or kill:
//   * no bare-key approve: the shortcut is Shift+A, and only once the card has been on screen for
//     APPROVE_DWELL_MS (the button waits too);
//   * no auto-advance after an approve: the next card opens only when the user picks it;
//   * a message the triage step flagged as instructing an assistant needs a second, button-only
//     confirm;
//   * the full source text is one tap away, and links, amounts and dates in the draft that appear
//     nowhere on the card are highlighted;
//   * addresses render before display names.
// What approving does is worded from the executor actually wired (lib/copy.ts), never the flag.
// A decision from the user's own Gmail or Calendar is a hand-off: Approve opens it in Gmail (and
// the event in Google Calendar) and the user sends it there. Keel never sends, and no string here
// says it did.

// Product nouns from brand/BRAND.md section 4.
const KIND_LABEL: Record<DecisionKind, string> = { reply: "Reply", calendar_move: "Calendar move", nudge: "Nudge" };
/**
 * Approve carries its consequence under the label, for the user's own mail and calendar. For mail it
 * names the path this device hands off to (lib/copy.ts APPROVE_SUB_BY_PATH): on the computer
 * "Opens Gmail. You press send.", on a phone the Gmail app or the mail app. True for each path.
 */
function approveSub(kind: DecisionKind, path: HandoffPath): string {
  return kind === "calendar_move" ? "Opens the event in Google Calendar. You save it." : APPROVE_SUB_BY_PATH[path];
}
const DRAFT_LABEL: Record<DecisionKind, string> = {
  reply: "Drafted reply",
  calendar_move: "Drafted note to attendees",
  nudge: "Drafted follow-up",
};
const SOURCE_LABEL: Record<DecisionKind, string> = {
  reply: "Show the full message",
  calendar_move: "Show the event description Keel read",
  nudge: "Show the full message you sent",
};
const WORDS = ["No", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten", "Eleven", "Twelve"];
/** How long a card must be on screen before it can be approved. */
const APPROVE_DWELL_MS = 1500;

type Outcome = "executed" | "blocked" | "handed_off" | "held" | "killed" | "error";
interface LastAction {
  outcome: Outcome;
  title: string;
  message: string;
  handoff?: HandoffLinks | null;
  /** The approved draft text, for Copy draft on a phone. */
  draft?: string | null;
}

const OUTCOME_ICON: Record<string, IconName> = {
  executed: "check",
  approved: "check",
  blocked: "check",
  handed_off: "check",
  held: "clock",
  killed: "x",
  failed: "x",
};
const OUTCOME_LABEL: Record<string, string> = {
  executed: "Approved",
  approved: "Approved",
  blocked: "Approved",
  handed_off: "In Gmail",
  held: "Held",
  killed: "Killed",
  failed: "Failed",
};

/**
 * What Approve handed over: the user sends from Gmail (or their mail app) and moves the event in
 * Google Calendar. One brass fill: the primary link for this device's path. A phone also gets the
 * other paths (a wrong guess still works) and always gets Copy draft. Every link was built on the
 * server from the thread's headers (lib/send/handoff.ts); this component only chooses among them.
 */
function HandoffActions({ h, path, draft }: { h: HandoffLinks; path: HandoffPath; draft: string | null }) {
  const [copied, setCopied] = useState<"no" | "yes" | "failed">("no");
  const phone = path !== "gmail-web";
  const copyText = h.copyBody ?? (phone ? draft : null);
  const primaryCopy = h.mode === "copy";
  const copy = copyText ? (
    <button
      type="button"
      className={`btn ${primaryCopy ? "btn-approve" : "btn-quiet"}`}
      onClick={async () => {
        try {
          await navigator.clipboard.writeText(copyText);
          setCopied("yes");
        } catch {
          setCopied("failed");
        }
      }}
    >
      {copied === "yes" ? "Draft copied" : copied === "failed" ? "Couldn't copy: select the draft and copy it" : "Copy draft"}
    </button>
  ) : null;
  // The primary mail link for this device. Same tab for app links (the OS hands it to the app);
  // a new tab for Gmail's web compose so Keel stays open behind it.
  const links: Array<{ href: string; label: string; web: boolean }> = [];
  if (h.composeUrl) {
    const app = path === "gmail-app" && h.androidIntentUrl ? { href: h.androidIntentUrl, label: "Open in the Gmail app", web: false } : null;
    const mail = h.mailtoUrl ? { href: h.mailtoUrl, label: "Open in your mail app", web: false } : null;
    const web = { href: h.composeUrl, label: phone ? "Open Gmail in the browser" : "Open in Gmail", web: true };
    if (path === "gmail-app") links.push(...[app, mail, web].filter((x): x is NonNullable<typeof x> => !!x));
    else if (path === "mail-app") links.push(...[mail, web].filter((x): x is NonNullable<typeof x> => !!x));
    else links.push(web);
  }
  return (
    <div className="actions handoff-actions">
      {primaryCopy && copy}
      {links.map((l, i) => (
        <a
          key={l.href}
          className={`btn ${i === 0 && !primaryCopy ? "btn-approve" : "btn-quiet"}`}
          href={l.href}
          {...(l.web ? { target: "_blank", rel: "noopener noreferrer" } : {})}
        >
          {l.label}
        </a>
      ))}
      {h.eventUrl && (
        <a className="btn btn-quiet" href={h.eventUrl} target="_blank" rel="noopener noreferrer">
          Open the event in Google Calendar
        </a>
      )}
      {!primaryCopy && copy}
    </div>
  );
}

// Times on the console are the account's zone in a fixed locale (the server renders the first view,
// the device takes over: both must print the same string, and Keel's copy is en-US).
function fmtTime(iso: string, timeZone: string): string {
  return new Intl.DateTimeFormat("en-US", { hour: "numeric", minute: "2-digit", timeZone }).format(new Date(iso));
}

function fmtDayTime(iso: string, timeZone: string): string {
  return new Intl.DateTimeFormat("en-US", { weekday: "long", hour: "numeric", minute: "2-digit", timeZone }).format(new Date(iso));
}

function fmtShortDayTime(iso: string, timeZone: string): string {
  return new Intl.DateTimeFormat("en-US", { month: "short", day: "numeric", hour: "numeric", minute: "2-digit", timeZone }).format(new Date(iso));
}

/** A decided status as the console's outcome styles name it. */
function outcomeOf(status: string | null | undefined): Outcome {
  switch (status) {
    case "handed_off":
      return "handed_off";
    case "executed":
    case "approved":
      return "executed";
    case "blocked":
      return "blocked";
    case "held":
      return "held";
    case "killed":
      return "killed";
    default:
      return "error";
  }
}

function partyNames(ps: Party[]): string {
  const n = ps.map((p) => p.name ?? p.email);
  if (n.length <= 1) return n[0] ?? "nobody";
  return `${n.slice(0, -1).join(", ")} and ${n[n.length - 1]}`;
}

/** The address first, the sender-chosen display name after it. */
function partyLine(p: Party): string {
  return p.name ? `${p.email} (${p.name})` : p.email;
}

function recipientsOf(d: DecisionView): Party[] {
  return d.draft.kind === "calendar_move" ? d.draft.notify.to : d.draft.to;
}

function subjectOf(d: DecisionView): string {
  return d.draft.kind === "calendar_move" ? d.draft.notify.subject : d.draft.subject;
}

function effectText(d: DecisionView, me: string, executor: ExecutorName, sendEnabled: boolean, tz: string, path: HandoffPath): string {
  // The user's own mail or calendar: a hand-off, whatever executor is wired. Keel never sends it.
  if (d.source !== "fixture") {
    const hasNote = d.draft.kind !== "calendar_move" || (d.draft.notify.to.length > 0 && !!d.draft.notify.body);
    return handoffEffect(d.kind, partyNames(recipientsOf(d)), hasNote, path);
  }
  let what: string;
  if (d.draft.kind === "calendar_move") {
    const { event, notify } = d.draft;
    what = `Moves "${event.title}" from ${fmtTime(event.from.start, tz)} to ${fmtTime(event.to.start, tz)}${
      notify.to.length ? ` and sends this note to ${partyNames(notify.to)}.` : ". No one else is invited, so no note is sent."
    }`;
  } else {
    what = `Sends this from ${me} to ${partyNames(d.draft.to)}.`;
  }
  return `${what} ${effectSuffix(executor, sendEnabled, d.kind)}`;
}

/** Everything on the card the user can already see, apart from the draft itself. */
function visibleTexts(d: DecisionView): string[] {
  const out = [d.title, d.who, d.why, subjectOf(d), ...recipientsOf(d).map(partyLine)];
  if (d.context.excerpt) out.push(d.context.excerpt);
  for (const [k, v] of d.context.facts ?? []) out.push(`${k} ${v}`);
  if (d.context.day) out.push(d.context.day.label, ...d.context.day.blocks.map((b) => b.label));
  return out;
}

interface Highlight {
  start: number;
  end: number;
  cls: "fill-in" | "unseen";
}

/** The draft body, with fill-in blanks and unseen claims marked. Plain text: never HTML. */
function BodyText({ text, flagged }: { text: string; flagged: ReadonlySet<string> }) {
  const marks: Highlight[] = [];
  for (const m of text.matchAll(FILL_IN_SPAN_RE)) marks.push({ start: m.index, end: m.index + m[0].length, cls: "fill-in" });
  for (const c of findClaims(text)) {
    if (flagged.has(c.key) && !marks.some((m) => c.start < m.end && m.start < c.end)) marks.push({ start: c.start, end: c.end, cls: "unseen" });
  }
  marks.sort((a, b) => a.start - b.start);
  const parts: ReactNode[] = [];
  let at = 0;
  for (const m of marks) {
    if (m.start > at) parts.push(<Fragment key={`t${at}`}>{text.slice(at, m.start)}</Fragment>);
    parts.push(
      <mark key={`m${m.start}`} className={m.cls} title={m.cls === "unseen" ? "Not in the part of the message shown on this card" : undefined}>
        {text.slice(m.start, m.end)}
      </mark>,
    );
    at = m.end;
  }
  if (at < text.length) parts.push(<Fragment key={`t${at}`}>{text.slice(at)}</Fragment>);
  return <p className="draft-body">{parts}</p>;
}

async function postJson(url: string, body: unknown, method = "POST"): Promise<Response> {
  return fetch(url, { method, headers: { "content-type": "application/json" }, body: JSON.stringify(body) });
}

export function Console({ initial = null }: { initial?: QueueView | null }) {
  // The first view comes with the page (app/page.tsx), so the queue paints with the HTML.
  const [view, setView] = useState<QueueView | null>(initial);
  const [offline, setOffline] = useState(false);
  // This device's hand-off path. "gmail-web" on the server and on the first client render (they must
  // match), then the device's own answer once mounted.
  const [path, setPath] = useState<HandoffPath>("gmail-web");
  const [loadError, setLoadError] = useState<string | null>(null);
  const [selectedId, setSelectedId] = useState<string | null>(null);
  // After an approve no card is open until the user picks one: approving never moves on by itself.
  const [parked, setParked] = useState(false);
  const [editing, setEditing] = useState(false);
  const [edits, setEdits] = useState<Record<string, string>>({});
  const [busy, setBusy] = useState(false);
  const [last, setLast] = useState<LastAction | null>(null);
  const [ready, setReady] = useState(false);
  const [confirmId, setConfirmId] = useState<string | null>(null);
  const [hint, setHint] = useState<string | null>(null);
  const [shownEpoch, setShownEpoch] = useState(0);
  const stageRef = useRef<HTMLDivElement>(null);
  const hasView = useRef(!!initial);
  // For the loader, which outlives renders: the view on screen, the card that is open, and the
  // decisions this device decided itself (anything else that leaves the queue was decided elsewhere).
  const viewRef = useRef<QueueView | null>(initial);
  const openIdRef = useRef<string | null>(null);
  const decidedHere = useRef(new Set<string>());
  // One load at a time. A load asked for while one runs makes that one run again when it ends, so a
  // caller that awaits load() always sees data fetched after it asked.
  const inflight = useRef<Promise<void> | null>(null);
  const again = useRef(false);
  // A decide in flight: a second tap (or a slow network and an impatient thumb) is a no-op, never a
  // second request. State updates too late for that; a ref doesn't.
  const deciding = useRef(false);
  // The card the page arrived with is part of the first paint: it does not rise in. Every card opened
  // after that settles in as before (the animation lives on .card; .is-static turns it off).
  const staticCardId = useRef<string | null>(initial?.pending[0]?.id ?? null);

  const fetchOnce = useCallback(async () => {
    try {
      const res = await fetch("/api/queue", { cache: "no-store", headers: { accept: "application/json" } });
      if (res.status === 401) {
        await res.text().catch(() => "");
        window.location.reload();
        return;
      }
      if (!res.ok) {
        await res.text().catch(() => "");
        throw new Error(`HTTP ${res.status}`);
      }
      const v = (await res.json()) as QueueView;
      // The card open here left the queue, and not by a tap here: say so, park, never jump ahead.
      const open = openIdRef.current;
      if (open && !v.pending.some((d) => d.id === open) && !decidedHere.current.has(open)) {
        const title = viewRef.current?.pending.find((d) => d.id === open)?.title ?? "A decision";
        const status = v.recent.find((d) => d.id === open)?.status ?? null;
        setLast({ outcome: outcomeOf(status), title, message: decidedElsewhereLine(status ?? "decided") });
        setParked(true);
        setSelectedId(null);
        setEditing(false);
      }
      hasView.current = true;
      viewRef.current = v;
      setView(v);
      setOffline(res.headers.get("x-keel-offline") === "1");
      setLoadError(null);
    } catch {
      setOffline(true);
      if (!hasView.current) {
        setLoadError("You're offline. Keel doesn't keep your queue on this device, so it shows up once the network is back.");
      }
    }
  }, []);

  const load = useCallback((): Promise<void> => {
    if (inflight.current) {
      again.current = true;
      return inflight.current;
    }
    const run = async () => {
      do {
        again.current = false;
        await fetchOnce();
      } while (again.current);
    };
    inflight.current = run().finally(() => {
      inflight.current = null;
    });
    return inflight.current;
  }, [fetchOnce]);

  // The cheap check (GET /api/queue/version: a hash, no mail): reload only when another device or a
  // worker pass changed something. Skipped offline (the "online" event reloads) and while hidden.
  const check = useCallback(async () => {
    if (!navigator.onLine || document.visibilityState !== "visible" || inflight.current) return;
    try {
      const res = await fetch("/api/queue/version", { cache: "no-store", headers: { accept: "application/json" } });
      if (res.status === 401) {
        await res.text().catch(() => "");
        window.location.reload();
        return;
      }
      if (!res.ok) {
        await res.text().catch(() => "");
        return;
      }
      const { version } = (await res.json()) as { version?: string };
      if (version && version !== viewRef.current?.version) await load();
    } catch {
      /* the network dropped mid-check: the "online" event reloads */
    }
  }, [load]);

  // ultron P3-1 (lib/client/poll.ts): the 30 s interval check runs only while someone uses this device,
  // so a tab left visible on a second monitor stops waking Neon after 10 minutes. Created once per mount.
  const activityRef = useRef<ActivityClock | null>(null);
  useEffect(() => {
    setPath(deviceHandoffPath());
    if (!hasView.current) void load();
    const activity = (activityRef.current ??= activityClock(Date.now()));
    // The first input after an idle stretch checks at once instead of waiting for the next tick.
    const onUse = () => {
      if (activity.touch(Date.now())) void check();
    };
    const onVisible = () => {
      if (document.visibilityState === "visible") {
        activity.touch(Date.now());
        // Coming back to the tab restarts the read time: a card left open in the background
        // hasn't been on screen.
        setShownEpoch((e) => e + 1);
        void load();
      }
    };
    // A computer switching windows fires focus, not visibilitychange. Both always check, idle or not.
    const onFocus = () => {
      activity.touch(Date.now());
      void check();
    };
    const onOnline = () => {
      setOffline(false);
      void load();
    };
    const onOffline = () => setOffline(true);
    const timer = window.setInterval(() => {
      if (activity.shouldPoll(Date.now())) void check();
    }, POLL_MS);
    for (const type of ACTIVITY_EVENTS) window.addEventListener(type, onUse, { capture: true, passive: true });
    document.addEventListener("visibilitychange", onVisible);
    window.addEventListener("focus", onFocus);
    window.addEventListener("online", onOnline);
    window.addEventListener("offline", onOffline);
    return () => {
      window.clearInterval(timer);
      for (const type of ACTIVITY_EVENTS) window.removeEventListener(type, onUse, { capture: true });
      document.removeEventListener("visibilitychange", onVisible);
      window.removeEventListener("focus", onFocus);
      window.removeEventListener("online", onOnline);
      window.removeEventListener("offline", onOffline);
    };
  }, [load, check]);

  // Deep link from the "follow-ups waiting" push (/?focus=nudge): open the first pending follow-up
  // once, then drop the parameter so a reload doesn't re-select it.
  const focusDone = useRef(false);
  useEffect(() => {
    if (!view || focusDone.current) return;
    focusDone.current = true;
    const params = new URLSearchParams(window.location.search);
    if (params.get("focus") !== "nudge") return;
    const nudge = view.pending.find((d) => d.kind === "nudge");
    if (nudge) setSelectedId(nudge.id);
    params.delete("focus");
    const qs = params.toString();
    window.history.replaceState(null, "", `${window.location.pathname}${qs ? `?${qs}` : ""}`);
  }, [view]);

  const pending = view?.pending ?? [];
  const current: DecisionView | undefined = parked ? undefined : (pending.find((d) => d.id === selectedId) ?? pending[0]);
  const currentBody = current ? (edits[current.id] ?? draftBody(current.draft)) : "";
  const needsFill = !!current && FILL_IN_RE.test(currentBody);
  const actionsOff = busy || offline || !current;
  const confirming = !!current && confirmId === current.id;
  openIdRef.current = current?.id ?? null;

  // The read timer: approve unlocks APPROVE_DWELL_MS after a card (or a new version of its draft,
  // or the suspicious-message confirm) appears on screen.
  const currentId = current?.id ?? null;
  const currentVersion = current?.draftVersion ?? 0;
  useEffect(() => {
    setReady(false);
    setHint(null);
    if (!currentId) return;
    const t = window.setTimeout(() => setReady(true), APPROVE_DWELL_MS);
    return () => window.clearTimeout(t);
  }, [currentId, currentVersion, confirming, shownEpoch]);

  useEffect(() => {
    setConfirmId(null);
  }, [currentId]);

  const unseen = useMemo(() => (current ? unseenClaims(currentBody, visibleTexts(current)) : []), [current, currentBody]);
  const flagged = useMemo(() => new Set(unseen.map((c) => c.key)), [unseen]);

  const saveEdit = useCallback(async (d: DecisionView, body: string): Promise<{ ok: boolean; draftVersion: number; message?: string }> => {
    const res = await postJson(`/api/decisions/${encodeURIComponent(d.id)}`, { body, draftVersion: d.draftVersion }, "PATCH");
    const r = (await res.json()) as { ok: boolean; draftVersion?: number; message?: string };
    return { ok: r.ok && typeof r.draftVersion === "number", draftVersion: r.draftVersion ?? d.draftVersion, message: r.message };
  }, []);

  const decide = useCallback(
    async (action: "approve" | "hold" | "kill", via: "button" | "key" = "button") => {
      if (!current || busy || offline || deciding.current) return;
      const body = edits[current.id];
      if (action === "approve") {
        if (FILL_IN_RE.test(body ?? draftBody(current.draft))) return;
        if (!ready) {
          if (via === "key") setHint("Read the draft first. Approve is ready a moment after a card opens.");
          return;
        }
        if (current.context.suspicious && !confirming) {
          setConfirmId(current.id);
          return;
        }
        if (current.context.suspicious && via === "key") {
          setHint("This message tried to instruct Keel, so the confirm has to be the button, not a key.");
          return;
        }
      }
      deciding.current = true;
      setBusy(true);
      // Leaving the queue because of this tap is not "decided elsewhere".
      decidedHere.current.add(current.id);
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
        // already_decided: another device or window got there first. Show the result that exists;
        // it carries no hand-off, so nothing opens a second time.
        const outcome: Outcome = r.ok || r.code === "already_decided" ? outcomeOf(r.status) : "error";
        setLast({
          outcome,
          title: current.title,
          message: r.message,
          handoff: r.ok ? (r.handoff ?? null) : null,
          draft: r.ok ? (body ?? draftBody(current.draft)) : null,
        });
        // Refused here and still open: if it leaves the queue later, that was elsewhere.
        if (!r.ok && r.code !== "already_decided") decidedHere.current.delete(current.id);
        if (r.ok && r.status === "handed_off" && r.handoff && r.handoff.mode === "url" && path === "gmail-web") {
          // The computer: best effort while the tap still counts as a user gesture; the buttons below
          // always work. A phone never auto-opens (the gesture is gone after the round trip, and an
          // app link needs the tap): its hand-off buttons wait in the panel.
          const target = current.kind === "calendar_move" ? (r.handoff.eventUrl ?? r.handoff.composeUrl) : r.handoff.composeUrl;
          if (target) window.open(target, "_blank", "noopener,noreferrer");
        }
        setEditing(false);
        setEdits((e) => {
          const n = { ...e };
          delete n[current.id];
          return n;
        });
        // Never auto-advance after an approve: the next card is the user's choice.
        const next = afterDecide(action, r.ok ? "ok" : r.code === "already_decided" ? "already_decided" : "refused", pending, current.id);
        setParked(next.parked);
        setSelectedId(next.selectedId);
        await load();
      } catch {
        // The answer was lost, not necessarily the request. The reload shows what the server has;
        // a retry of a tap that did land gets already_decided, never a second hand-off. Park on
        // the tapped card so this line stays on screen and no other card opens by itself.
        setLast({ outcome: "error", title: current.title, message: "Couldn't reach Keel. Nothing was sent from here. Check the queue, then try again." });
        const next = afterDecide(action, "lost", pending, current.id);
        setParked(next.parked);
        setSelectedId(next.selectedId);
        setEditing(false);
        void load();
      } finally {
        deciding.current = false;
        setBusy(false);
      }
    },
    [current, busy, offline, edits, ready, confirming, pending, saveEdit, load, path],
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

  const openCard = useCallback((id: string) => {
    staticCardId.current = null;
    setSelectedId(id);
    setParked(false);
    setEditing(false);
    // On a phone the list sits under the card: bring the card back up to the top.
    const el = stageRef.current;
    if (el && el.getBoundingClientRect().top < 0) {
      const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
      el.scrollIntoView({ block: "start", behavior: reduce ? "auto" : "smooth" });
    }
  }, []);

  // Shift+A approves; H and K hold and kill; E opens the draft. A bare A only says how. Ignored
  // while typing.
  useEffect(() => {
    function onKey(e: KeyboardEvent) {
      if (!current || e.metaKey || e.ctrlKey || e.altKey || e.repeat) return;
      const t = e.target as HTMLElement | null;
      if (t && (t.tagName === "TEXTAREA" || t.tagName === "INPUT" || t.isContentEditable)) return;
      const k = e.key.toLowerCase();
      if (k === "a") {
        e.preventDefault();
        if (e.shiftKey) void decide("approve", "key");
        else setHint("Approve is Shift+A, so a stray key can't approve anything.");
      } else if (k === "h") {
        e.preventDefault();
        void decide("hold", "key");
      } else if (k === "k") {
        e.preventDefault();
        void decide("kill", "key");
      } else if (k === "e") {
        e.preventDefault();
        void toggleEdit();
      }
    }
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [current, decide, toggleEdit]);

  // The tab strip scrolls when the tabs don't fit (user roles can add more than three). It says so: a
  // fade on whichever edge has more (data-more-left / data-more-right, styled in globals.css), kept
  // current on scroll, resize and when a tab appears or clears. The open card's tab is kept in view.
  const stripEl = useRef<HTMLDivElement | null>(null);
  const stripCleanup = useRef<(() => void) | null>(null);
  const stripRef = useCallback((el: HTMLDivElement | null) => {
    stripCleanup.current?.();
    stripCleanup.current = null;
    stripEl.current = el;
    if (!el) return;
    const update = () => {
      const max = el.scrollWidth - el.clientWidth;
      el.toggleAttribute("data-more-left", el.scrollLeft > 1);
      el.toggleAttribute("data-more-right", el.scrollLeft < max - 1);
    };
    update();
    el.addEventListener("scroll", update, { passive: true });
    const ro = typeof ResizeObserver === "function" ? new ResizeObserver(update) : null;
    ro?.observe(el);
    const mo = typeof MutationObserver === "function" ? new MutationObserver(update) : null;
    mo?.observe(el, { childList: true, subtree: true, characterData: true });
    stripCleanup.current = () => {
      el.removeEventListener("scroll", update);
      ro?.disconnect();
      mo?.disconnect();
    };
  }, []);
  useEffect(() => {
    const el = stripEl.current;
    const tab = el?.querySelector<HTMLElement>(".tab.is-active");
    if (!el || !tab) return;
    const s = el.getBoundingClientRect();
    const t = tab.getBoundingClientRect();
    if (t.left < s.left) el.scrollLeft -= s.left - t.left + 8;
    else if (t.right > s.right) el.scrollLeft += t.right - s.right + 8;
  }, [current?.id]);

  // On a phone the action bar sits low; bring the stage's top back into view.
  useEffect(() => {
    const el = stageRef.current;
    if (!last || !el || el.getBoundingClientRect().top >= 0) return;
    const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    el.scrollIntoView({ block: "start", behavior: reduce ? "auto" : "smooth" });
  }, [last]);

  async function signOut() {
    // Every response body is read before the page navigates away, so no request is cut off mid-answer.
    try {
      const reg = await navigator.serviceWorker?.getRegistration();
      const sub = await reg?.pushManager?.getSubscription();
      if (sub) {
        const r = await postJson("/api/push/subscribe", { endpoint: sub.endpoint }, "DELETE");
        await r.text().catch(() => "");
        await sub.unsubscribe();
      }
    } catch {
      /* push is optional */
    }
    await postJson("/api/auth/signout", {})
      .then((r) => r.text())
      .catch(() => undefined);
    try {
      const keys = await caches.keys();
      await Promise.all(keys.filter((k) => k.startsWith("keel-")).map((k) => caches.delete(k)));
    } catch {
      /* no Cache Storage in this context */
    }
    window.location.replace("/");
  }

  async function runPass() {
    const r = await postJson("/api/dev/run-pass", {});
    await r.text().catch(() => "");
    await load();
  }

  if (!view) {
    // The splash (BRAND.md section 6): waterline at 40%, the keel beneath it, one line at the bottom.
    // The queue fades up from here when it arrives. Offline with nothing loaded, the reason sits under the keel.
    return (
      <div className="app splash">
        <div className="splash-line" aria-hidden="true" />
        <svg className="splash-keel" width="96" height="72" viewBox="0 4 32 24" aria-hidden="true" focusable="false">
          <Splashkeel />
        </svg>
        <p className="splash-msg" role="status">
          {loadError ?? <span className="sr-only">Loading your queue.</span>}
        </p>
        <p className="splash-tag">Reads and drafts. Cannot send.</p>
      </div>
    );
  }

  const n = pending.length;
  const me = view.user.email;
  const real = view.account.kind === "google";
  // Grouped by role on the server (lib/loops.ts). Ids not in the local pending list (decided since the
  // last fetch) drop out, so a tab disappears the moment it is cleared.
  const pendingIds = new Set(pending.map((d) => d.id));
  const tabs = (view.loops ?? [])
    .map((t) => {
      const ids = t.ids.filter((id) => pendingIds.has(id));
      return { ...t, ids, count: ids.length };
    })
    .filter((t) => t.count > 0);
  const heldNext = view.recent
    .filter((d) => d.status === "held" && d.heldUntil)
    .map((d) => d.heldUntil as string)
    .sort()[0];
  const word = WORDS[n] ?? String(n);
  const position = current ? pending.findIndex((d) => d.id === current.id) + 1 : 0;
  const showSource =
    !!current?.fullText && current.fullText !== current.context.excerpt ? current.fullText : null;
  const grantBad = !!view.account.grant && (view.account.grant.canSend || view.account.grant.excess);
  const subLine = current && current.source !== "fixture" ? approveSub(current.kind, path) : null;
  const tz = view.user.timeZone;

  // Proof that Keel looked: when, and how much (the brand's empty state). Only from a finished run.
  const run = view.lastRun;
  const lastRead =
    run && run.finishedAt && run.status === "ok"
      ? `Last read at ${fmtTime(run.finishedAt, tz)}: ${run.itemsSeen} ${run.itemsSeen === 1 ? "message or event" : "messages and events"}, ${
          run.decisionsDrafted === 0 ? "none needed you" : `${run.decisionsDrafted} drafted`
        }.`
      : null;

  // The status line is where the reason for a locked Approve is written: never just a grey button.
  const waitLine = current && !ready && !needsFill && !confirming ? "Approve is ready a moment after a card opens." : null;
  const statusLine = needsFill
    ? "Fill in the highlighted blank before you approve."
    : confirming
      ? "This message tried to instruct Keel. Read the draft and the full message, then press Confirm approve."
      : hint
        ? hint
        : last
          ? `${last.title}: ${last.message}${waitLine ? ` ${waitLine}` : ""}`
          : (waitLine ?? "Hold brings it back tomorrow at 8:00 AM. Kill throws the draft away.");
  const statusClass = needsFill || confirming ? " st-error" : hint ? "" : last ? ` st-${last.outcome}` : "";

  return (
    <div className="app">
      <TopBar>
        {real ? (
          <a className={`perm-badge${grantBad ? " is-bad" : ""}`} href="#permissions">
            <Icon name="mail" size={16} />
            {grantBad ? "More than read-only" : handoffChip().text}
          </a>
        ) : (
          (() => {
            const chip = chipText(view.executor, view.sendEnabled);
            return <span className={`chip${chip.off ? " chip-off" : ""}`}>{chip.text}</span>;
          })()
        )}
        <button type="button" className="ghost-btn" onClick={signOut} aria-label="Sign out">
          <Icon name="out" size={18} />
          <span className="hidden sm:inline">Sign out</span>
        </button>
      </TopBar>
      {/* tide: the queue fading up after the splash. A view that came with the page IS the first
          paint, so it is drawn at once: starting it at opacity 0 held the phone's LCP until hydration. */}
      <main className={initial ? "wrap" : "wrap tide"}>
        <section className="intro" aria-labelledby="headline">
          <div className="push" role="note">
            <span className="push-icon">
              <Mark size={20} />
            </span>
            <span>
              <strong>Keel</strong>
              {view.lastRun ? <span className="push-time">{fmtTime(view.lastRun.finishedAt ?? view.lastRun.startedAt, tz)}</span> : null}
              <span className="push-body">{real ? handoffWaitingLine(n, !!view.lastRun) : waitingLine(view.executor, n, !!view.lastRun)}</span>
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
            ) : (
              "Nothing is waiting on you."
            )}
          </h1>
          <p className="lede">
            {n > 0
              ? real
                ? `Keel read your mail and calendar and drafted the ${n === 1 ? "one" : String(n)} that ${n === 1 ? "needs" : "need"} you. Approve opens a draft in Gmail. You press send.`
                : `Keel read your mail and calendar and drafted the ${n === 1 ? "one" : String(n)} that ${n === 1 ? "needs" : "need"} a yes from you. Approve, hold or kill each one. Nothing goes out until you approve it.`
              : "Keel reads your mail and calendar on a schedule and pushes a count when something needs you."}
          </p>
          {n === 0 && (lastRead || heldNext) && (
            <p className="lede-meta">
              {lastRead}
              {lastRead && heldNext ? " " : ""}
              {heldNext ? `Held decisions come back ${fmtDayTime(heldNext, tz)}.` : ""}
            </p>
          )}
        </section>

        {view.account.connection === "needs_reconsent" && (
          <div className="banner banner-error" role="alert">
            <span>
              <strong>Google ended Keel&apos;s access.</strong> Keel can&apos;t read new mail until you reconnect. Test-mode access lasts 7
              days. Nothing was sent.
            </span>
            <a className="btn btn-quiet" href="/api/auth/google/start">
              Reconnect Google
            </a>
          </div>
        )}

        {view.account.connection === "active" && view.account.reconsentBy && (
          <div className="banner banner-info" role="status">
            <span>
              <strong>Google&apos;s test access ends {fmtDayTime(view.account.reconsentBy, tz)}.</strong> After that Keel can&apos;t read new
              mail until you reconnect. It takes one consent screen.
            </span>
            <a className="btn btn-quiet" href="/api/auth/google/start">
              Reconnect now
            </a>
          </div>
        )}

        {real && view.account.connection === null && (
          <div className="banner banner-info" role="status">
            <span>
              <strong>Google is disconnected.</strong> Keel reads nothing until you connect it again. Your queue and profile are still here.
            </span>
            <a className="btn btn-quiet" href="/connections">
              Open Connections
            </a>
          </div>
        )}

        {view.account.connection === "error" && (
          <div className="banner banner-error" role="alert">
            <span>
              <strong>Keel stopped reading Google.</strong> The connection hit an error that a retry won&apos;t fix. Nothing was sent.
            </span>
            <a className="btn btn-quiet" href="/connections">
              Open Connections
            </a>
          </div>
        )}

        {view.account.skippedMailBefore && (
          <div className="banner banner-info" role="status">
            <span>
              <strong>Keel skipped some older mail.</strong> More had piled up than Keel reads in a pass (50 messages), so it skipped inbox
              mail from before{" "}
              {fmtShortDayTime(view.account.skippedMailBefore, tz)}
              . Check Gmail for anything older that still needs you.
            </span>
          </div>
        )}

        {offline && (
          <div className="banner banner-info" role="status">
            <span>
              <strong>Offline.</strong> Showing the queue as of {fmtTime(view.fetchedAt, tz)}. Approve, hold and kill need a connection.
            </span>
          </div>
        )}
        {view.budget.paused && (
          <div className="banner banner-error" role="status">
            <span>
              <strong>Keel paused drafting.</strong> This month&apos;s model budget (${view.budget.capUsd.toFixed(2)}) is used up, so nothing
              new is drafted until next month or until the budget is raised. Nothing was sent.
            </span>
          </div>
        )}

        <p className="strip-caption" id="strip-caption">
          Still open in your head
        </p>
        <div className="window">
          <div className="tabstrip" role="list" aria-labelledby="strip-caption" ref={stripRef}>
            {tabs.map((t) => {
              const active = !!current && t.ids.includes(current.id);
              const age = t.oldestDays >= 1 ? `${t.oldestDays}d` : null;
              return (
                <div key={t.key} role="listitem">
                  <button
                    type="button"
                    className={`tab${active ? " is-active" : ""}`}
                    aria-current={active ? "true" : undefined}
                    onClick={() => t.ids[0] && openCard(t.ids[0])}
                    aria-label={`${t.label}: ${t.count} open${age ? `, oldest ${t.oldestDays} ${t.oldestDays === 1 ? "day" : "days"}` : ""}`}
                  >
                    <span>{t.label}</span>
                    <span className="tab-count">{t.count}</span>
                    {age && <span className="tab-age">{age}</span>}
                  </button>
                </div>
              );
            })}
            {tabs.length === 0 && <p className="tabs-empty">No loops open</p>}
          </div>
          <div className="panel">
            {n > 0 ? (
              <div className="grid-q">
                {/* The whole queue. On the computer it sits left of the card; on a phone it follows the
                    card (globals.css), so a phone opens any decision the computer can (QA KP-04). */}
                <nav className="queue" aria-labelledby="queue-head">
                  <h2 id="queue-head" className="queue-head">
                    All {n} {n === 1 ? "decision" : "decisions"}
                  </h2>
                  <ol className="queue-list">
                    {pending.map((d) => (
                      <li key={d.id}>
                        <button
                          type="button"
                          className={`q-row${current && d.id === current.id ? " is-current" : ""}`}
                          onClick={() => openCard(d.id)}
                          aria-current={current && d.id === current.id ? "true" : undefined}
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
                  {current ? (
                    <>
                      <article
                        key={current.id}
                        className={`card${current.id === staticCardId.current ? " is-static" : ""}`}
                        aria-labelledby={`title-${current.id}`}
                      >
                        <div className="card-head">
                          <span className="kind">{KIND_LABEL[current.kind]}</span>
                          {current.context.suspicious && <span className="flag">Tries to instruct Keel</span>}
                          <span className="card-count">
                            {position} of {n}
                          </span>
                          {/* Phone: step through the queue with the thumb. Never moves by itself. */}
                          {n > 1 && (
                            <span className="card-step">
                              <button
                                type="button"
                                className="step-btn"
                                aria-label="Previous decision"
                                disabled={position <= 1}
                                onClick={() => position > 1 && openCard(pending[position - 2]!.id)}
                              >
                                <Icon name="prev" size={18} />
                              </button>
                              <button
                                type="button"
                                className="step-btn"
                                aria-label="Next decision"
                                disabled={position >= n}
                                onClick={() => position < n && openCard(pending[position]!.id)}
                              >
                                <Icon name="next" size={18} />
                              </button>
                            </span>
                          )}
                        </div>
                        <h2 id={`title-${current.id}`} className="card-title">
                          {current.title}
                        </h2>
                        <p className="card-who">{current.who}</p>

                        <section className="why">
                          <h3 className="mini">Why it&apos;s here</h3>
                          <p>{current.why}</p>
                          {current.context.suspicious && (
                            <p>
                              This message asks an assistant to act on its own. Keel never does: it only drafted a reply to the sender,
                              and approving it takes a second, deliberate confirm.
                            </p>
                          )}
                        </section>

                        {current.context.excerpt && (
                          <section className="excerpt">
                            <h3 className="mini">{current.kind === "nudge" ? "What you sent" : "What they wrote"}</h3>
                            <p className="excerpt-text">{current.context.excerpt}</p>
                          </section>
                        )}
                        {showSource && (
                          <details className="source">
                            <summary>
                              {SOURCE_LABEL[current.kind]} ({[...showSource].length.toLocaleString("en-US")} characters)
                            </summary>
                            <p className="source-text">{showSource}</p>
                          </details>
                        )}
                        {!showSource && current.sourceUrl && (
                          <p className="source-link">
                            <a className="inline-link" href={current.sourceUrl} target="_blank" rel="noopener noreferrer">
                              <Icon name="link" size={15} />
                              Read the whole message in Gmail
                            </a>
                          </p>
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
                                <dd>{recipientsOf(current).map(partyLine).join(", ")}</dd>
                              </div>
                              <div>
                                <dt>Subject</dt>
                                <dd>{subjectOf(current)}</dd>
                              </div>
                            </dl>
                            {unseen.length > 0 && (
                              <p className="unseen-note" role="note">
                                Not shown anywhere else on this card: {unseen.map((c) => c.text).join(", ")}. Check{" "}
                                {unseen.length === 1 ? "it" : "them"} before you approve.
                              </p>
                            )}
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
                              <BodyText text={currentBody} flagged={flagged} />
                            )}
                          </section>
                        )}

                        <p className="effect">
                          <strong>If you approve:</strong> {effectText(current, me, view.executor, view.sendEnabled, tz, path)}
                        </p>
                      </article>

                      <div className="actionbar">
                        <p className={`status${statusClass}`} aria-live="polite" id="decide-status">
                          {statusLine}
                        </p>
                        {/* Kill, Hold, then Approve on the right where the thumb lands (BRAND.md section 10). */}
                        <div className="actions actions-decide">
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
                          <button
                            type="button"
                            className="btn btn-hold"
                            onClick={() => void decide("hold")}
                            disabled={actionsOff}
                            aria-keyshortcuts="H"
                            aria-label="Hold until tomorrow at 8:00 AM"
                          >
                            <Icon name="clock" size={18} />
                            Hold<kbd aria-hidden="true">H</kbd>
                          </button>
                          <button
                            type="button"
                            className={`btn btn-approve${subLine ? " btn-stack" : ""}`}
                            onClick={() => void decide("approve", "button")}
                            disabled={actionsOff || needsFill || !ready}
                            aria-keyshortcuts={confirming ? undefined : "Shift+A"}
                            aria-describedby="decide-status"
                          >
                            <span className="btn-main">
                              <Icon name="check" size={18} />
                              {confirming ? "Confirm approve" : "Approve"}
                              {!confirming && <kbd aria-hidden="true">Shift A</kbd>}
                            </span>
                            {subLine && <span className="btn-sub">{subLine}</span>}
                          </button>
                        </div>
                      </div>
                    </>
                  ) : (
                    <section className="parked" aria-labelledby="parked-title">
                      <h2 id="parked-title" className="ledger-title">
                        {last ? last.title : "Pick a decision"}
                      </h2>
                      {last && (
                        <p className={`status st-${last.outcome}`} aria-live="polite">
                          {last.message}
                        </p>
                      )}
                      {last?.handoff && <HandoffActions h={last.handoff} path={path} draft={last.draft ?? null} />}
                      <p className="l-what">Keel doesn&apos;t open the next decision by itself. Open it when you&apos;re ready.</p>
                      <div className="actions">
                        <button type="button" className="btn btn-quiet" onClick={() => openCard(pending[0]!.id)}>
                          Open the next decision
                        </button>
                      </div>
                    </section>
                  )}
                </div>
              </div>
            ) : (
              <section className="ledger" aria-labelledby="ledger-title">
                <h2 id="ledger-title" className="ledger-title" tabIndex={-1}>
                  {view.recent.length ? "Recent decisions" : "The queue is empty"}
                </h2>
                {view.recent.length ? (
                  <ol className="ledger-list">
                    {view.recent.map((d) => (
                      <li key={d.id} className={`l-row${d.status === "killed" ? " is-killed" : ""}`}>
                        <span className={`l-badge o-${d.status}`}>
                          <Icon name={OUTCOME_ICON[d.status] ?? "dot"} size={16} />
                          {OUTCOME_LABEL[d.status] ?? d.status}
                        </span>
                        <div>
                          <p className="l-title">{d.title}</p>
                          <p className="l-what">{d.outcome}</p>
                          {d.handoff && <HandoffActions h={d.handoff} path={path} draft={draftBody(d.draft)} />}
                        </div>
                      </li>
                    ))}
                  </ol>
                ) : (
                  <p className="l-what" style={{ marginTop: 12 }}>
                    When Keel drafts a decision it shows up here, and a device with pushes on gets the count.
                  </p>
                )}
                {last && (
                  <div className="ledger-foot" style={{ marginTop: 18 }}>
                    <p className="tally" aria-live="polite">
                      {last.title}: {last.message}
                    </p>
                    {last.handoff && <HandoffActions h={last.handoff} path={path} draft={last.draft ?? null} />}
                  </div>
                )}
              </section>
            )}
          </div>
        </div>

        <DevicePanel devTools={view.devTools} onRunPass={runPass} />
        <UseOnPhone />

        {view.account.grant && (
          <section className="console-perm" aria-label="Permissions" id="permissions">
            <PermissionsPanel grant={view.account.grant} sentByKeel={view.account.sentByKeel} id="console-perm" title="Permissions" />
          </section>
        )}

        <footer className="foot">
          <p>
            {real
              ? `Keel reads ${view.account.googleEmail ?? "your account"} read-only. It can't send. `
              : "Keel v1. The test user's mail and calendar are a fixture of invented people at example.com. "}
            Model spend this month: ${view.budget.spentUsd.toFixed(2)} of ${view.budget.capUsd.toFixed(2)}.
          </p>
          <nav className="foot-links" aria-label="More">
            <a className="inline-link" href="/profile">
              What Keel knows about you
            </a>
            <a className="inline-link" href="/receipt">
              Weekly receipt
            </a>
            <a className="inline-link" href="/privacy">
              Privacy
            </a>
          </nav>
        </footer>
      </main>
    </div>
  );
}

/** The splash keel: the symbol's own waterline (lined up with the full-width line) plus the fin and bulb. */
function Splashkeel() {
  return (
    <>
      <rect {...WATERLINE_RECT} fill="currentColor" />
      <path d={FIN_D} fill="currentColor" />
      <path d={BULB_D} className="mark-bulb" />
    </>
  );
}
