"use client";

/**
 * The phone half of the speed dialer — a scrollable LIST of the Auctus numbers.
 *
 * v1 was a one-at-a-time wizard: one lead on screen, next/skip, no way to see
 * what was coming or to reach a specific firm. That is the wrong shape for the
 * way Kenneth actually works the book — he wants the numbers *there*, in front
 * of him, and to work down them. So this is a list: every dialable lead, search
 * across all of them, tap a row to open it, tap CALL to dial from his own
 * handset, tap an outcome, keep going.
 *
 * He calls from his own number — no telephony vendor, no per-minute cost. On
 * iOS Safari a real `<a href="tel:">` opens the native dialer with the number
 * filled in, so there is nothing to pair and nothing to register.
 *
 * DESIGN NOTES
 * - Logged rows collapse in place rather than disappearing. Removing a row
 *   reflows the list under a thumb that is already moving, and the next tap
 *   lands on the wrong firm.
 * - Outcomes are ranked, not alphabetical: no-answer and voicemail are ~80% of
 *   real outcomes, so they are the two big buttons and the other seven live
 *   behind "More". A nine-button grid treats a 3%-frequency outcome as visually
 *   equal to a 45% one.
 * - Rows render in pages of 60 with an IntersectionObserver sentinel. 687 rows
 *   of live DOM is a visibly janky scroll on a phone.
 * - The desk handoff still works: when the desk console moves, that row is
 *   highlighted and scrolled into view. Two screens, no wizard.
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
  cursor: number;
  source: "desk" | "phone";
}

/** The two that dominate a cold session, surfaced as primary actions. */
const PRIMARY = ["no-answer", "voicemail"];
const PAGE = 60;

const CONF_STYLE: Record<string, string> = {
  direct: "bg-emerald-500/15 text-emerald-300 border-emerald-500/30",
  "main-line": "bg-amber-500/15 text-amber-300 border-amber-500/30",
  guessed: "bg-rose-500/15 text-rose-300 border-rose-500/30",
  unverified: "bg-slate-500/15 text-slate-300 border-slate-500/30",
};

export default function PhoneDialer() {
  const [queue, setQueue] = useState<CallTarget[]>([]);
  const [win, setWin] = useState<WindowState | null>(null);
  const [loaded, setLoaded] = useState(false);
  const [err, setErr] = useState("");

  const [query, setQuery] = useState("");
  const [openId, setOpenId] = useState<string | null>(null);
  const [notes, setNotes] = useState<Record<string, string>>({});
  const [done, setDone] = useState<Record<string, string>>({}); // id -> disposition label
  const [busyId, setBusyId] = useState<string | null>(null);
  const [showAllOutcomes, setShowAllOutcomes] = useState(false);
  const [visible, setVisible] = useState(PAGE);
  const [deskId, setDeskId] = useState<string | null>(null);
  const [showSettings, setShowSettings] = useState(false);

  const callStartedAt = useRef<Record<string, number>>({});
  const rowRefs = useRef<Record<string, HTMLLIElement | null>>({});
  const sentinel = useRef<HTMLDivElement | null>(null);

  const load = useCallback(async () => {
    try {
      // The whole book, so search covers every lead rather than a first page.
      const res = await fetch("/api/dial/queue?limit=2000", { cache: "no-store" });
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
    void load();
  }, [load]);

  // Re-check the calling window every minute so the block engages on its own at
  // 21:00 rather than only on reload.
  useEffect(() => {
    const t = setInterval(() => {
      fetch("/api/dial/queue?limit=1", { cache: "no-store" })
        .then((r) => r.json())
        .then((d) => d.ok && setWin(d.window))
        .catch(() => {});
    }, 60_000);
    return () => clearInterval(t);
  }, []);

  // Follow the desk console: highlight and reveal whatever it is on.
  useEffect(() => {
    let alive = true;
    const tick = async () => {
      try {
        const res = await fetch("/api/dial/session", { cache: "no-store" });
        const data = await res.json();
        if (!alive || !data.ok) return;
        const h = data.handoff as Handoff | null;
        setDeskId(data.fresh && h?.source === "desk" && h.id ? h.id : null);
      } catch {
        /* a dropped poll just leaves the list as it is */
      }
    };
    void tick();
    const t = setInterval(tick, 2000);
    return () => {
      alive = false;
      clearInterval(t);
    };
  }, []);

  useEffect(() => {
    if (!deskId) return;
    rowRefs.current[deskId]?.scrollIntoView({ block: "center", behavior: "smooth" });
  }, [deskId]);

  const filtered = useMemo(() => {
    const q = query.trim().toLowerCase();
    if (!q) return queue;
    const digits = q.replace(/\D/g, "");
    return queue.filter(
      (t) =>
        t.title.toLowerCase().includes(q) ||
        t.subtitle.toLowerCase().includes(q) ||
        (digits.length >= 3 && t.phone.includes(digits)),
    );
  }, [queue, query]);

  // Grow the rendered window when the sentinel scrolls into view.
  useEffect(() => {
    const el = sentinel.current;
    if (!el) return;
    const io = new IntersectionObserver((entries) => {
      if (entries.some((e) => e.isIntersecting)) {
        setVisible((v) => (v >= filtered.length ? v : v + PAGE));
      }
    });
    io.observe(el);
    return () => io.disconnect();
  }, [filtered.length]);

  useEffect(() => setVisible(PAGE), [query]);

  const logOutcome = useCallback(
    async (lead: CallTarget, dispKey: string) => {
      const disp = DISPOSITIONS.find((d) => d.key === dispKey);
      if (!disp || busyId) return;
      setBusyId(lead.id);
      setErr("");
      const started = callStartedAt.current[lead.id];
      const seconds = started ? (Date.now() - started) / 1000 : 0;
      try {
        const res = await cockpitFetch("/api/dial/disposition", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            pipeline: "auctus",
            id: lead.id,
            disposition: disp.key,
            note: notes[lead.id] || "",
            seconds,
          }),
        });
        const data = await res.json();
        if (!data.ok) throw new Error(data.error || "could not log the call");
        setDone((d) => ({ ...d, [lead.id]: disp.label }));
        setOpenId(null);
        setShowAllOutcomes(false);
      } catch (e) {
        setErr((e as Error).message);
      } finally {
        setBusyId(null);
      }
    },
    [busyId, notes],
  );

  const doneCount = Object.keys(done).length;
  const remaining = queue.length - doneCount;

  if (!loaded) return <div className="p-6 text-sm text-slate-400">Loading the pipeline…</div>;

  return (
    <div className="min-h-screen bg-slate-950 text-slate-100">
      <header className="sticky top-0 z-20 border-b border-slate-800 bg-slate-950/95 px-3 py-2 backdrop-blur">
        <div className="mb-2 flex items-center gap-2">
          <div className="min-w-0 flex-1">
            <div className="text-sm font-semibold">Auctus dial</div>
            <div className="text-[11px] text-slate-500">
              {remaining} left · {doneCount} logged
              {deskId ? " · linked to desk" : ""}
            </div>
          </div>
          <button
            onClick={() => setShowSettings((v) => !v)}
            aria-label="Options"
            className="rounded-lg border border-slate-700 px-3 py-2 text-xs text-slate-300 active:bg-slate-800"
          >
            •••
          </button>
        </div>

        <input
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          placeholder="Search firm, contact, or number"
          inputMode="search"
          // 16px min or iOS zooms the whole page on focus and never zooms back.
          className="w-full rounded-lg border border-slate-800 bg-slate-900 px-3 py-2 text-[16px] text-slate-100 placeholder:text-slate-600"
        />

        {win && !win.callable && (
          <div className="mt-2 rounded border border-rose-500/30 bg-rose-500/15 px-2 py-1 text-[11px] text-rose-300">
            Outside the calling window — {win.reason}
          </div>
        )}
        {win?.callable && !win.polite && (
          <div className="mt-2 rounded border border-amber-500/30 bg-amber-500/15 px-2 py-1 text-[11px] text-amber-300">
            {win.reason}
          </div>
        )}
        {err && (
          <div className="mt-2 rounded border border-rose-500/30 bg-rose-500/10 px-2 py-1 text-[11px] text-rose-300">
            {err}
          </div>
        )}
      </header>

      {showSettings && (
        <div className="border-b border-slate-800 bg-slate-900/60 px-3 py-3">
          <div className="mb-2 text-[11px] uppercase tracking-wide text-slate-500">
            Save to iPhone Contacts
          </div>
          <div className="grid grid-cols-2 gap-2">
            <a
              href="/api/dial/vcard?scope=all"
              className="rounded-lg border border-sky-500/30 bg-sky-500/10 py-3 text-center text-xs text-sky-200"
            >
              All contacts
            </a>
            <a
              href="/api/dial/vcard?scope=queue"
              className="rounded-lg border border-slate-700 bg-slate-800/60 py-3 text-center text-xs text-slate-200"
            >
              Dialable only
            </a>
          </div>
          <p className="mt-2 text-[11px] leading-relaxed text-slate-500">
            Saves as “Auctus · Firm” so callbacks show a name. Do-not-call and
            disqualified leads are never included.
          </p>
          <button
            onClick={() => {
              setDone({});
              void load();
            }}
            className="mt-3 w-full rounded-lg border border-slate-700 py-2 text-xs text-slate-300 active:bg-slate-800"
          >
            Reload pipeline
          </button>
        </div>
      )}

      {filtered.length === 0 ? (
        <p className="p-6 text-sm text-slate-400">
          {queue.length === 0 ? "No dialable leads right now." : `Nothing matches “${query}”.`}
        </p>
      ) : (
        <ul className="divide-y divide-slate-900">
          {filtered.slice(0, visible).map((lead) => {
            const isDone = Boolean(done[lead.id]);
            const isOpen = openId === lead.id;
            const isDesk = deskId === lead.id;
            return (
              <li
                key={lead.id}
                ref={(el) => {
                  rowRefs.current[lead.id] = el;
                }}
                className={`${isDesk ? "bg-emerald-500/5" : ""} ${isDone ? "opacity-45" : ""}`}
              >
                <div className="flex items-stretch gap-2 px-3 py-2">
                  <button
                    onClick={() => {
                      setOpenId(isOpen ? null : lead.id);
                      setShowAllOutcomes(false);
                    }}
                    className="min-w-0 flex-1 text-left"
                  >
                    <div className="truncate text-sm font-medium">{lead.title}</div>
                    <div className="mt-0.5 flex items-center gap-1.5">
                      <span className="font-mono text-xs tabular-nums text-slate-300">
                        {lead.phoneDisplay}
                      </span>
                      <span
                        className={`rounded border px-1 py-px text-[10px] ${
                          CONF_STYLE[lead.phoneConfidence] || CONF_STYLE.unverified
                        }`}
                      >
                        {lead.phoneConfidence}
                      </span>
                      {lead.attemptsLogged > 0 && (
                        <span className="text-[10px] text-slate-500">
                          {lead.attemptsLogged + 1}
                          {"×"}
                        </span>
                      )}
                    </div>
                    {isDone && (
                      <div className="mt-0.5 text-[11px] text-emerald-400">
                        ✓ {done[lead.id]}
                      </div>
                    )}
                  </button>

                  <a
                    href={win?.callable ? `tel:+1${lead.phone}` : undefined}
                    onClick={(e) => {
                      if (!win?.callable) {
                        e.preventDefault();
                        return;
                      }
                      callStartedAt.current[lead.id] = Date.now();
                      setOpenId(lead.id);
                    }}
                    aria-label={`Call ${lead.title}`}
                    className={`flex w-16 shrink-0 items-center justify-center rounded-xl text-xs font-semibold ${
                      win?.callable
                        ? "bg-emerald-600 text-white active:bg-emerald-700"
                        : "bg-slate-800 text-slate-600"
                    }`}
                  >
                    CALL
                  </a>
                </div>

                {isOpen && (
                  <div className="space-y-2 border-t border-slate-900 bg-slate-900/40 px-3 py-3">
                    {lead.subtitle && (
                      <p className="text-xs text-slate-300">{lead.subtitle}</p>
                    )}
                    {lead.nextAction && (
                      <p className="text-xs text-slate-400">
                        <span className="text-slate-500">Next:</span> {lead.nextAction}
                      </p>
                    )}
                    {lead.notes && (
                      <details>
                        <summary className="cursor-pointer text-[11px] text-slate-500">
                          Context
                        </summary>
                        <p className="mt-1 whitespace-pre-wrap text-xs text-slate-300">
                          {lead.notes}
                        </p>
                      </details>
                    )}

                    <textarea
                      value={notes[lead.id] || ""}
                      onChange={(e) =>
                        setNotes((n) => ({ ...n, [lead.id]: e.target.value }))
                      }
                      placeholder="What happened…"
                      rows={2}
                      className="w-full rounded-lg border border-slate-800 bg-slate-900 px-2 py-2 text-[16px] text-slate-100 placeholder:text-slate-600"
                    />

                    <div className="grid grid-cols-2 gap-2">
                      {DISPOSITIONS.filter((d) => PRIMARY.includes(d.key)).map((d) => (
                        <button
                          key={d.key}
                          disabled={busyId === lead.id}
                          onClick={() => void logOutcome(lead, d.key)}
                          className="rounded-xl border border-slate-700 bg-slate-800/70 py-3 text-sm text-slate-100 active:bg-slate-700 disabled:opacity-40"
                        >
                          {d.label}
                        </button>
                      ))}
                    </div>

                    {showAllOutcomes ? (
                      <div className="grid grid-cols-2 gap-2">
                        {DISPOSITIONS.filter((d) => !PRIMARY.includes(d.key)).map((d) => (
                          <button
                            key={d.key}
                            disabled={busyId === lead.id}
                            onClick={() => void logOutcome(lead, d.key)}
                            className={`rounded-xl border py-3 text-sm active:opacity-80 disabled:opacity-40 ${
                              d.connected
                                ? "border-emerald-500/30 bg-emerald-500/10 text-emerald-200"
                                : "border-slate-700 bg-slate-800/60 text-slate-200"
                            }`}
                          >
                            {d.label}
                          </button>
                        ))}
                      </div>
                    ) : (
                      <button
                        onClick={() => setShowAllOutcomes(true)}
                        className="w-full rounded-xl border border-slate-800 py-2.5 text-xs text-slate-400 active:bg-slate-800"
                      >
                        More outcomes
                      </button>
                    )}
                  </div>
                )}
              </li>
            );
          })}
        </ul>
      )}

      <div ref={sentinel} className="h-16" />
      {visible < filtered.length && (
        <p className="pb-8 text-center text-[11px] text-slate-600">
          {filtered.length - visible} more…
        </p>
      )}
    </div>
  );
}
