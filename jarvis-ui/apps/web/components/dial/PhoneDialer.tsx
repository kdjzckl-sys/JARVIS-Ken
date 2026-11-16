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
import { GK_OUTCOMES, DISPOSITIONS, type CallTarget } from "@/lib/dialer";
import { OPEN_COLOR } from "@/lib/openToday.mjs";
import { windowFor } from "@/lib/market.mjs";
import { CONF_STYLE, confHint, shortFacts, longFacts } from "@/lib/dialFacts";
import { useScripts } from "./useScript";
import { HourCoach, useDialStats } from "./HourCoach";
import { useDialPulse, type StageCount, type WindowState } from "./useDialPulse";
import { viewCounts } from "@/lib/dialCounts.mjs";
import { fmtMoney } from "@/lib/pipelineStats.mjs";

interface Handoff {
  id: string;
  cursor: number;
  source: "desk" | "phone";
}

/** The two that dominate a cold session, surfaced as primary actions. */
const PRIMARY = ["no-answer", "voicemail"];
const PAGE = 60;

/**
 * One stage chip. Sized for a thumb (44px is the platform minimum for a touch
 * target and these clear it), not for a mouse.
 */
function StageChip({
  label,
  count,
  total,
  active,
  onTap,
  tone,
}: {
  label: string;
  /** Dialable now — and exactly what tapping opens. */
  count: number;
  /** The board's column count. Shown beside `count`, never instead of it. */
  total?: number;
  active: boolean;
  onTap: () => void;
  tone: "cold" | "warm";
}) {
  const empty = count === 0;
  const base = "shrink-0 snap-start rounded-full border px-3 py-2 text-xs whitespace-nowrap";
  const look = active
    ? tone === "cold"
      ? "border-emerald-400/50 bg-emerald-500/15 text-emerald-200"
      : "border-sky-400/50 bg-sky-500/15 text-sky-200"
    : empty
      ? "border-slate-800 bg-slate-900/40 text-slate-600"
      : "border-slate-700 bg-slate-900 text-slate-300";
  return (
    <button
      type="button"
      onClick={onTap}
      // A zero-count stage is shown but not tappable: opening an empty list is
      // a dead end, and the count is the answer on its own.
      disabled={empty && !active}
      aria-pressed={active}
      className={`${base} ${look}`}
    >
      {label}{" "}
      {/*
        TWO numbers, in the order they answer questions: the pipeline count is
        what the board shows for this column, the ✆ count is how many of those
        can be dialed right now — and the ✆ count is what tapping opens.

        They differ by 334 across the work order, and 302 of that is leads with
        no phone number at all. Showing only the dialable one made the phone
        look like it was under-reporting the pipeline; showing only the board
        one would make the chip lie about what it opens.
      */}
      <span className="tabular-nums opacity-70">{total ?? count}</span>
      {total !== undefined && total !== count && (
        <span className="tabular-nums text-emerald-300/80"> · {count} ✆</span>
      )}
    </button>
  );
}

export default function PhoneDialer() {
  const [queue, setQueue] = useState<CallTarget[]>([]);
  const [seedWin, setSeedWin] = useState<WindowState | null>(null);
  const [seedCold, setSeedCold] = useState(0);
  const [loaded, setLoaded] = useState(false);
  const [err, setErr] = useState("");

  const [query, setQuery] = useState("");
  const [openId, setOpenId] = useState<string | null>(null);
  const [notes, setNotes] = useState<Record<string, string>>({});
  const [done, setDone] = useState<Record<string, string>>({}); // id -> disposition label
  const [busyId, setBusyId] = useState<string | null>(null);
  const [showAllOutcomes, setShowAllOutcomes] = useState(false);
  // Lead id whose gatekeeper second axis is open, or null.
  const [gkFor, setGkFor] = useState<string | null>(null);
  const [visible, setVisible] = useState(PAGE);
  const [deskId, setDeskId] = useState<string | null>(null);
  const [showSettings, setShowSettings] = useState(false);
  // null = the cold work order (sourced + contacted), which stays the default
  // view. A stage key narrows to that stage, reaching past `contacted` too.
  const [stage, setStage] = useState<string | null>(null);
  // Mirrors `stage` for the poll callback. Reading state through a ref keeps the
  // interval out of the dependency array — otherwise every chip tap tears the
  // timer down and rebuilds it, and the poll clock restarts from zero.
  const stageRef = useRef<string | null>(null);
  // DM-first (Kenneth 11-16): the work order re-sorted by how likely each dial reaches the
  // decision-maker, open-now first. A sort on the WORK ORDER, so a stage chip overrides it.
  const [dmFirst, setDmFirst] = useState(false);
  const dmRef = useRef(false);

  // The call script, same generator and same cache the desk uses.
  const { scripts, fetchScript } = useScripts();
  const stats = useDialStats();

  const callStartedAt = useRef<Record<string, number>>({});
  const rowRefs = useRef<Record<string, HTMLLIElement | null>>({});
  const sentinel = useRef<HTMLDivElement | null>(null);

  const load = useCallback(async (forStage: string | null) => {
    try {
      // The whole book, so search covers every lead rather than a first page.
      const q = forStage
        ? `/api/dial/queue?limit=2000&stage=${encodeURIComponent(forStage)}`
        : `/api/dial/queue?limit=2000${dmRef.current ? "&order=dm" : ""}`;
      const res = await fetch(q, { cache: "no-store" });
      const data = await res.json();
      if (!data.ok) throw new Error(data.error || "could not load the queue");
      setQueue(data.queue as CallTarget[]);
      setSeedWin(data.window as WindowState);
      // The queue fetch already knows the cold total. Held so the "Work order"
      // chip has a real number before the first stage poll returns.
      setSeedCold(Number(data.totalEligible ?? 0));
      setErr("");
    } catch (e) {
      setErr((e as Error).message);
    } finally {
      setLoaded(true);
    }
  }, []);

  useEffect(() => {
    stageRef.current = stage;
    dmRef.current = dmFirst;
    void load(stage);
  }, [load, stage, dmFirst]);

  /**
   * The shared heartbeat — see components/dial/useDialPulse.ts. Identical
   * endpoint, interval and payload as the desk console, so the two screens
   * cannot disagree about the calling window, the stage counts, or today's
   * tally. Re-fetches this page's expensive full book only when the underlying
   * stores actually change.
   */
  const pulse = useDialPulse(() => void load(stageRef.current));
  const stageRows: StageCount[] = pulse.stages;
  const win: WindowState | null = pulse.window ?? seedWin;
  const today = pulse.today;
  // The board's own metrics, off the same poll. Named `book` and not `stats`
  // because `stats` here is already the LEARNING layer (connect rate by hour) —
  // two different things that both want the word.
  //
  // These count the whole book; the work-order chip counts what is dialable
  // now. Both are rendered, and both are labelled, because unlabelled they read
  // as the screen contradicting itself.
  const book = pulse.stats;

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

  // Reset the rendered window on stage change too, not just on search. Without
  // this, tapping from a 754-row stage to a 1-row stage keeps the grown window
  // and the next tap back renders 700+ rows at once.
  useEffect(() => setVisible(PAGE), [query, stage]);

  const logOutcome = useCallback(
    async (lead: CallTarget, dispKey: string, gkOutcome?: string) => {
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
            gkOutcome,
            note: notes[lead.id] || "",
            seconds,
          }),
        });
        const data = await res.json();
        if (!data.ok) throw new Error(data.error || "could not log the call");
        setDone((d) => ({ ...d, [lead.id]: disp.label }));
        setOpenId(null);
        setShowAllOutcomes(false);
        setGkFor(null);
      } catch (e) {
        setErr((e as Error).message);
      } finally {
        setBusyId(null);
      }
    },
    [busyId, notes],
  );

  // Every number below describes THE VIEW ON SCREEN — see lib/dialCounts.mjs for
  // the four ways the old inline arithmetic drifted from it.
  const counts = viewCounts({
    queue,
    filtered,
    done,
    query,
    stageRows,
    totalEligible: seedCold,
  });
  const { remaining, loggedInView, coldTotal } = counts;
  const activeStage = stage ? stageRows.find((s) => s.key === stage) : null;

  if (!loaded) return <div className="p-6 text-sm text-slate-400">Loading the pipeline…</div>;

  return (
    <div className="min-h-screen bg-slate-950 text-slate-100">
      <header className="sticky top-0 z-20 border-b border-slate-800 bg-slate-950/95 px-3 py-2 backdrop-blur">
        <div className="mb-2 flex items-center gap-2">
          <div className="min-w-0 flex-1">
            <div className="text-sm font-semibold">Auctus dial</div>
            {/*
              Counted from the log, not from this tab. The old line read
              "{doneCount} logged", which meant "logged by THIS phone since it
              was opened" — so the handset and the desk quoted different numbers
              for the same day, and a reload reset the phone to zero. `today`
              comes from the shared pulse and is the same figure the desk shows.
            */}
            <div className="text-[11px] text-slate-500">
              <span className="font-semibold text-emerald-400">{today?.dials ?? 0}</span> today ·{" "}
              {today?.connects ?? 0} connects · {today?.meetings ?? 0} meetings
            </div>
            <div className="text-[11px] text-slate-500">
              {counts.searching ? (
                <>
                  {counts.shown} of {counts.viewTotal} shown
                </>
              ) : (
                <>
                  {remaining} left
                  {loggedInView > 0 ? ` · ${loggedInView} logged here` : ""}
                </>
              )}
              {activeStage ? ` · ${activeStage.label}` : ""}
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

        {/*
          Stage filter. Horizontally scrollable rather than wrapped, so the bar
          stays one row deep however many stages the pipeline grows — vertical
          space above the fold is what the call list needs.

          A stage with zero rows is rendered and DISABLED, not hidden: "Proposal
          0" is information ("nothing has reached proposal"), whereas a chip that
          silently disappears reads as a broken screen. Counts come straight
          from the same predicate the list renders, so tapping a chip always
          opens exactly the number on it.
        */}
        <div
          className="-mx-3 mt-2 flex snap-x gap-1.5 overflow-x-auto px-3 pb-1"
          style={{ scrollbarWidth: "none" }}
        >
          <StageChip
            label="Work order"
            count={coldTotal}
            total={pulse.coldTotal || undefined}
            active={stage === null}
            onTap={() => setStage(null)}
            tone="cold"
          />
          <button
            type="button"
            onClick={() => {
              setStage(null);
              setDmFirst((v) => !v);
            }}
            aria-pressed={dmFirst && stage === null}
            className={`shrink-0 snap-start rounded-full border px-3 py-2 text-xs whitespace-nowrap ${
              dmFirst && stage === null
                ? "border-emerald-500/50 bg-emerald-500/15 text-emerald-200"
                : "border-slate-700 text-slate-400"
            }`}
          >
            DM-first · open now
          </button>
          {stageRows.map((s) => (
            <StageChip
              key={s.key}
              label={s.label}
              count={s.count}
              total={s.total}
              active={stage === s.key}
              onTap={() => setStage(s.key)}
              tone={s.cold ? "cold" : "warm"}
            />
          ))}
        </div>

        {stage && !stageRows.find((s) => s.key === stage)?.cold && (
          <div className="mt-2 rounded border border-sky-500/30 bg-sky-500/10 px-2 py-1 text-[11px] leading-relaxed text-sky-200">
            {stageRows.find((s) => s.key === stage)?.label} is past the cold list —
            these are people already in conversation. Call them back; don’t open
            cold.
          </div>
        )}

        {win && !win.callable && (
          <div className="mt-2 rounded border border-rose-500/30 bg-rose-500/15 px-2 py-1 text-[11px] text-rose-300">
            {/* `reason` already opens with "Outside the calling window —";
                prefixing it again printed the phrase twice on screen. */}
            {win.reason}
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

        {/*
          THE PIPELINE, not the call list. Same numbers /pipeline shows in its
          KPI strip, computed by the same function (lib/pipelineStats.mjs) and
          delivered on the same poll — so the handset and the board can never
          quote different figures for the same book.

          Explicitly labelled "book" against the "Work order" chip above it.
          `open` counts every live lead including ones with no phone at all;
          the work order counts what can be dialed right now. Printing 1,006
          next to 641 without saying which is which is how a correct screen
          reads as a broken one.
        */}
        {book && (
          <div className="-mx-3 mt-2 flex gap-3 overflow-x-auto border-t border-slate-800/70 px-3 pt-2 text-[11px]">
            <span className="whitespace-nowrap text-slate-500">
              book <span className="font-semibold text-slate-300">{book.open}</span> open
            </span>
            <span className="whitespace-nowrap text-slate-500">
              <span className="font-semibold text-rose-300">{book.hot}</span> hot
            </span>
            <span className="whitespace-nowrap text-slate-500">
              <span className="font-semibold text-amber-300">{book.warm}</span> warm
            </span>
            <span
              className="whitespace-nowrap text-slate-500"
              title="next_touch already in the past — callbacks that are late"
            >
              <span
                className={
                  book.overdue > 0 ? "font-semibold text-rose-300" : "font-semibold text-slate-300"
                }
              >
                {book.overdue}
              </span>{" "}
              overdue
            </span>
            <span className="whitespace-nowrap text-slate-500">
              <span className="font-semibold text-sky-300">{book.dueToday}</span> due today
            </span>
            {book.pipelineAcv > 0 && (
              <span className="whitespace-nowrap text-slate-500">
                {/* $1330k is four glyphs of noise on a 390px screen — and this
                    row is the one that has to fit without scrolling. The board
                    now uses this same formatter, so the two screens can no
                    longer say $1.3M and $1285k about the identical sum. */}
                <span className="font-semibold text-emerald-300">
                  {fmtMoney(book.pipelineAcv)}
                </span>{" "}
                pipeline
              </span>
            )}
          </div>
        )}

        {/* The learning layer, previously desk-only — on the screen actually
            holding the handset. Same component, same caveats. */}
        <div className="mt-1">
          <HourCoach hour={win?.hour} stats={stats} compact />
        </div>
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
              void load(stage);
            }}
            className="mt-3 w-full rounded-lg border border-slate-700 py-2 text-xs text-slate-300 active:bg-slate-800"
          >
            Reload pipeline
          </button>
        </div>
      )}

      {filtered.length === 0 ? (
        <p className="p-6 text-sm text-slate-400">
          {query
            ? `Nothing matches “${query}”${activeStage ? ` in ${activeStage.label}` : ""}.`
            : activeStage
              ? `Nothing at ${activeStage.label} has a dialable number.`
              : "No dialable leads right now."}
        </p>
      ) : (
        <ul className="divide-y divide-slate-900">
          {filtered.slice(0, visible).map((lead, i, shown) => {
            const isDone = Boolean(done[lead.id]);
            const isOpen = openId === lead.id;
            // The called party's clock gates this row's CALL button (lib/market.mjs).
            const rowLW = lead.zones?.length ? windowFor(lead.zones) : null;
            const rowWin = rowLW ?? win;
            const isDesk = deskId === lead.id;
            /*
              Stage heading at each block boundary.

              The queue is grouped by stage (see buildQueue) so this list IS the
              board read column by column. Without the heading it reads as one
              continuous ranking, which is the thing the board never claims:
              Sourced #1 does not outrank Contacted #1, they are separate
              columns. The heading is what makes "same order as the pipeline"
              legible instead of just true.

              Suppressed while searching — search cuts across stages, so a
              heading there would label a block that is not a block.
            */
            // Verified open-today leads lead the list across stages (lib/dialer.ts
            // "OPEN TODAY OUTRANKS THE STAGE GROUPING"), so that block gets its own
            // headings rather than claiming to be the column's order.
            const openBlk = (l: CallTarget) =>
              l.openToday?.s === "open-now" || l.openToday?.s === "opens-later" ? 1 : 0;
            const newBlock =
              !counts.searching &&
              (i === 0 || shown[i - 1].stage !== lead.stage || openBlk(shown[i - 1]) !== openBlk(lead));
            const stageLabel = stageRows.find((r) => r.key === lead.stage)?.label ?? lead.stage;
            const label = openBlk(lead) ? `Open today · ${stageLabel}` : stageLabel;
            return (
              <li
                key={lead.id}
                ref={(el) => {
                  rowRefs.current[lead.id] = el;
                }}
                className={`${isDesk ? "bg-emerald-500/5" : ""} ${isDone ? "opacity-45" : ""}`}
              >
                {newBlock && (
                  <div className="sticky top-0 z-10 border-y border-slate-800 bg-slate-900/95 px-3 py-1 text-[11px] font-semibold uppercase tracking-wide text-slate-400 backdrop-blur">
                    {label}
                    <span className="ml-1.5 font-normal normal-case tracking-normal text-slate-600">
                      {openBlk(lead)
                        ? "· posted hours, ahead of the stage order"
                        : `· same order as the ${stageLabel} column`}
                    </span>
                  </div>
                )}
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
                      {lead.focus && rowLW && (
                        <span className="rounded border border-amber-400/50 px-1 py-px text-[10px] font-semibold text-amber-300">
                          {lead.state} · {rowLW.local}
                        </span>
                      )}
                      <span
                        className={`rounded border px-1 py-px text-[10px] ${
                          CONF_STYLE[lead.phoneConfidence] || CONF_STYLE.unverified
                        }`}
                      >
                        {lead.phoneConfidence}
                      </span>
                      {lead.openToday?.b ? (
                        <span
                          className="truncate rounded px-1 py-px text-[10px]"
                          style={{
                            color: OPEN_COLOR[lead.openToday.s] ?? "#9ca3af",
                            border: `1px ${lead.openToday.s === "likely-open" ? "dashed" : "solid"} currentColor`,
                          }}
                        >
                          {lead.openToday.b}
                        </span>
                      ) : null}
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
                    href={rowWin?.callable ? `tel:+1${lead.phone}` : undefined}
                    onClick={(e) => {
                      if (!rowWin?.callable) {
                        e.preventDefault();
                        return;
                      }
                      callStartedAt.current[lead.id] = Date.now();
                      setOpenId(lead.id);
                    }}
                    aria-label={`Call ${lead.title}`}
                    title={rowWin && !rowWin.callable ? rowWin.reason : undefined}
                    className={`flex w-16 shrink-0 items-center justify-center rounded-xl text-xs font-semibold ${
                      rowWin?.callable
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

                    {/* What the confidence chip on the row actually MEANS. The
                        chip alone is not self-explanatory on the 40th dial, and
                        it changes how the call opens. */}
                    <p className="text-[11px] text-slate-500">
                      {confHint(lead.phoneConfidence)}
                    </p>

                    {/*
                      The full fact set, from lib/dialFacts — the same list the
                      desk console renders. Stage, work rank, band, attempts,
                      last-contacted and the number's provenance were all on the
                      wire already and all dropped by this screen, so the phone
                      answered "who am I calling" with less than the desk did.
                    */}
                    <dl className="grid grid-cols-2 gap-x-3 gap-y-1.5">
                      {shortFacts(lead).map((f) => (
                        <div key={f.key}>
                          <dt className="text-[10px] uppercase tracking-wide text-slate-500">
                            {f.label}
                          </dt>
                          <dd
                            className={`text-xs ${
                              f.tone === "warn"
                                ? "text-amber-300"
                                : f.tone === "good"
                                  ? "text-emerald-300"
                                  : "text-slate-200"
                            }`}
                          >
                            {f.value}
                          </dd>
                        </div>
                      ))}
                    </dl>

                    {longFacts(lead).map((f) => (
                      <details key={f.key}>
                        <summary className="cursor-pointer text-[11px] text-slate-500">
                          {f.label}
                        </summary>
                        <p className="mt-1 whitespace-pre-wrap text-xs text-slate-300">
                          {f.value}
                        </p>
                      </details>
                    ))}

                    {/*
                      The call script. This screen had none — the desk opened
                      with a written line while the handset improvised against
                      the same lead. Generated on demand rather than prefetched
                      for the whole list: the desk knows what the NEXT call is
                      and can prefetch it, a list of 687 has no such next.
                    */}
                    <div className="rounded-lg border border-slate-800 bg-slate-950/60 p-2">
                      <div className="flex items-center justify-between gap-2">
                        <span className="text-[10px] uppercase tracking-wide text-slate-500">
                          Call script
                        </span>
                        <button
                          onClick={() => void fetchScript(lead)}
                          className="rounded border border-slate-700 px-2 py-1 text-[11px] text-slate-300 active:bg-slate-800"
                        >
                          {scripts[lead.id]?.status === "ready" ? "Regenerate" : "Generate"}
                        </button>
                      </div>
                      {(() => {
                        const sc = scripts[lead.id];
                        if (!sc || sc.status === "idle")
                          return (
                            <p className="mt-1 text-[11px] text-slate-600">
                              Tap Generate for the opener.
                            </p>
                          );
                        if (sc.status === "loading")
                          return (
                            <p className="mt-1 text-[11px] text-slate-500">
                              Writing the script…
                            </p>
                          );
                        if (sc.status === "error")
                          return <p className="mt-1 text-[11px] text-rose-400">{sc.message}</p>;
                        return (
                          <pre className="mt-1 max-h-56 overflow-y-auto whitespace-pre-wrap font-sans text-xs leading-relaxed text-slate-200">
                            {sc.text}
                          </pre>
                        );
                      })()}
                    </div>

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

                    {/* The gatekeeper second axis, on the phone. One extra tap on
                        the 29% of calls that hit a screener — and the thing that
                        makes the largest wall in the pipeline measurable. Always
                        skippable; "Not sure" logs unknown. */}
                    {gkFor === lead.id ? (
                      <div className="rounded-xl border border-amber-600/40 bg-amber-500/5 p-2.5">
                        <p className="mb-2 text-xs text-amber-300">What did they do?</p>
                        <div className="grid grid-cols-2 gap-2">
                          {GK_OUTCOMES.map((g) => (
                            <button
                              key={g.key}
                              disabled={busyId === lead.id}
                              onClick={() => void logOutcome(lead, "gatekeeper", g.key)}
                              className={`rounded-xl border py-3 text-sm active:opacity-80 disabled:opacity-40 ${
                                g.won
                                  ? "border-emerald-500/30 bg-emerald-500/10 text-emerald-200"
                                  : "border-slate-700 bg-slate-800/60 text-slate-200"
                              }`}
                            >
                              {g.label}
                            </button>
                          ))}
                          <button
                            disabled={busyId === lead.id}
                            onClick={() => void logOutcome(lead, "gatekeeper", "unknown")}
                            className="rounded-xl border border-slate-800 py-3 text-sm text-slate-400 active:bg-slate-800 disabled:opacity-40"
                          >
                            Not sure
                          </button>
                        </div>
                      </div>
                    ) : showAllOutcomes ? (
                      <div className="grid grid-cols-2 gap-2">
                        {DISPOSITIONS.filter((d) => !PRIMARY.includes(d.key)).map((d) => (
                          <button
                            key={d.key}
                            disabled={busyId === lead.id}
                            onClick={() =>
                              d.key === "gatekeeper"
                                ? setGkFor(lead.id)
                                : void logOutcome(lead, d.key)
                            }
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
