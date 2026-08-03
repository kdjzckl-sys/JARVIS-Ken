"use client";

import type { NetworkSnapshot } from "@/lib/network";
import { Chip, Panel } from "./Primitives";

/**
 * PANEL 5 — Run health. Did the lanes actually run, and does the goal gate stand?
 *
 * Everything here is counted from artifacts, never from an agent's self-report —
 * the same discipline `bin/loops/gates/network-outreach.ps1` applies, because a
 * pass that returns prose and leaves no files behind did not happen. The 2026-07-29
 * extro pass claimed "12 draft messages" against 7 real `## Draft` blocks, which
 * is precisely why the parsed number is the one shown and a disagreement is
 * flagged rather than reconciled away.
 */
export function RunHealthPanel({ snapshot }: { snapshot: NetworkSnapshot }) {
  const { runs, gate, today } = snapshot;

  return (
    <Panel title="Run health" rule={`artifact counts, not self-report · ${today}`}>
      <div className="grid gap-3 md:grid-cols-2 xl:grid-cols-3">
        <LaneRun
          name="extro"
          owns="contacts/ — Kenneth's 1:1 layer"
          run={runs.extro}
          parsedLabel={`${runs.extro.parsedDrafts} parsed`}
          mismatch={runs.extro.mismatch}
          today={today}
        />
        <LaneRun
          name="pirate"
          owns="alumni/ — the Hall Street Fund ask"
          run={runs.pirate}
          // pirate's drafts live in its run brief, not in alumni/*.md. There is
          // nothing in the CRM to count, so no count is claimed — reporting
          // "0 parsed vs 4 reported" would invent a discrepancy.
          parsedLabel="not in CRM files"
          mismatch={false}
          today={today}
        />

        <div className="rounded p-3" style={{ background: "var(--bg-raised)" }}>
          <div className="flex items-baseline justify-between">
            <span className="text-[11px] font-medium uppercase tracking-wide2 text-[var(--text)]">
              Goal gate
            </span>
            <Chip tone={gate.pass ? "ok" : "urgent"}>{gate.pass ? "green" : "short"}</Chip>
          </div>
          <div className="mt-2 space-y-1.5">
            <GateRow
              label="verified people"
              value={`${gate.people} / ${gate.minPeople}`}
              detail={`${gate.contacts} contacts + ${gate.alumni} alumni`}
              ok={gate.peopleOk}
            />
            <GateRow
              label="drafts today"
              value={`${gate.draftsToday} / ${gate.minDrafts}`}
              detail="both lanes, dated today"
              ok={gate.draftsOk}
            />
          </div>
          <p className="mt-2 text-[9.5px] leading-snug text-[var(--text-faint)]">
            goals/network-outreach.md. The shipped gate script globs contacts/*.md and so counts
            README.md as a person — it will read one higher than this panel. This count excludes
            the index.
          </p>
        </div>
      </div>
    </Panel>
  );
}

function LaneRun({
  name,
  owns,
  run,
  parsedLabel,
  mismatch,
  today,
}: {
  name: string;
  owns: string;
  run: NetworkSnapshot["runs"]["extro"];
  parsedLabel: string;
  mismatch: boolean;
  today: string;
}) {
  const lastDate = run.lastRun?.date || run.lastEntryDate || "";
  const ranToday = lastDate === today;
  return (
    <div className="rounded p-3" style={{ background: "var(--bg-raised)" }}>
      <div className="flex items-baseline justify-between">
        <span className="text-[11px] font-medium uppercase tracking-wide2 text-[var(--text)]">
          {name}
        </span>
        <Chip tone={ranToday ? "ok" : "urgent"}>{lastDate ? `last ${lastDate}` : "never run"}</Chip>
      </div>
      <div className="mt-0.5 text-[10px] text-[var(--text-faint)]">{owns}</div>
      {/* `sourced N` on a run line is net-new THAT PASS, not the pipeline size —
          pirate's 11:30 pass logged 2 while pipeline.md held 10 rows. Labelled
          per-run so it can't be misread as a total. */}
      <div className="mt-2 grid grid-cols-3 gap-2">
        <Stat label="sourced/run" value={run.lastRun ? String(run.lastRun.sourced) : "—"} />
        <Stat label="drafted/run" value={run.lastRun ? String(run.lastRun.drafted) : "—"} />
        <Stat label="drafts today" value={String(run.draftsToday)} />
      </div>
      <div className="mt-2 flex flex-wrap items-center gap-1.5">
        <Chip tone={mismatch ? "urgent" : "dim"}>{parsedLabel}</Chip>
        {mismatch && (
          <span className="text-[9.5px]" style={{ color: "var(--urgent)" }}>
            parsed count disagrees with the run log — the parsed number is authoritative
          </span>
        )}
      </div>
    </div>
  );
}

function Stat({ label, value }: { label: string; value: string }) {
  return (
    <div>
      <div className="text-[9px] uppercase tracking-wide2 text-[var(--text-faint)]">{label}</div>
      <div className="text-[15px] font-semibold tabular-nums text-[var(--text)]">{value}</div>
    </div>
  );
}

function GateRow({
  label,
  value,
  detail,
  ok,
}: {
  label: string;
  value: string;
  detail: string;
  ok: boolean;
}) {
  return (
    <div className="flex items-baseline justify-between gap-2">
      <div className="min-w-0">
        <div className="text-[10.5px] text-[var(--text-dim)]">{label}</div>
        <div className="truncate text-[9.5px] text-[var(--text-faint)]">{detail}</div>
      </div>
      <span
        className="shrink-0 text-[13px] font-semibold tabular-nums"
        style={{ color: ok ? "var(--ok)" : "var(--urgent)" }}
      >
        {value}
      </span>
    </div>
  );
}
