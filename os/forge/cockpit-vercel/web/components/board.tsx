// Server components for the board. Every string shown here comes from
// lib/labels.ts (keyed by a validated enum) or from number/time formatting.
// React text children only: no raw-HTML injection, no markdown.

import {
  AGENT_LABEL, CATEGORY_LABEL, KILL_LABEL, LANE_LABEL, LOOP_LABEL, LOOP_STATUS_LABEL, METRIC_LABEL, MODE_LABEL,
  OS_LABEL, RUN_STATUS_LABEL, STAGE_LABEL,
} from "@/lib/labels";
import { age, dayLabel, hm, isStale, pct, shortDate, when } from "@/lib/derive";
import type { Approvals, Brief, Calendar, Fleet, Kpis, Lanes, Loops, Markets, NorthStar, OsId, Section } from "@/lib/types";

type FleetOs = Fleet["by_os"][number];
type NsItem = NorthStar["items"][number];

export function Stale({ section, iso, now }: { section: string; iso: string | null; now: number }) {
  if (!iso || !isStale(section, iso, now)) return null;
  return <span className="text-[0.8125rem] text-[var(--caution)]">stale, {age(iso, now)} old</span>;
}

export function Head({ title, children }: { title: string; children?: React.ReactNode }) {
  return (
    <div className="mx-auto flex max-w-xl items-baseline justify-between gap-3 px-4 pb-2 pt-8">
      <h2 className="text-[1.0625rem] font-bold">{title}</h2>
      {children}
    </div>
  );
}

export function NoSource({ what }: { what: string }) {
  return <p className="mx-auto max-w-xl px-4 text-[0.9375rem] text-[var(--mute)]">{what}</p>;
}

// ------------------------------------------------------------------ OS lanes

function Ticks({ hours, label }: { hours: FleetOs["hours"] | null; label: string }) {
  const cells = hours ?? Array.from({ length: 24 }, () => null);
  return (
    <div>
      <div className="flex h-7 items-end gap-[3px]" role="img" aria-label={label}>
        {cells.map((h, i) => {
          const fail = h ? h.fail > 0 : false;
          const ok = h ? h.ok > 0 : false;
          const height = fail ? "100%" : ok ? `${Math.min(100, 40 + h!.ok * 15)}%` : "18%";
          const color = fail ? "var(--tick-fail)" : ok ? "var(--tick-ok)" : "var(--tick-none)";
          return <span key={i} className="flex-1 rounded-[1px]" style={{ height, background: color }} />;
        })}
      </div>
      <div className="mt-1 flex justify-between text-[0.75rem] text-[var(--faint)]" aria-hidden="true">
        <span>24 h ago</span>
        <span>now</span>
      </div>
    </div>
  );
}

function Numeral({ item, fleet }: { item: NsItem | null; fleet: FleetOs | null }) {
  if (item === null) {
    return fleet ? (
      <span className="display text-[3.25rem] font-bold leading-none">{fleet.runs}</span>
    ) : (
      <span className="display whitespace-nowrap text-[1.5rem] font-medium leading-none text-[var(--faint)]">no data</span>
    );
  }
  if (item.value === null) {
    return <span className="display whitespace-nowrap text-[1.5rem] font-medium leading-none text-[var(--faint)]">no measure</span>;
  }
  return (
    <span className="display leading-none">
      <span className="text-[3.25rem] font-bold">{item.value.toLocaleString("en-US")}</span>
      {item.target !== null && <span className="text-[1.5rem] font-medium text-[var(--mute)]"> / {item.target.toLocaleString("en-US")}</span>}
    </span>
  );
}

export function OsRow({ os, item, fleet }: { os: OsId; item: NsItem | null; fleet: FleetOs | null }) {
  const l = OS_LABEL[os];
  const caption = item ? METRIC_LABEL[item.metric_id] : "kernel agent runs in 24 h";
  const runs = fleet ? `${fleet.runs} runs in 24 h${fleet.fails ? `, ${fleet.fails} failed` : ""}` : "no fleet log";
  return (
    <div>
      <div className="flex items-end justify-between gap-4">
        <div className="min-w-0">
          <div className="display text-[1.5rem] font-bold leading-none tracking-[0.06em]" style={{ color: l.accent }}>{l.name}</div>
          <div className="mt-1 text-[0.875rem] leading-snug text-[var(--mute)]">{caption}</div>
        </div>
        <Numeral item={item} fleet={fleet} />
      </div>
      <div className="mt-3">
        <Ticks hours={fleet ? fleet.hours : null} label={`${l.name}: ${runs}`} />
      </div>
      <div className="mt-1 text-[0.8125rem] text-[var(--mute)]">{runs}</div>
    </div>
  );
}

function Row({ k, v, tone }: { k: string; v: React.ReactNode; tone?: "fail" | "ok" | "mute" }) {
  const color = tone === "fail" ? "var(--tick-fail)" : tone === "mute" ? "var(--mute)" : "var(--ink)";
  return (
    <div className="flex items-baseline justify-between gap-4 py-2">
      <span className="min-w-0 truncate">{k}</span>
      <span className="shrink-0 text-right" style={{ color }}>{v}</span>
    </div>
  );
}

export function OsSheet({ os, item, fleet, fleetIso, loops, loopsIso, now }: {
  os: OsId; item: NsItem | null; fleet: FleetOs | null; fleetIso: string | null;
  loops: Loops["items"]; loopsIso: string | null; now: number;
}) {
  return (
    <div className="space-y-7 text-[0.9375rem]">
      {item && (
        <section>
          <h3 className="mb-1 font-bold">North star</h3>
          <p className="text-[var(--mute)]">{METRIC_LABEL[item.metric_id]}</p>
          {item.value === null ? (
            <p className="mt-2">No structured source measures this yet. It is shown as missing, not as zero.</p>
          ) : (
            <p className="mt-2">
              <span className="display text-[2.5rem] font-bold leading-none">{item.value.toLocaleString("en-US")}</span>
              {item.target !== null && <span className="text-[var(--mute)]"> against a target of {item.target.toLocaleString("en-US")}</span>}
            </p>
          )}
          {item.source_ts && <p className="mt-1 text-[0.8125rem] text-[var(--mute)]">Source as of {when(item.source_ts, now)} ({age(item.source_ts, now)} old)</p>}
        </section>
      )}

      <section>
        <div className="mb-1 flex items-baseline justify-between">
          <h3 className="font-bold">Agents, last 24 hours</h3>
          <Stale section="fleet" iso={fleetIso} now={now} />
        </div>
        {!fleet ? (
          <p className="text-[var(--mute)]">No fleet log reached the snapshot.</p>
        ) : fleet.agents.length === 0 ? (
          <p className="text-[var(--mute)]">No runs logged in the last 24 hours.</p>
        ) : (
          <div className="divide-y divide-[var(--rule)]">
            {fleet.agents.map((a) => (
              <Row
                key={a.agent}
                k={AGENT_LABEL[a.agent] ?? "unknown"}
                tone={a.fails ? "fail" : undefined}
                v={`${a.runs} run${a.runs === 1 ? "" : "s"}${a.fails ? `, ${a.fails} failed` : ""}, last ${RUN_STATUS_LABEL[a.last_status]} at ${when(a.last_ts, now)}`}
              />
            ))}
          </div>
        )}
        {fleet && <p className="mt-2 text-[0.8125rem] text-[var(--mute)]">${fleet.cost_usd.toFixed(2)} at API list price in 24 h (imputed, not billed)</p>}
      </section>

      <section>
        <div className="mb-1 flex items-baseline justify-between">
          <h3 className="font-bold">Scheduled tasks</h3>
          <Stale section="loops" iso={loopsIso} now={now} />
        </div>
        {loops.length === 0 ? (
          <p className="text-[var(--mute)]">{loopsIso ? "None declared for this OS." : "No task health reached the snapshot."}</p>
        ) : (
          <div className="divide-y divide-[var(--rule)]">
            {loops.map((l) => (
              <Row
                key={l.loop_id}
                k={LOOP_LABEL[l.loop_id] ?? "unknown"}
                tone={l.last_status === "failed" || l.last_status === "killed" || l.stale ? "fail" : undefined}
                v={`${LOOP_STATUS_LABEL[l.last_status]}${l.stale ? ", stale" : ""}${l.last_run ? `, ran ${when(l.last_run, now)}` : ""}`}
              />
            ))}
          </div>
        )}
      </section>
    </div>
  );
}

// ------------------------------------------------------------------ waiting on you

export function waitingTotal(a: Approvals): number {
  const q = (a.queue ?? []).reduce((n, x) => n + x.pending, 0);
  return q + a.escalations.reduce((n, e) => n + e.count, 0) + a.questions;
}

export function WaitingRow({ approvals, brief, now }: { approvals: Section<Approvals>; brief: Section<Brief>; now: number }) {
  if (!approvals.data) {
    return (
      <div className="flex items-end justify-between">
        <div>
          <div className="text-[1.0625rem] font-bold">Waiting on you</div>
          <div className="text-[0.875rem] text-[var(--mute)]">No approvals source reached the snapshot</div>
        </div>
        <span className="display text-[1.5rem] text-[var(--faint)]">no data</span>
      </div>
    );
  }
  const a = approvals.data;
  const pending = (a.queue ?? []).reduce((n, x) => n + x.pending, 0);
  const oldest = Math.max(0, ...(a.queue ?? []).map((x) => x.oldest_pending_age_min ?? 0));
  const esc = a.escalations.filter((e) => e.count > 0);
  const parts: string[] = [];
  if (a.queue === null) parts.push("approval queue not set up");
  else if (pending) parts.push(`${pending} approval${pending === 1 ? "" : "s"}, oldest ${oldest >= 60 ? `${Math.floor(oldest / 60)} h` : `${oldest} min`}`);
  for (const e of esc) parts.push(`${e.count} ${e.severity} escalation${e.count === 1 ? "" : "s"}`);
  if (a.questions) parts.push(`${a.questions} question${a.questions === 1 ? "" : "s"}`);
  if (brief.data) parts.push(`brief at ${when(brief.data.generated_at, now)}`);
  const total = waitingTotal(a);
  return (
    <div className="flex items-end justify-between gap-4">
      <div className="min-w-0">
        <div className="text-[1.0625rem] font-bold">Waiting on you</div>
        <ul className="mt-1 space-y-0.5 text-[0.875rem] text-[var(--mute)]">
          {(parts.length ? parts : ["nothing"]).map((p) => <li key={p}>{p}</li>)}
        </ul>
      </div>
      <span className={`display text-[3.25rem] font-bold leading-none ${total ? "" : "text-[var(--faint)]"}`}>{total}</span>
    </div>
  );
}

export function WaitingSheet({ approvals, brief, now }: { approvals: Section<Approvals>; brief: Section<Brief>; now: number }) {
  const a = approvals.data;
  return (
    <div className="space-y-7 text-[0.9375rem]">
      <p className="text-[var(--mute)]">Counts only. The items themselves never leave the box: act on them in Teams or the tailnet cockpit.</p>
      <section>
        <div className="mb-1 flex items-baseline justify-between">
          <h3 className="font-bold">Approvals</h3>
          <Stale section="approvals" iso={approvals.source_ts} now={now} />
        </div>
        {!a ? <p className="text-[var(--mute)]">No approvals source.</p>
          : a.queue === null ? <p className="text-[var(--mute)]">The approval queue has not been set up on the box.</p>
          : (
            <div className="divide-y divide-[var(--rule)]">
              {a.queue.map((q) => (
                <Row key={q.lane} k={LANE_LABEL[q.lane]} tone={q.pending ? undefined : "mute"}
                  v={q.pending ? `${q.pending} waiting, oldest ${q.oldest_pending_age_min ?? 0} min` : "none"} />
              ))}
            </div>
          )}
      </section>
      {a && (
        <section>
          <h3 className="mb-1 font-bold">Escalations and questions</h3>
          <div className="divide-y divide-[var(--rule)]">
            {a.escalations.map((e) => (
              <Row key={e.severity} k={`${e.severity} escalations`} tone={e.count ? (e.severity === "P0" || e.severity === "P1" ? "fail" : undefined) : "mute"} v={e.count} />
            ))}
            <Row k="Questions from agents" tone={a.questions ? undefined : "mute"} v={a.questions} />
          </div>
        </section>
      )}
      <section>
        <div className="mb-1 flex items-baseline justify-between">
          <h3 className="font-bold">Morning brief</h3>
          <Stale section="brief" iso={brief.source_ts} now={now} />
        </div>
        {!brief.data ? <p className="text-[var(--mute)]">No brief has been assembled on the box.</p> : (
          <div className="divide-y divide-[var(--rule)]">
            <Row k="Assembled" v={when(brief.data.generated_at, now)} />
            <Row k="Items needing you" v={brief.data.needs_kenneth} />
            <Row k="Sent as you" v={brief.data.sent_as_you} />
            <Row k="Sections" v={`${brief.data.sections}${brief.data.stale_sections ? `, ${brief.data.stale_sections} stale` : ""}${brief.data.missing_sections ? `, ${brief.data.missing_sections} missing` : ""}`} />
          </div>
        )}
      </section>
    </div>
  );
}

// ------------------------------------------------------------------ send lanes

function Pill({ children, tone }: { children: React.ReactNode; tone: "go" | "caution" | "stop" | "quiet" }) {
  const cls = {
    go: "bg-[var(--clear)] text-[var(--clear-ink)]",
    caution: "bg-[var(--caution)] text-[var(--caution-ink)]",
    stop: "bg-[var(--danger)] text-[var(--danger-ink)]",
    quiet: "border border-[var(--rule)] text-[var(--mute)]",
  }[tone];
  return <span className={`inline-flex h-7 items-center rounded-full px-3 text-[0.8125rem] font-bold ${cls}`}>{children}</span>;
}

export function SendLanes({ lanes, now }: { lanes: Section<Lanes>; now: number }) {
  if (!lanes.data) return <NoSource what="No send-lane state reached the snapshot." />;
  return (
    <ul className="mx-auto max-w-xl space-y-5 px-4">
      {lanes.data.items.map((l) => {
        const modeTone = l.mode === "live" ? "go" : l.mode === "off" ? "quiet" : "caution";
        const used = l.executed_today ?? 0;
        const frac = l.cap ? Math.min(1, used / l.cap) : 0;
        return (
          <li key={l.lane}>
            <div className="flex flex-wrap items-center justify-between gap-2">
              <span className="font-bold">{LANE_LABEL[l.lane]}</span>
              <span className="flex flex-wrap gap-2">
                <Pill tone={modeTone}>{MODE_LABEL[l.mode]}</Pill>
                {l.kill_switch !== "up" && <Pill tone="stop">{KILL_LABEL[l.kill_switch]}</Pill>}
                {l.kill_condition_tripped && <Pill tone="stop">Kill condition tripped</Pill>}
              </span>
            </div>
            {l.cap !== null && (
              <div className="mt-2" role="img" aria-label={`${used} of ${l.cap} used today`}>
                <div className="h-1.5 w-full overflow-hidden rounded-full bg-[var(--tick-none)]">
                  <div className="h-full rounded-full" style={{ width: `${frac * 100}%`, background: frac >= 1 ? "var(--tick-fail)" : "var(--ink)" }} />
                </div>
              </div>
            )}
            <div className="mt-1.5 flex flex-wrap gap-x-4 text-[0.8125rem] text-[var(--mute)]">
              {l.cap !== null ? <span>{used} of {l.cap} today</span> : l.executed_today !== null ? <span>{used} today, no cap</span> : <span>no count</span>}
              {l.denied_today !== null && <span>{l.denied_today} denied</span>}
              <span>{l.last_action_ts ? `last out ${when(l.last_action_ts, now)}` : "nothing out yet"}</span>
            </div>
          </li>
        );
      })}
    </ul>
  );
}

// ------------------------------------------------------------------ 48 h busy blocks

const CAT_VAR: Record<string, string> = {
  class: "var(--cat-class)", work: "var(--cat-work)", call: "var(--cat-call)", personal: "var(--cat-personal)", other: "var(--cat-other)",
};

export function BusyBar({ cal }: { cal: Calendar }) {
  const t0 = Date.parse(cal.window_start);
  const span = Date.parse(cal.window_end) - t0;
  const x = (iso: string) => Math.max(0, Math.min(100, ((Date.parse(iso) - t0) / span) * 100));
  // ET midnights inside the window, as day dividers
  const dividers: { at: number; label: string }[] = [];
  for (let h = 1; h < 49; h++) {
    const t = new Date(t0 + h * 3600_000);
    const etHour = Number(new Intl.DateTimeFormat("en-US", { timeZone: "America/New_York", hour: "numeric", hourCycle: "h23" }).format(t));
    if (etHour === 0) {
      // ET offsets are whole hours, so ET midnight is the start of this UTC hour.
      const at = new Date(Math.floor(t.getTime() / 3600_000) * 3600_000).toISOString().replace(/\.\d{3}Z$/, "Z");
      dividers.push({ at: x(at), label: dayLabel(at) });
    }
  }
  const cats = Array.from(new Set(cal.blocks.map((b) => b.category)));
  return (
    <div className="mx-auto max-w-xl px-4">
      <div className="relative h-8 overflow-hidden rounded-[3px] bg-[var(--ground-2)]" role="img"
        aria-label={`${cal.blocks.length} busy blocks in the next 48 hours, ${cal.conflicts_24h} conflicts in the next 24`}>
        {cal.blocks.map((b, i) => (
          <span key={i} className={`absolute inset-y-0 ${b.conflict ? "conflict" : ""}`}
            style={{ left: `${x(b.start)}%`, width: `${Math.max(0.6, x(b.end) - x(b.start))}%`, backgroundColor: CAT_VAR[b.category] }} />
        ))}
        {dividers.map((d) => <span key={d.at} className="absolute inset-y-0 w-px bg-[var(--ink)] opacity-60" style={{ left: `${d.at}%` }} />)}
      </div>
      <div className="relative mt-1 h-5 text-[0.75rem] text-[var(--faint)]">
        <span className="absolute left-0">now</span>
        {dividers.map((d) => <span key={d.at} className="absolute -translate-x-1/2 whitespace-nowrap" style={{ left: `${d.at}%` }}>{d.label}</span>)}
        <span className="absolute right-0">+48 h</span>
      </div>
      <div className="mt-2 flex flex-wrap gap-x-4 gap-y-1 text-[0.8125rem] text-[var(--mute)]">
        {cats.map((c) => (
          <span key={c} className="inline-flex items-center gap-1.5">
            <span className="inline-block h-2.5 w-2.5 rounded-[2px]" style={{ background: CAT_VAR[c] }} aria-hidden="true" />
            {CATEGORY_LABEL[c]}
          </span>
        ))}
        {cal.blocks.length === 0 && <span>Nothing booked.</span>}
        {cal.conflicts_24h > 0 && <span className="text-[var(--tick-fail)]">{cal.conflicts_24h} overlapping in the next 24 h</span>}
      </div>
    </div>
  );
}

// ------------------------------------------------------------------ markets, KPIs, loops footnote

export function MarketsStrip({ m, now, iso }: { m: Markets; now: number; iso: string }) {
  const f = m.fomc;
  const days = f.days_away === 0 ? "today" : f.days_away === 1 ? "tomorrow" : f.days_away < 0 ? `${-f.days_away} days ago` : `in ${f.days_away} days`;
  return (
    <div className="mx-auto max-w-xl px-4 text-[0.875rem] leading-relaxed text-[var(--mute)]">
      <p>
        <span className="text-[var(--ink)]">FOMC {shortDate(f.meeting)}, {days}.</span>{" "}
        Model: hold {pct(f.p_hold)}, hike {pct(f.p_hike)}, cut {pct(f.p_cut)}, expected {f.expected_bp >= 0 ? "+" : ""}{f.expected_bp.toFixed(0)} bp.
        {f.market && <> Futures: hold {pct(f.market.p_hold)}, hike {pct(f.market.p_hike)}, cut {pct(f.market.p_cut)}.</>}
      </p>
      <p className="mt-1 text-[0.75rem] text-[var(--faint)]">Engine run {when(iso, now)}{isStale("markets", iso, now) ? ", stale" : ""}</p>
    </div>
  );
}

export function KpiLine({ kpis, now }: { kpis: Section<Kpis>; now: number }) {
  if (!kpis.data) return null;
  const p = kpis.data.pipeline;
  const ig = kpis.data.instagram;
  return (
    <div className="mx-auto max-w-xl space-y-1 px-4 text-[0.875rem] text-[var(--mute)]">
      {p && (
        <p>
          Pipeline: {p.stages.filter((s) => s.count > 0).map((s) => `${s.count} ${STAGE_LABEL[s.stage]}`).join(", ") || "empty"}
          <span className="text-[var(--faint)]">, as of {when(p.source_ts, now)}</span>
        </p>
      )}
      {ig && (
        <p>
          Instagram: {ig.reach === null ? "reach not measured" : `${ig.reach.toLocaleString("en-US")} reach`}
          {ig.reels_posted !== null && `, ${ig.reels_posted} reels posted`}
          <span className="text-[var(--faint)]">, as of {when(ig.source_ts, now)}</span>
        </p>
      )}
    </div>
  );
}

export function LoopsLine({ loops, now }: { loops: Section<Loops>; now: number }) {
  if (!loops.data) return <NoSource what="No scheduled-task health reached the snapshot." />;
  const s = loops.data.summary;
  const bad = s.failed + s.killed + s.stale;
  return (
    <p className="mx-auto max-w-xl px-4 text-[0.875rem] text-[var(--mute)]">
      <span className={bad ? "text-[var(--tick-fail)]" : "text-[var(--ink)]"}>{bad} of {s.total} scheduled tasks need a look</span>
      {" "}({s.failed} failed, {s.killed} killed, {s.stale} stale, {s.running} running).
      {loops.data.unlisted.total > 0 && ` ${loops.data.unlisted.total} are not itemised here${loops.data.unlisted.failing ? `, ${loops.data.unlisted.failing} of them failing` : ""}.`}
      <span className="text-[var(--faint)]"> Checked {hm(loops.source_ts!)}.</span>
    </p>
  );
}
