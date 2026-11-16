"use client";

/**
 * Speed-dial console UI.
 *
 * Keyboard-first by design. Every action a caller repeats 30 times an hour is a
 * single keypress, because a mouse trip to a dropdown is ~4 seconds and four
 * seconds times thirty dials is two minutes an hour spent aiming a cursor.
 *
 *   Space / Enter   dial the current lead
 *   1..9            log the outcome and advance
 *   N               skip without logging
 *   S               open/refresh the call script
 *   ?               show the key map
 */
import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { cockpitFetch } from "@/lib/cockpitFetch";
import { DISPOSITIONS, GK_OUTCOMES, sessionRates, type CallTarget } from "@/lib/dialer";
import { OPEN_COLOR } from "@/lib/openToday.mjs";
import { windowFor } from "@/lib/market.mjs";
import { CONF_STYLE, confHint, shortFacts, longFacts } from "@/lib/dialFacts";
import { useScripts } from "./useScript";
import { HourCoach, useDialStats } from "./HourCoach";
import { useDialPulse, type WindowState } from "./useDialPulse";


export function DialConsole() {
  const [queue, setQueue] = useState<CallTarget[]>([]);
  const [cursor, setCursor] = useState(0);
  const [seedWin, setSeedWin] = useState<WindowState | null>(null);
  const [totalEligible, setTotalEligible] = useState(0);
  const [loading, setLoading] = useState(true);
  const [err, setErr] = useState("");
  const [note, setNote] = useState("");
  const [busy, setBusy] = useState(false);
  const [showKeys, setShowKeys] = useState(false);
  // The gatekeeper second axis is open, waiting on one keystroke.
  const [pendingGk, setPendingGk] = useState(false);
  // "dm" = DM-first (Kenneth 11-16): open right now, highest chance of reaching the decision-maker.
  const [filter, setFilter] = useState<"" | "fresh" | "callbacks" | "dm">("");
  const stats = useDialStats();
  const [best, setBest] = useState<{ dials: number; meetings: number }>({ dials: 0, meetings: 0 });

  // Two different questions, both worth answering, previously conflated:
  //   `stat`  — this SITTING, in this tab. Drives dials/hour, which only means
  //             something against elapsed time at the desk.
  //   `today` — the whole DAY, counted from the log, identical on every device.
  // The old header showed only the first and labelled it "live dials", so the
  // phone and the desk disagreed about the same day's work.
  const [stat, setStat] = useState({ dials: 0, connects: 0, meetings: 0 });
  const startedAt = useRef<number>(Date.now());
  const callStartedAt = useRef<number | null>(null);

  // Script cache keyed by lead id. The PREFETCH is the single biggest speed win
  // in this component: generation takes 2-8s, so the next lead's script is
  // fetched while Kenneth is still talking to the current one. Shared with the
  // phone via useScripts so both surfaces open on the same written line.
  const { scripts, fetchScript } = useScripts();

  const current = queue[cursor];
  const upcoming = queue[cursor + 1];
  const noteRef = useRef<HTMLTextAreaElement | null>(null);

  const loadQueue = useCallback(async () => {
    setLoading(true);
    setErr("");
    try {
      const qs = new URLSearchParams({ limit: "60" });
      if (filter === "dm") qs.set("order", "dm");
      else if (filter) qs.set("filter", filter);
      const res = await fetch(`/api/dial/queue?${qs}`, { cache: "no-store" });
      const data = await res.json();
      if (!data.ok) throw new Error(data.error || "queue failed");
      setQueue(data.queue);
      setSeedWin(data.window);
      setTotalEligible(data.totalEligible);
      setCursor(0);
    } catch (e) {
      setErr((e as Error).message);
    } finally {
      setLoading(false);
    }
  }, [filter]);

  useEffect(() => {
    void loadQueue();
  }, [loadQueue]);

  // The shared heartbeat: calling window, per-stage counts, and today's tally on
  // the same 5s clock the phone runs. Also re-ranks the desk queue when the
  // phone logs a call, which the old window-only poll never did.
  const pulse = useDialPulse(loadQueue);
  // The pulse is authoritative for the window once it has ticked — the queue
  // response seeds it so the first paint is never empty.
  const win: WindowState | null = pulse.window ?? seedWin;
  // What gates the DIAL is the called party's clock, not ET (lib/market.mjs): a CA lead at
  // 9 AM ET is a 6 AM call. Recomputed every render; the 5 s pulse keeps it fresh.
  const curLW = current?.zones?.length ? windowFor(current.zones) : null;
  const leadWin: WindowState | null = curLW ?? win;
  const today = pulse.today;

  // Personal records. PUTPAD ranks you against other callers; solo, the only
  // honest leaderboard is you against your own best day. Stored per-browser.
  useEffect(() => {
    try {
      const raw = localStorage.getItem("auctus.dial.best");
      if (raw) setBest(JSON.parse(raw));
    } catch {
      /* private window / blocked storage — records are a nicety, not state */
    }
  }, []);
  useEffect(() => {
    if (stat.dials === 0) return;
    const next = {
      dials: Math.max(best.dials, stat.dials),
      meetings: Math.max(best.meetings, stat.meetings),
    };
    if (next.dials !== best.dials || next.meetings !== best.meetings) {
      setBest(next);
      try {
        localStorage.setItem("auctus.dial.best", JSON.stringify(next));
      } catch {
        /* ignore */
      }
    }
  }, [stat, best]);

  // Prefetch the NEXT lead's script as soon as the cursor lands. This is the
  // whole trick: the 2-8s generation happens during the current call.
  useEffect(() => {
    if (upcoming) void fetchScript(upcoming);
  }, [upcoming, fetchScript]);

  // Publish the current lead to /dial/phone. Kenneth calls from his own handset,
  // so the desk never places the call — its job is to have the next number
  // already waiting under his thumb when the last one ends. Fires on every
  // cursor move, including the first, so the phone is in step the moment it is
  // opened. Best-effort: a failed publish costs one manual tap, never the call.
  useEffect(() => {
    if (loading) return;
    void cockpitFetch("/api/dial/session", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        id: current?.id ?? "",
        phone: current?.phone ?? "",
        title: current?.title ?? "",
        cursor,
        source: "desk",
      }),
    }).catch(() => {});
  }, [current, cursor, loading]);

  const dial = useCallback(() => {
    if (!current || !leadWin?.callable) return;
    callStartedAt.current = Date.now();
    // tel: is the universal action — it drives Phone Link, Google Voice, Skype,
    // or any registered softphone. If NO handler is registered the browser does
    // nothing at all, so the number is also copied to the clipboard and shown in
    // large type: the console still works when the caller dials from a handset.
    navigator.clipboard?.writeText(current.phone).catch(() => {});
    window.location.href = `tel:+1${current.phone}`;
  }, [current, leadWin]);

  const advance = useCallback(() => {
    setNote("");
    // Skipping with N while the gatekeeper strip is open must close it, or it
    // would still be armed over the NEXT lead and steal that call's 1-5 keys.
    setPendingGk(false);
    callStartedAt.current = null;
    setCursor((c) => c + 1);
  }, []);

  const logOutcome = useCallback(
    async (dispKey: string, gkOutcome?: string) => {
      if (!current || busy) return;
      const disp = DISPOSITIONS.find((d) => d.key === dispKey);
      if (!disp) return;
      setBusy(true);
      const seconds = callStartedAt.current
        ? (Date.now() - callStartedAt.current) / 1000
        : 0;
      try {
        const res = await cockpitFetch("/api/dial/disposition", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            pipeline: "auctus",
            id: current.id,
            disposition: disp.key,
            gkOutcome,
            note,
            seconds,
          }),
        });
        const data = await res.json();
        if (!data.ok) throw new Error(data.error || "could not log the call");
        setStat((s) => ({
          dials: s.dials + 1,
          connects: s.connects + (disp.connected ? 1 : 0),
          meetings: s.meetings + (disp.key === "meeting" ? 1 : 0),
        }));
        setPendingGk(false);
        advance();
      } catch (e) {
        setErr((e as Error).message);
      } finally {
        setBusy(false);
      }
    },
    [current, note, busy, advance],
  );

  /**
   * Pressing `3` (Gatekeeper) opens the second axis instead of logging straight
   * away: WHAT the gatekeeper did is worth more than the fact one answered.
   *
   * It is one extra keystroke, on ~29% of dials, and it never blocks — any key
   * outside 1-5 (including Esc, or just hitting the next disposition) logs the
   * call as `unknown` and moves on. A prompt that can stall the next dial would
   * cost more calls than the field is worth, so it cannot.
   */
  const askGk = useCallback(() => {
    if (!current || busy) return;
    setPendingGk(true);
  }, [current, busy]);

  // Global hotkeys — suppressed while typing in the note field so a "5" in a
  // note never silently books a meeting.
  useEffect(() => {
    function onKey(e: KeyboardEvent) {
      const el = e.target as HTMLElement | null;
      const typing =
        el && (el.tagName === "TEXTAREA" || el.tagName === "INPUT" || el.isContentEditable);
      if (e.key === "?") {
        setShowKeys((v) => !v);
        return;
      }
      if (typing) return;

      // While the gatekeeper strip is open it owns 1-5 and Escape. Everything
      // else falls through to the normal map, so the strip can never trap him.
      if (pendingGk) {
        if (e.key === "Escape") {
          e.preventDefault();
          void logOutcome("gatekeeper", "unknown");
          return;
        }
        const gk = GK_OUTCOMES.find((g) => g.hotkey === e.key);
        if (gk) {
          e.preventDefault();
          void logOutcome("gatekeeper", gk.key);
          return;
        }
      }

      if (e.key === " " || e.key === "Enter") {
        e.preventDefault();
        dial();
        return;
      }
      if (e.key.toLowerCase() === "n") {
        advance();
        return;
      }
      if (e.key.toLowerCase() === "s") {
        void fetchScript(current);
        return;
      }
      const disp = DISPOSITIONS.find((d) => d.hotkey === e.key);
      if (disp) {
        e.preventDefault();
        if (disp.key === "gatekeeper" && !pendingGk) askGk();
        else void logOutcome(disp.key);
      }
    }
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [dial, advance, logOutcome, fetchScript, current, pendingGk, askGk]);

  // Recomputes on each logged disposition — which is exactly when the rate
  // meaningfully changes. Not on a timer: a dials/hour number that ticks upward
  // while you sit still is noise, not signal.
  const rates = useMemo(
    () => sessionRates({ ...stat, minutes: (Date.now() - startedAt.current) / 60000 }),
    [stat],
  );

  // Connect rate over the DAY, not the tab. Same numerator and denominator the
  // phone reads, so the two screens can never quote different percentages.
  const dayConnect = today && today.dials > 0 ? today.connects / today.dials : 0;

  const script = current ? scripts[current.id] : undefined;

  if (loading) {
    return <div className="p-8 text-slate-400">Building the call queue…</div>;
  }

  return (
    <div className="min-h-screen bg-slate-950 text-slate-100">
      {/* ── status bar ─────────────────────────────────────────────── */}
      <div className="flex flex-wrap items-center gap-4 border-b border-slate-800 px-6 py-3 text-sm">
        <span className="font-semibold tracking-tight">Speed dial</span>
        <span className="text-slate-400">
          {cursor + 1} of {queue.length} loaded · {totalEligible} eligible
        </span>
        <span className="ml-auto flex items-center gap-4 tabular-nums">
          <span className="flex items-baseline gap-1" title="Every call logged today, from any device.">
            <span className="text-2xl font-bold text-emerald-400">{today?.dials ?? 0}</span>
            <span className="text-[10px] uppercase tracking-wide text-slate-500">dials today</span>
          </span>
          <Stat label="this sitting" value={String(stat.dials)} />
          <Stat label="best day" value={String(best.dials)} />
          <Stat label="dials/hr" value={rates.dialsPerHour.toFixed(1)} />
          <Stat label="connect" value={`${Math.round(dayConnect * 100)}%`} />
          <Stat label="meetings" value={String(today?.meetings ?? 0)} />
        </span>
      </div>

      {leadWin && !leadWin.callable && (
        <Banner tone="block">{leadWin.reason} Logging still works.</Banner>
      )}
      {leadWin && leadWin.callable && leadWin.reason && <Banner tone="warn">{leadWin.reason}</Banner>}
      {err && <Banner tone="block">{err}</Banner>}

      <HourCoach hour={win?.hour} stats={stats} />

      <div className="flex flex-wrap gap-2 px-6 py-3">
        {(["", "dm", "fresh", "callbacks"] as const).map((f) => (
          <button
            key={f || "all"}
            onClick={() => setFilter(f)}
            className={`rounded-full border px-3 py-1 text-xs ${
              filter === f
                ? "border-sky-500/50 bg-sky-500/15 text-sky-200"
                : "border-slate-700 text-slate-400 hover:text-slate-200"
            }`}
          >
            {f === "" ? "All" : f === "dm" ? "DM-first · open now" : f === "fresh" ? "Never dialed" : "Callbacks"}
          </button>
        ))}
        <button
          onClick={() => void loadQueue()}
          className="ml-auto rounded-full border border-slate-700 px-3 py-1 text-xs text-slate-400 hover:text-slate-200"
        >
          Rebuild queue
        </button>
      </div>

      {!current ? (
        <div className="px-6 py-16 text-center text-slate-400">
          <p className="text-lg">Queue finished.</p>
          <p className="mt-2 text-sm">
            {stat.dials} dials this session · {rates.dialsPerHour.toFixed(1)}/hr ·{" "}
            {stat.meetings} meetings booked.
          </p>
          <button
            onClick={() => void loadQueue()}
            className="mt-6 rounded-lg bg-sky-600 px-4 py-2 text-sm font-medium hover:bg-sky-500"
          >
            Rebuild the queue
          </button>
        </div>
      ) : (
        <div className="grid gap-6 px-6 pb-24 lg:grid-cols-[minmax(0,1fr)_minmax(0,1fr)]">
          {/* ── the lead ─────────────────────────────────────────── */}
          <section className="rounded-xl border border-slate-800 bg-slate-900/40 p-6">
            <div className="flex items-start justify-between gap-4">
              <div>
                <h1 className="text-2xl font-semibold tracking-tight">{current.title}</h1>
                <p className="mt-1 text-slate-400">{current.subtitle || "—"}</p>
              </div>
              <span className="flex flex-col items-end gap-1">
                {current.focus && curLW && (
                  <span className="rounded-md border border-amber-400/50 bg-amber-400/10 px-2 py-1 text-xs font-semibold text-amber-300">
                    {current.state} · {curLW.local}
                  </span>
                )}
                <span className="rounded-md border border-slate-700 px-2 py-1 text-xs text-slate-400">
                  rank {current.rank}
                </span>
              </span>
            </div>

            <button
              onClick={dial}
              disabled={!leadWin?.callable}
              className="mt-6 w-full rounded-xl bg-emerald-600 py-5 text-3xl font-semibold tabular-nums tracking-wide hover:bg-emerald-500 disabled:cursor-not-allowed disabled:bg-slate-800 disabled:text-slate-500"
            >
              {current.phoneDisplay}
            </button>
            <p className="mt-2 text-center text-xs text-slate-500">
              Space to dial · number copied to clipboard
            </p>

            <div className="mt-4 flex flex-wrap items-center gap-2 text-xs">
              <span
                className={`rounded-md border px-2 py-1 ${
                  CONF_STYLE[current.phoneConfidence] || CONF_STYLE.unverified
                }`}
              >
                {current.phoneConfidence}
              </span>
              <span className="text-slate-500">{confHint(current.phoneConfidence)}</span>
              {current.openToday?.b ? (
                <span
                  className="rounded-md px-2 py-1"
                  style={{
                    color: OPEN_COLOR[current.openToday.s] ?? "#9ca3af",
                    border: `1px ${current.openToday.s === "likely-open" ? "dashed" : "solid"} currentColor`,
                  }}
                >
                  {current.openToday.b}
                </span>
              ) : null}
            </div>

            {/* Facts come from lib/dialFacts so this grid and the phone's can
                never fall out of step. Layout is per-surface; the LIST is not. */}
            <dl className="mt-5 grid grid-cols-2 gap-3 text-sm">
              {shortFacts(current).map((f) => (
                <Field key={f.key} label={f.label} value={f.value} tone={f.tone} />
              ))}
            </dl>

            {longFacts(current).map((f) => (
              <div key={f.key} className="mt-5">
                <p className="text-xs uppercase tracking-wide text-slate-500">{f.label}</p>
                <p className="mt-1 max-h-40 overflow-y-auto whitespace-pre-wrap text-sm leading-relaxed text-slate-300">
                  {f.value}
                </p>
              </div>
            ))}
          </section>

          {/* ── script + outcome ─────────────────────────────────── */}
          <section className="rounded-xl border border-slate-800 bg-slate-900/40 p-6">
            <div className="flex items-center justify-between">
              <p className="text-xs uppercase tracking-wide text-slate-500">Call script</p>
              <button
                onClick={() => void fetchScript(current)}
                className="rounded-md border border-slate-700 px-2 py-1 text-xs text-slate-400 hover:text-slate-200"
              >
                {script?.status === "ready" ? "Regenerate (S)" : "Generate (S)"}
              </button>
            </div>
            <div className="mt-3 h-64 overflow-y-auto rounded-lg bg-slate-950/60 p-4 text-sm leading-relaxed">
              {!script || script.status === "idle" ? (
                <p className="text-slate-500">Press S to generate.</p>
              ) : script.status === "loading" ? (
                <p className="text-slate-500">Writing the script…</p>
              ) : script.status === "error" ? (
                <p className="text-rose-400">{script.message}</p>
              ) : (
                <pre className="whitespace-pre-wrap font-sans">{script.text}</pre>
              )}
            </div>

            <textarea
              ref={noteRef}
              value={note}
              onChange={(e) => setNote(e.target.value)}
              placeholder="What they actually said — this is the most valuable text in the pipeline."
              className="mt-4 h-24 w-full resize-none rounded-lg border border-slate-800 bg-slate-950/60 p-3 text-sm outline-none focus:border-sky-600"
            />

            {/* The gatekeeper second axis. Replaces the disposition grid for one
                keystroke — see GK_OUTCOMES in lib/dialer.ts for why this field is
                worth an extra key on 29% of dials. Never traps: Esc logs unknown. */}
            {pendingGk ? (
              <div className="mt-4 rounded-lg border border-amber-600/40 bg-amber-500/5 p-3">
                <p className="mb-2 text-xs text-amber-300">
                  What did the gatekeeper do?{" "}
                  <span className="text-slate-500">— 55% of your live calls end here</span>
                </p>
                <div className="grid grid-cols-2 gap-2">
                  {GK_OUTCOMES.map((g) => (
                    <button
                      key={g.key}
                      disabled={busy}
                      onClick={() => void logOutcome("gatekeeper", g.key)}
                      className={`rounded-lg border px-2 py-2 text-left text-xs disabled:opacity-40 ${
                        g.won
                          ? "border-emerald-700 hover:border-emerald-500 hover:bg-emerald-600/10"
                          : "border-slate-700 hover:border-amber-600 hover:bg-amber-600/10"
                      }`}
                    >
                      <span className="mr-1 font-mono text-slate-500">{g.hotkey}</span>
                      {g.label}
                    </button>
                  ))}
                  <button
                    disabled={busy}
                    onClick={() => void logOutcome("gatekeeper", "unknown")}
                    className="rounded-lg border border-slate-800 px-2 py-2 text-left text-xs text-slate-500 hover:text-slate-300 disabled:opacity-40"
                  >
                    <span className="mr-1 font-mono">esc</span>
                    skip
                  </button>
                </div>
              </div>
            ) : (
              <div className="mt-4 grid grid-cols-3 gap-2">
                {DISPOSITIONS.map((d) => (
                  <button
                    key={d.key}
                    disabled={busy}
                    onClick={() =>
                      d.key === "gatekeeper" ? askGk() : void logOutcome(d.key)
                    }
                    className="rounded-lg border border-slate-700 px-2 py-2 text-left text-xs hover:border-sky-600 hover:bg-sky-600/10 disabled:opacity-40"
                  >
                    <span className="mr-1 font-mono text-slate-500">{d.hotkey}</span>
                    {d.label}
                  </button>
                ))}
              </div>
            )}
            <button
              onClick={advance}
              className="mt-2 w-full rounded-lg border border-slate-800 py-2 text-xs text-slate-500 hover:text-slate-300"
            >
              Skip without logging (N)
            </button>
          </section>
        </div>
      )}

      {/* ── on-deck ─────────────────────────────────────────────── */}
      {upcoming && (
        <div className="fixed inset-x-0 bottom-0 border-t border-slate-800 bg-slate-950/95 px-6 py-2 text-xs text-slate-500 backdrop-blur">
          On deck: <span className="text-slate-300">{upcoming.title}</span> ·{" "}
          {upcoming.phoneDisplay}
          {scripts[upcoming.id]?.status === "ready" && (
            <span className="ml-2 text-emerald-500">script ready</span>
          )}
          <span className="float-right">? for keys</span>
        </div>
      )}

      {showKeys && (
        <div
          className="fixed inset-0 z-50 flex items-center justify-center bg-black/70 p-6"
          onClick={() => setShowKeys(false)}
        >
          <div className="max-w-md rounded-xl border border-slate-700 bg-slate-900 p-6 text-sm">
            <p className="mb-3 font-semibold">Keys</p>
            <ul className="space-y-1 text-slate-300">
              <li><Key>Space</Key> dial current lead</li>
              <li><Key>1–9</Key> log outcome and advance</li>
              <li><Key>N</Key> skip without logging</li>
              <li><Key>S</Key> generate / regenerate script</li>
              <li><Key>?</Key> toggle this panel</li>
            </ul>
            <p className="mt-4 text-xs text-slate-500">
              Keys are ignored while the note box has focus.
            </p>
          </div>
        </div>
      )}
    </div>
  );
}

function Stat({ label, value }: { label: string; value: string }) {
  return (
    <span className="flex flex-col items-end leading-tight">
      <span className="text-sm font-semibold">{value}</span>
      <span className="text-[10px] uppercase tracking-wide text-slate-500">{label}</span>
    </span>
  );
}

function Field({
  label,
  value,
  tone,
}: {
  label: string;
  value: string;
  tone?: "warn" | "good";
}) {
  return (
    <div>
      <dt className="text-[10px] uppercase tracking-wide text-slate-500">{label}</dt>
      <dd className={tone === "warn" ? "text-amber-300" : tone === "good" ? "text-emerald-300" : "text-slate-200"}>
        {value}
      </dd>
    </div>
  );
}

function Banner({ tone, children }: { tone: "warn" | "block"; children: React.ReactNode }) {
  const cls =
    tone === "block"
      ? "border-rose-500/40 bg-rose-500/10 text-rose-200"
      : "border-amber-500/40 bg-amber-500/10 text-amber-200";
  return <div className={`border-y px-6 py-2 text-sm ${cls}`}>{children}</div>;
}

function Key({ children }: { children: React.ReactNode }) {
  return (
    <kbd className="mr-2 rounded border border-slate-600 bg-slate-800 px-1.5 py-0.5 font-mono text-xs">
      {children}
    </kbd>
  );
}
