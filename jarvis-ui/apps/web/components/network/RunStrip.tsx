"use client";

import { useState } from "react";
import type { NetworkSnapshot } from "@/lib/network";
import { Chevron, Rule } from "./ui";

/**
 * THE RUN STRIP — pinned to the bottom, never scrolled away.
 *
 * "Did the lane actually run today" is ambient state, not a panel. It is also
 * the one fact that invalidates everything above it: a lane that has not run
 * since the 6th is showing Kenneth a stale board. So it lives in the chrome, at
 * glance weight, and expands to the artifact accounting when a number looks
 * wrong.
 *
 * Every count is parsed from files, never taken from an agent's self-report —
 * the 2026-07-29 extro pass claimed 12 drafts against 7 real ones. A lane whose
 * parsed count disagrees with its own run log shows the disagreement in the
 * collapsed strip too, so it cannot hide behind a closed disclosure.
 */
export function RunStrip({ snapshot }: { snapshot: NetworkSnapshot }) {
  const [open, setOpen] = useState(false);
  const { runs, gate, today, career } = snapshot;

  return (
    <div className="shrink-0" style={{ borderTop: "1px solid var(--nw-rule-strong)" }}>
      {open && (
        <div className="rail-scroll max-h-[38vh] overflow-y-auto px-5 py-3">
          <Detail snapshot={snapshot} />
        </div>
      )}

      <button
        type="button"
        onClick={() => setOpen((v) => !v)}
        aria-expanded={open}
        className="flex w-full flex-wrap items-baseline gap-x-6 gap-y-1 px-5 py-2 text-left transition-colors hover:bg-[rgba(233,231,225,0.03)]"
      >
        <span className="nw-label flex items-center gap-1.5">
          run health
          {/* One drawn mark that ROTATES, rather than two different glyphs
              swapping. A swap has no direction; a rotation shows the panel
              opening, which is what the control does. */}
          <span
            className="flex transition-transform duration-150"
            style={{ transform: open ? "rotate(0deg)" : "rotate(-90deg)" }}
          >
            <Chevron dir="down" />
          </span>
        </span>

        <Lane
          name="extro"
          lastDate={runs.extro.lastRun?.date || runs.extro.lastEntryDate || ""}
          today={today}
          alarm={runs.extro.mismatch}
          alarmNote="parsed and reported draft counts disagree"
        />
        <Lane
          name="pirate"
          lastDate={runs.pirate.lastRun?.date || runs.pirate.lastEntryDate || ""}
          today={today}
          alarm={false}
        />
        {/* hunter feeds the board's referral sweep and coverage gaps. A pass it
            missed means both are stale, and stale is indistinguishable from
            "no new doors" unless the date is on screen. */}
        <Lane
          name="hunter"
          lastDate={career.run.lastRun?.date || career.run.lastEntryDate || ""}
          today={today}
          alarm={career.queue.mismatch}
          alarmNote="apply-queue.md's live_items disagrees with its parsed heading count"
        />

        {/* THE DAILY GOAL, IN WORDS.
            This read "people 209/20 · drafts today 4/2 · GATE GREEN", which is
            three ratios and a colour with nothing saying what is being measured
            or what happens if it fails. It is one thing — whether the lane hit
            its floor for the day — so it says that, and when it misses it names
            the shortfall rather than leaving Kenneth to subtract. */}
        <span className="ml-auto flex items-baseline gap-3">
          <span
            className="nw-meta"
            style={{ color: gate.pass ? "var(--nw-ok)" : "var(--nw-flag)" }}
            title={`floor: ${gate.minPeople} people on file, ${gate.minDrafts} drafts written per day`}
          >
            {gate.pass
              ? `daily goal met · ${gate.people} people, ${gate.draftsToday} draft${gate.draftsToday === 1 ? "" : "s"} today`
              : `daily goal short · ${[
                  gate.peopleOk ? "" : `${gate.minPeople - gate.people} more people`,
                  gate.draftsOk ? "" : `${gate.minDrafts - gate.draftsToday} more drafts today`,
                ]
                  .filter(Boolean)
                  .join(" and ")}`}
          </span>
        </span>
      </button>
    </div>
  );
}

function Lane({
  name,
  lastDate,
  today,
  alarm,
  alarmNote,
}: {
  name: string;
  lastDate: string;
  today: string;
  alarm: boolean;
  alarmNote?: string;
}) {
  const ranToday = lastDate === today;
  const color = alarm || !ranToday ? "var(--nw-flag)" : "var(--nw-ok)";
  return (
    <span className="flex items-baseline gap-2" title={alarm ? alarmNote : undefined}>
      <span className="nw-label">{name}</span>
      <span className="nw-meta" style={{ color }}>
        {lastDate ? (ranToday ? "ran today" : `last ${lastDate}`) : "never run"}
      </span>
      {alarm && (
        <span className="nw-label" style={{ color: "var(--nw-flag)" }}>
          count disagrees
        </span>
      )}
    </span>
  );
}

/** The artifact accounting, for when a number in the strip looks wrong. */
function Detail({ snapshot }: { snapshot: NetworkSnapshot }) {
  const { runs, gate, career } = snapshot;
  const e = runs.extro;
  const p = runs.pirate;
  const h = career.run;

  return (
    <div className="grid gap-6 md:grid-cols-2">
      <section>
        <h3 className="nw-label" style={{ color: "var(--nw-ink)" }}>
          extro
        </h3>
        <dl className="mt-1.5 space-y-1">
          <Row k="last structured run" v={e.lastRun ? `${e.lastRun.date} ${e.lastRun.time}` : "none logged"} />
          <Row k="last dated entry" v={e.lastEntryDate || "none"} />
          <Row k="sourced / drafted that pass" v={e.lastRun ? `${e.lastRun.sourced} / ${e.lastRun.drafted}` : "—"} />
          <Row k="draft blocks parsed on disk" v={String(e.parsedDrafts)} />
          <Row k="markers dated today" v={String(e.draftsToday)} />
          {e.mismatch && (
            <Row
              k="disagreement"
              v={`the log reports ${e.reportedDraftCount}, ${e.parsedDrafts} ## Draft blocks exist. The parsed number is authoritative.`}
              flag
            />
          )}
        </dl>
      </section>

      <section>
        <h3 className="nw-label" style={{ color: "var(--nw-ink)" }}>
          pirate
        </h3>
        <dl className="mt-1.5 space-y-1">
          <Row k="last structured run" v={p.lastRun ? `${p.lastRun.date} ${p.lastRun.time}` : "none logged"} />
          <Row k="last dated entry" v={p.lastEntryDate || "none"} />
          <Row k="sourced / drafted that pass" v={p.lastRun ? `${p.lastRun.sourced} / ${p.lastRun.drafted}` : "—"} />
          {/* pirate's drafts live in its run brief, not in alumni/*.md, so there
              is nothing in the CRM to count. Reporting 0-vs-N here would be a
              fabricated discrepancy. */}
          <Row k="draft blocks parsed on disk" v="not countable — pirate drafts live in its brief, not the CRM" />
          <Row k="markers dated today" v={String(p.draftsToday)} />
        </dl>
      </section>

      <section>
        <h3 className="nw-label" style={{ color: "var(--nw-ink)" }}>
          hunter
        </h3>
        <dl className="mt-1.5 space-y-1">
          <Row k="last structured run" v={h.lastRun ? `${h.lastRun.date} ${h.lastRun.time}`.trim() : "none logged"} />
          <Row k="last dated entry" v={h.lastEntryDate || "none"} />
          <Row
            k="sourced / packets that pass"
            v={h.lastRun ? `${h.lastRun.sourced} / ${h.lastRun.packets}` : "—"}
          />
          {/* Not "drafted". hunter writes application PACKETS; extro writes
              outbound drafts. Same column position, different artifact, and
              labelling them alike would make the two lanes look comparable when
              only one of them can be sent. */}
          <Row
            k="submitted"
            v={
              h.lastRun?.submitted === null || h.lastRun === null
                ? "not stated"
                : String(h.lastRun.submitted)
            }
            flag={h.lastRun?.submitted === 0}
          />
          <Row k="roles on the board" v={String(career.roles.length)} />
          <Row
            k="apply queue"
            v={`${career.queue.items.length} parsed / cap ${career.queue.cap}${
              career.queue.reportedLiveItems !== null
                ? ` · file claims ${career.queue.reportedLiveItems}`
                : ""
            }`}
            flag={career.queue.mismatch || career.queue.overCap}
          />
          <Row k="live roles with no door" v={String(career.gaps.length)} />
        </dl>
      </section>

      <section className="md:col-span-2">
        <Rule />
        <p className="nw-body mt-2 max-w-[80ch]">
          The goal gate is <b>{gate.contacts}</b> contact files + <b>{gate.alumni}</b> fully
          populated pipeline rows = <b>{gate.people}</b> people against a floor of{" "}
          {gate.minPeople}, and <b>{gate.draftsToday}</b> draft markers dated today against a floor
          of {gate.minDrafts}. The shipped gate script globs <code>contacts/*.md</code> and so
          counts <code>README.md</code> as a person; this does not, which is why the board can
          legitimately read one lower than the script.
        </p>
      </section>
    </div>
  );
}

function Row({ k, v, flag }: { k: string; v: string; flag?: boolean }) {
  return (
    <div className="grid grid-cols-[190px_minmax(0,1fr)] gap-3">
      <dt className="nw-label pt-[2px]">{k}</dt>
      <dd className="nw-meta" style={{ color: flag ? "var(--nw-flag)" : "var(--nw-ink)" }}>
        {v}
      </dd>
    </div>
  );
}
