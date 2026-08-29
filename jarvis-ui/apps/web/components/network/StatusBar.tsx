"use client";

import { useState } from "react";
import type { NetworkSnapshot } from "@/lib/network";
import { Badge, Icon } from "./ds";

/**
 * The system status bar, pinned to the bottom of the shell.
 *
 * "Did the lane actually run today" is ambient state, not a panel — and it is
 * the one fact that invalidates everything above it, because a lane that has
 * not run since the 6th is showing a stale board. So it lives in the chrome at
 * glance weight and expands to the full artifact accounting when a number looks
 * wrong.
 *
 * Every count here is parsed from the files on disk, never taken from an
 * agent's self-report — the 2026-07-29 extro pass claimed 12 drafts against 7
 * real ones. Where a lane's parsed count disagrees with its own run log, the
 * disagreement is shown in the COLLAPSED bar too, so it cannot hide behind a
 * closed disclosure.
 */
export function StatusBar({ snapshot }: { snapshot: NetworkSnapshot }) {
  const [open, setOpen] = useState(false);
  const { runs, gate, today, career } = snapshot;

  const shortfall = [
    gate.peopleOk ? "" : `${gate.minPeople - gate.people} more people`,
    gate.draftsOk ? "" : `${gate.minDrafts - gate.draftsToday} more drafts today`,
  ]
    .filter(Boolean)
    .join(" and ");

  return (
    <>
      {open && (
        <div
          className="nx-scroll shrink-0 overflow-y-auto px-5 py-4"
          style={{ maxHeight: "42vh", background: "var(--nx-surface)", borderTop: "1px solid var(--nx-line-2)" }}
        >
          <Detail snapshot={snapshot} />
        </div>
      )}

      <div className="nx-statusbar">
        <button
          type="button"
          onClick={() => setOpen((v) => !v)}
          aria-expanded={open}
          className="flex items-center gap-1.5 hover:text-[var(--nx-fg)]"
        >
          <span
            className="flex transition-transform duration-150"
            style={{ transform: open ? "rotate(0deg)" : "rotate(-90deg)" }}
          >
            <Icon name="chevron-down" className="!h-3 !w-3" />
          </span>
          System
        </button>

        <Lane name="extro" lastDate={runs.extro.lastRun?.date || runs.extro.lastEntryDate || ""} today={today} alarm={runs.extro.mismatch} alarmNote="parsed and reported draft counts disagree" />
        <Lane name="pirate" lastDate={runs.pirate.lastRun?.date || runs.pirate.lastEntryDate || ""} today={today} alarm={false} />
        {/* hunter feeds the referral sweep and the coverage gaps. A pass it
            missed makes both stale, and stale is indistinguishable from "no new
            doors" unless the date is on screen. */}
        <Lane name="hunter" lastDate={career.run.lastRun?.date || career.run.lastEntryDate || ""} today={today} alarm={career.queue.mismatch} alarmNote="apply-queue.md's live_items disagrees with its parsed heading count" />

        <span className="ml-auto" title={`Floor: ${gate.minPeople} people on file, ${gate.minDrafts} drafts written per day`}>
          {gate.pass ? (
            <Badge tone="ok">
              Daily goal met · {gate.people} people, {gate.draftsToday} draft
              {gate.draftsToday === 1 ? "" : "s"} today
            </Badge>
          ) : (
            <Badge tone="danger">Daily goal short · needs {shortfall}</Badge>
          )}
        </span>
      </div>
    </>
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
  const bad = alarm || !ranToday;
  return (
    <span className="flex items-center gap-1.5" title={alarm ? alarmNote : undefined}>
      <span
        className="h-1.5 w-1.5 rounded-full"
        style={{ background: bad ? "var(--nx-danger)" : "var(--nx-ok)" }}
      />
      <span style={{ color: "var(--nx-fg-2)" }}>{name}</span>
      <span>{lastDate ? (ranToday ? "ran today" : `last ${lastDate}`) : "never run"}</span>
      {alarm && <span style={{ color: "var(--nx-danger)" }}>· count disagrees</span>}
    </span>
  );
}

/** The artifact accounting, for when a number in the bar looks wrong. */
function Detail({ snapshot }: { snapshot: NetworkSnapshot }) {
  const { runs, gate, career } = snapshot;
  const e = runs.extro;
  const p = runs.pirate;
  const h = career.run;

  return (
    <div className="grid gap-x-8 gap-y-5 md:grid-cols-3">
      <Group title="extro">
        <Row k="Last structured run" v={e.lastRun ? `${e.lastRun.date} ${e.lastRun.time}` : "none logged"} />
        <Row k="Last dated entry" v={e.lastEntryDate || "none"} />
        <Row k="Sourced / drafted that pass" v={e.lastRun ? `${e.lastRun.sourced} / ${e.lastRun.drafted}` : "—"} />
        <Row k="Draft blocks on disk" v={String(e.parsedDrafts)} />
        <Row k="Markers dated today" v={String(e.draftsToday)} />
        {e.mismatch && (
          <Row
            k="Disagreement"
            v={`The log reports ${e.reportedDraftCount}, ${e.parsedDrafts} draft blocks exist. The parsed number is authoritative.`}
            flag
          />
        )}
      </Group>

      <Group title="pirate">
        <Row k="Last structured run" v={p.lastRun ? `${p.lastRun.date} ${p.lastRun.time}` : "none logged"} />
        <Row k="Last dated entry" v={p.lastEntryDate || "none"} />
        <Row k="Sourced / drafted that pass" v={p.lastRun ? `${p.lastRun.sourced} / ${p.lastRun.drafted}` : "—"} />
        {/* pirate's drafts live in its run brief, not in alumni/*.md, so there
            is nothing in the CRM to count. Reporting 0-vs-N would be a
            fabricated discrepancy. */}
        <Row k="Draft blocks on disk" v="not countable — pirate drafts live in its brief" />
        <Row k="Markers dated today" v={String(p.draftsToday)} />
      </Group>

      <Group title="hunter">
        <Row k="Last structured run" v={h.lastRun ? `${h.lastRun.date} ${h.lastRun.time}`.trim() : "none logged"} />
        <Row k="Last dated entry" v={h.lastEntryDate || "none"} />
        {/* Not "drafted". hunter writes application PACKETS; extro writes
            outbound drafts. Same column position, different artifact, and
            labelling them alike would make the lanes look comparable when only
            one of them can be sent. */}
        <Row k="Sourced / packets that pass" v={h.lastRun ? `${h.lastRun.sourced} / ${h.lastRun.packets}` : "—"} />
        <Row
          k="Submitted"
          v={h.lastRun?.submitted === null || h.lastRun === null ? "not stated" : String(h.lastRun.submitted)}
          flag={h.lastRun?.submitted === 0}
        />
        <Row k="Roles on the board" v={String(career.roles.length)} />
        <Row
          k="Apply queue"
          v={`${career.queue.items.length} parsed / cap ${career.queue.cap}${
            career.queue.reportedLiveItems !== null ? ` · file claims ${career.queue.reportedLiveItems}` : ""
          }`}
          flag={career.queue.mismatch || career.queue.overCap}
        />
        <Row k="Live roles with no door" v={String(career.gaps.length)} />
      </Group>

      <p className="nx-body md:col-span-3" style={{ maxWidth: "82ch" }}>
        The daily goal is <b style={{ color: "var(--nx-fg)" }}>{gate.contacts}</b> contact files +{" "}
        <b style={{ color: "var(--nx-fg)" }}>{gate.alumni}</b> fully populated pipeline rows ={" "}
        <b style={{ color: "var(--nx-fg)" }}>{gate.people}</b> people against a floor of {gate.minPeople}, and{" "}
        <b style={{ color: "var(--nx-fg)" }}>{gate.draftsToday}</b> draft markers dated today against a floor of{" "}
        {gate.minDrafts}. The shipped gate script globs <code>contacts/*.md</code> and so counts{" "}
        <code>README.md</code> as a person; this does not, which is why the board can legitimately read
        one lower than the script.
      </p>
    </div>
  );
}

function Group({ title, children }: { title: string; children: React.ReactNode }) {
  return (
    <section>
      <h3 className="nx-label" style={{ color: "var(--nx-fg-2)" }}>
        {title}
      </h3>
      <dl className="mt-2 space-y-1.5">{children}</dl>
    </section>
  );
}

function Row({ k, v, flag }: { k: string; v: string; flag?: boolean }) {
  return (
    <div className="grid grid-cols-[minmax(0,1fr)_minmax(0,1.1fr)] gap-3">
      <dt className="nx-meta">{k}</dt>
      <dd className="nx-meta" style={{ color: flag ? "var(--nx-danger)" : "var(--nx-fg)" }}>
        {v}
      </dd>
    </div>
  );
}
