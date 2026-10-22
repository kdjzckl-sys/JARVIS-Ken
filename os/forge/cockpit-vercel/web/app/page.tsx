// The board. Gate 2: requireSession() runs before any state is loaded, whatever
// middleware did. Rendered per request (force-dynamic): ages are computed from
// the data's own timestamps, and the client recomputes them every 30 s.

import AutoRefresh from "@/components/AutoRefresh";
import Lanes, { type LaneRow } from "@/components/Lanes";
import StateField from "@/components/StateField";
import {
  BusyBar, Head, KpiLine, LoopsLine, MarketsStrip, NoSource, OsRow, OsSheet, SendLanes, Stale, WaitingRow, WaitingSheet,
} from "@/components/board";
import { requireSession } from "@/lib/auth";
import { ERROR_LABEL, OS_LABEL, OS_ORDER, PROBLEM_LABEL } from "@/lib/labels";
import { loadState } from "@/lib/state";

export const dynamic = "force-dynamic";
export const revalidate = 0;

export default async function Board() {
  await requireSession();
  const now = Date.now();
  const { snapshot, heartbeat, problem } = await loadState(now);

  const field = (
    <StateField
      initialNow={now}
      hbIso={heartbeat?.generated_at ?? null}
      exportOk={heartbeat ? heartbeat.export_ok : null}
      snapIso={snapshot?.generated_at ?? null}
      refusal={heartbeat && !heartbeat.export_ok ? ERROR_LABEL[heartbeat.error_code] ?? "the exporter refused" : null}
    />
  );

  if (!snapshot) {
    return (
      <main>
        {field}
        <section className="mx-auto max-w-xl px-4 py-10">
          <h2 className="display text-[2.5rem] font-bold leading-none">No valid state</h2>
          <p className="mt-4 max-w-[38ch] text-[1.0625rem]">{PROBLEM_LABEL[problem ?? "no_snapshot"]}</p>
          <p className="mt-3 max-w-[38ch] text-[var(--mute)]">
            Nothing is shown rather than a partial or zero-filled board. The exporter&apos;s run log on the box says
            why it refused or stopped.
          </p>
        </section>
        <Footer seq={null} />
        <AutoRefresh />
      </main>
    );
  }

  const s = snapshot.sections;
  const fleetBy = new Map((s.fleet.data?.by_os ?? []).map((f) => [f.os, f]));
  const nsBy = new Map((s.north_star.data?.items ?? []).map((i) => [i.os, i]));

  const rows: LaneRow[] = [
    {
      key: "waiting",
      title: "Waiting on you",
      row: <WaitingRow approvals={s.approvals} brief={s.brief} now={now} />,
      sheet: <WaitingSheet approvals={s.approvals} brief={s.brief} now={now} />,
    },
    ...OS_ORDER.map((os) => ({
      key: os,
      title: OS_LABEL[os].name,
      row: <OsRow os={os} item={os === "kernel" ? null : nsBy.get(os) ?? null} fleet={fleetBy.get(os) ?? null} />,
      sheet: (
        <OsSheet
          os={os}
          item={os === "kernel" ? null : nsBy.get(os) ?? null}
          fleet={fleetBy.get(os) ?? null}
          fleetIso={s.fleet.source_ts}
          loops={(s.loops.data?.items ?? []).filter((l) => l.os === os)}
          loopsIso={s.loops.source_ts}
          now={now}
        />
      ),
    })),
  ];

  return (
    <main className="pb-[max(2rem,env(safe-area-inset-bottom))]">
      {field}

      <div className="pt-2">
        <Lanes rows={rows} />
      </div>
      <div className="pt-3">
        <LoopsLine loops={s.loops} now={now} />
      </div>

      <Head title="Send lanes">
        <Stale section="lanes" iso={s.lanes.source_ts} now={now} />
      </Head>
      <SendLanes lanes={s.lanes} now={now} />

      <Head title="Next 48 hours">
        <Stale section="calendar" iso={s.calendar.source_ts} now={now} />
      </Head>
      {s.calendar.data ? <BusyBar cal={s.calendar.data} /> : <NoSource what="No calendar reached the snapshot." />}

      {s.kpis.data && (
        <>
          <Head title="Counts">
            <Stale section="kpis" iso={s.kpis.source_ts} now={now} />
          </Head>
          <KpiLine kpis={s.kpis} now={now} />
        </>
      )}

      <div className="mt-10 border-t border-[var(--rule)] pt-5">
        {s.markets.data ? (
          <MarketsStrip m={s.markets.data} now={now} iso={s.markets.source_ts!} />
        ) : (
          <NoSource what="No markets data reached the snapshot." />
        )}
      </div>
      <Footer seq={snapshot.seq} />
      <AutoRefresh />
    </main>
  );
}

function Footer({ seq }: { seq: number | null }) {
  return (
    <footer className="mx-auto mt-8 flex max-w-xl items-center justify-between px-4 text-[0.75rem] text-[var(--faint)]">
      <span>{seq === null ? "No snapshot" : `Snapshot ${seq}`}. Read only.</span>
      <a href="/api/auth/logout" className="inline-flex h-12 items-center px-2 text-[0.875rem] text-[var(--mute)] underline-offset-4 hover:underline">
        Sign out
      </a>
    </footer>
  );
}
