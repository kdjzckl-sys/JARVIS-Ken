"use client";

/**
 * The phone half of the speed dialer.
 *
 * Kenneth dials from his own handset — his number, his caller ID, no telephony
 * vendor and no per-minute cost. So this screen does exactly one job: put the
 * next number under his thumb the second the last call ends, take the outcome
 * in one tap, and load the next. Number -> call -> conversation -> repeat.
 *
 * On iOS Safari a `tel:` href is native: tapping it opens the dialer with the
 * number filled in, and the call goes out over his own line. No pairing, no
 * account, nothing to register — which is the whole reason this beats every
 * PC-side transport for his use case.
 *
 * TWO MODES, chosen automatically:
 *   LINKED  — the desk console is driving. This screen mirrors its cursor, so
 *             he reads the script on the big screen and taps CALL on the phone.
 *   SOLO    — no fresh handoff (he walked away from the desk). This screen
 *             drives its own cursor off the same ranked queue.
 * Mode is derived, never a toggle: a setting he has to remember is a setting
 * that will be wrong at the moment it matters.
 *
 * DESIGN CONSTRAINT: every control is thumb-sized and reachable one-handed,
 * because the other hand is holding the phone to his ear. No hotkeys here —
 * that is the desk console's idiom, and it does not survive a touchscreen.
 */
import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { cockpitFetch } from "@/lib/cockpitFetch";
import { DISPOSITIONS, type CallTarget } from "@/lib/dialer";

interface WindowState {
  hour: number;
  minute: number;
  callable: boolean;
  polite: boolean;
  reason: string;
}

interface Handoff {
  id: string;
  phone: string;
  title: string;
  cursor: number;
  source: "desk" | "phone";
  ts: string;
}

const CONF_HINT: Record<string, string> = {
  direct: "Direct line — expect the decision-maker.",
  "main-line": "Main line — plan for a gatekeeper.",
  guessed: "Unconfirmed number — verify who you reached.",
  unverified: "Unverified number.",
};

const CONF_STYLE: Record<string, string> = {
  direct: "bg-emerald-500/15 text-emerald-300 border-emerald-500/30",
  "main-line": "bg-amber-500/15 text-amber-300 border-amber-500/30",
  guessed: "bg-rose-500/15 text-rose-300 border-rose-500/30",
  unverified: "bg-slate-500/15 text-slate-300 border-slate-500/30",
};

export default function PhoneDialer() {
  const [queue, setQueue] = useState<CallTarget[]>([]);
  const [win, setWin] = useState<WindowState | null>(null);
  const [cursor, setCursor] = useState(0);
  const [linked, setLinked] = useState(false);
  const [note, setNote] = useState("");
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState("");
  const [loaded, setLoaded] = useState(false);
  const [stat, setStat] = useState({ dials: 0, connects: 0 });
  const callStartedAt = useRef<number | null>(null);
  // Set when THIS screen moves the cursor. Without it the next poll — which is
  // reading a handoff written a moment before the advance landed — would drag
  // the cursor straight back to the lead just dispositioned.
  const localMoveAt = useRef(0);

  const current = queue[cursor];

  const loadQueue = useCallback(async () => {
    try {
      const res = await fetch("/api/dial/queue?limit=60", { cache: "no-store" });
      const data = await res.json();
      if (!data.ok) throw new Error(data.error || "could not load the queue");
      setQueue(data.queue as CallTarget[]);
      setWin(data.window as WindowState);
    } catch (e) {
      setErr((e as Error).message);
    } finally {
      setLoaded(true);
    }
  }, []);

  useEffect(() => {
    void loadQueue();
  }, [loadQueue]);

  // Follow the desk. 1s is fast enough that the number is waiting before he
  // lifts the phone, and slow enough to be free on a file this small.
  useEffect(() => {
    let alive = true;
    const tick = async () => {
      try {
        const res = await fetch("/api/dial/session", { cache: "no-store" });
        const data = await res.json();
        if (!alive || !data.ok) return;
        const fresh = Boolean(data.fresh);
        const h = data.handoff as Handoff | null;
        setLinked(fresh && h?.source === "desk");
        // Ignore the desk while a local advance is still settling.
        if (fresh && h && h.source === "desk" && Date.now() - localMoveAt.current > 2500) {
          setCursor((c) => (c === h.cursor ? c : h.cursor));
        }
      } catch {
        // a dropped poll just means "keep showing the current lead"
      }
    };
    void tick();
    const t = setInterval(tick, 1000);
    return () => {
      alive = false;
      clearInterval(t);
    };
  }, []);

  // Publish this screen's position when IT is the one driving, so the desk
  // console follows a phone-side advance instead of diverging.
  const publish = useCallback(
    async (idx: number) => {
      const lead = queue[idx];
      try {
        await cockpitFetch("/api/dial/session", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            id: lead?.id ?? "",
            phone: lead?.phone ?? "",
            title: lead?.title ?? "",
            cursor: idx,
            source: "phone",
          }),
        });
      } catch {
        // best-effort: a failed publish costs desk sync, not the call
      }
    },
    [queue],
  );

  const advance = useCallback(() => {
    localMoveAt.current = Date.now();
    setNote("");
    callStartedAt.current = null;
    setCursor((c) => {
      const next = c + 1;
      void publish(next);
      return next;
    });
  }, [publish]);

  const onCall = useCallback(() => {
    callStartedAt.current = Date.now();
  }, []);

  const logOutcome = useCallback(
    async (dispKey: string) => {
      if (!current || busy) return;
      const disp = DISPOSITIONS.find((d) => d.key === dispKey);
      if (!disp) return;
      setBusy(true);
      setErr("");
      const seconds = callStartedAt.current ? (Date.now() - callStartedAt.current) / 1000 : 0;
      try {
        const res = await cockpitFetch("/api/dial/disposition", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            pipeline: "auctus",
            id: current.id,
            disposition: disp.key,
            note,
            seconds,
          }),
        });
        const data = await res.json();
        if (!data.ok) throw new Error(data.error || "could not log the call");
        setStat((s) => ({
          dials: s.dials + 1,
          connects: s.connects + (disp.connected ? 1 : 0),
        }));
        advance();
      } catch (e) {
        setErr((e as Error).message);
      } finally {
        setBusy(false);
      }
    },
    [current, note, busy, advance],
  );

  const remaining = Math.max(0, queue.length - cursor);
  const connectRate = stat.dials ? Math.round((stat.connects / stat.dials) * 100) : 0;

  const hint = useMemo(
    () => (current ? CONF_HINT[current.phoneConfidence] || "" : ""),
    [current],
  );

  if (!loaded) {
    return <div className="p-6 text-slate-400 text-sm">Loading the queue…</div>;
  }

  if (!current) {
    return (
      <div className="p-6 space-y-3">
        <h1 className="text-xl font-semibold text-slate-100">Queue done</h1>
        <p className="text-slate-400 text-sm">
          {queue.length === 0
            ? "No dialable leads right now."
            : `You worked all ${queue.length} leads in this queue.`}
        </p>
        <button
          onClick={() => {
            setCursor(0);
            void loadQueue();
          }}
          className="w-full rounded-xl bg-slate-800 py-4 text-slate-100 font-medium active:bg-slate-700"
        >
          Reload queue
        </button>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-slate-950 text-slate-100 pb-8">
      {/* Status strip — window state is the one thing that can make dialing
          illegal, so it is never more than a glance away. */}
      <div className="sticky top-0 z-10 bg-slate-950/95 backdrop-blur border-b border-slate-800 px-4 py-2">
        <div className="flex items-center justify-between text-[11px]">
          <span className={linked ? "text-emerald-400" : "text-slate-500"}>
            {linked ? "● linked to desk" : "○ solo"}
          </span>
          <span className="text-slate-400">
            {remaining} left · {stat.dials} dialed · {connectRate}%
          </span>
        </div>
        {win && !win.callable && (
          <div className="mt-1 rounded bg-rose-500/15 border border-rose-500/30 px-2 py-1 text-[11px] text-rose-300">
            Outside the calling window — {win.reason}
          </div>
        )}
        {win && win.callable && !win.polite && (
          <div className="mt-1 rounded bg-amber-500/15 border border-amber-500/30 px-2 py-1 text-[11px] text-amber-300">
            {win.reason}
          </div>
        )}
      </div>

      <div className="px-4 pt-4 space-y-4">
        <div>
          <div className="text-[11px] uppercase tracking-wide text-slate-500">
            #{cursor + 1} · rank {current.rank}
          </div>
          <h1 className="text-2xl font-semibold leading-tight">{current.title}</h1>
          {current.subtitle && (
            <p className="text-sm text-slate-400 mt-0.5">{current.subtitle}</p>
          )}
        </div>

        <div className="flex flex-wrap gap-1.5 text-[11px]">
          <span
            className={`rounded border px-2 py-0.5 ${
              CONF_STYLE[current.phoneConfidence] || CONF_STYLE.unverified
            }`}
          >
            {current.phoneConfidence}
          </span>
          <span className="rounded border border-slate-700 bg-slate-800/60 px-2 py-0.5 text-slate-300">
            {current.stage}
          </span>
          {current.attemptsLogged > 0 && (
            <span className="rounded border border-slate-700 bg-slate-800/60 px-2 py-0.5 text-slate-300">
              attempt {current.attemptsLogged + 1}
            </span>
          )}
          {current.phoneSource === "enrichment" && (
            <span className="rounded border border-sky-500/30 bg-sky-500/15 px-2 py-0.5 text-sky-300">
              harvested
            </span>
          )}
        </div>
        {hint && <p className="text-xs text-slate-400">{hint}</p>}

        {/* THE button. Full width, tall, unmissable, and a real <a href="tel:">
            so iOS treats it as a native dial rather than a JS navigation. */}
        <a
          href={win?.callable ? `tel:+1${current.phone}` : undefined}
          onClick={win?.callable ? onCall : (e) => e.preventDefault()}
          aria-disabled={!win?.callable}
          className={`block rounded-2xl py-6 text-center transition ${
            win?.callable
              ? "bg-emerald-600 active:bg-emerald-700"
              : "bg-slate-800 text-slate-500 pointer-events-none"
          }`}
        >
          <div className="text-3xl font-semibold tracking-tight tabular-nums">
            {current.phoneDisplay}
          </div>
          <div className="text-xs mt-1 opacity-80">
            {win?.callable ? "Tap to call from your phone" : "Calling window closed"}
          </div>
        </a>

        {current.nextAction && (
          <div className="rounded-xl border border-slate-800 bg-slate-900/60 p-3">
            <div className="text-[11px] uppercase tracking-wide text-slate-500 mb-1">
              Next action
            </div>
            <p className="text-sm text-slate-200">{current.nextAction}</p>
          </div>
        )}

        {current.notes && (
          <details className="rounded-xl border border-slate-800 bg-slate-900/60 p-3">
            <summary className="text-[11px] uppercase tracking-wide text-slate-500 cursor-pointer">
              Context
            </summary>
            <p className="text-sm text-slate-300 mt-2 whitespace-pre-wrap">{current.notes}</p>
          </details>
        )}

        <textarea
          value={note}
          onChange={(e) => setNote(e.target.value)}
          placeholder="What happened…"
          rows={2}
          className="w-full rounded-xl border border-slate-800 bg-slate-900 px-3 py-2 text-sm text-slate-100 placeholder:text-slate-600"
        />

        {err && (
          <div className="rounded-lg border border-rose-500/30 bg-rose-500/10 px-3 py-2 text-xs text-rose-300">
            {err}
          </div>
        )}

        {/* Outcome grid. Two columns of tall targets — the note above is typed
            with two hands, but the outcome is tapped with one. */}
        <div className="grid grid-cols-2 gap-2">
          {DISPOSITIONS.map((d) => (
            <button
              key={d.key}
              disabled={busy}
              onClick={() => void logOutcome(d.key)}
              className={`rounded-xl py-4 text-sm font-medium border transition disabled:opacity-40 ${
                d.connected
                  ? "border-emerald-500/30 bg-emerald-500/10 text-emerald-200 active:bg-emerald-500/20"
                  : "border-slate-700 bg-slate-800/60 text-slate-200 active:bg-slate-700"
              }`}
            >
              {d.label}
            </button>
          ))}
        </div>

        <button
          disabled={busy}
          onClick={advance}
          className="w-full rounded-xl border border-slate-800 py-3 text-sm text-slate-400 active:bg-slate-900"
        >
          Skip without logging
        </button>

        {/* Save the pipeline into iOS Contacts. Tapping a .vcf in Safari opens
            the "Add All Contacts" sheet. The point is the RETURN leg: once these
            are saved, a callback rings as "Auctus · <firm>" instead of an
            unknown number — and an unknown number gets ignored. */}
        <details className="rounded-xl border border-slate-800 bg-slate-900/40 p-3">
          <summary className="text-xs text-slate-400 cursor-pointer">
            Save these numbers to my phone
          </summary>
          <div className="mt-3 space-y-2">
            <a
              href="/api/dial/vcard?scope=all"
              className="block rounded-lg border border-sky-500/30 bg-sky-500/10 py-3 text-center text-sm text-sky-200 active:bg-sky-500/20"
            >
              All Auctus contacts
            </a>
            <a
              href="/api/dial/vcard?scope=queue"
              className="block rounded-lg border border-slate-700 bg-slate-800/60 py-3 text-center text-sm text-slate-200 active:bg-slate-700"
            >
              Only what&apos;s dialable now
            </a>
            <p className="text-[11px] leading-relaxed text-slate-500">
              Saves as <span className="text-slate-400">Auctus · Firm Name</span> so
              a callback shows who it is, and so all of them stay findable — and
              removable — as one set. Do-not-call and disqualified leads are never
              included.
            </p>
          </div>
        </details>
      </div>
    </div>
  );
}
