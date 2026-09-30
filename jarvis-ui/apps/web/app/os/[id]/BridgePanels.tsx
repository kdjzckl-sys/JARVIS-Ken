import Link from "next/link";
import type { ReactNode } from "react";
import type { OsManifest, OsView } from "@/lib/os";
import { pct } from "../shared";

/**
 * Server-rendered rail panels for the OS bridges (`/os/[id]`). Same visual kit
 * as the home rails (.cmd-panel / .cmd-head), reading only sources that already
 * exist: the OS manifest, os/health.py, lib/network (hunter + extro), and
 * lib/nonneg + lib/workout for Self. A source that is empty or unreadable
 * renders as such -- no stand-in numbers.
 */

const WARN = "#ffb86b";
const BAD = "#ff8a7a";

function Panel({
  title,
  right,
  children,
}: {
  title: string;
  right?: ReactNode;
  children: ReactNode;
}) {
  return (
    <div className="cmd-panel shrink-0 p-2.5">
      <div className="mb-1.5 flex items-center justify-between gap-2">
        <span className="cmd-head flex items-center gap-2">
          <span className="live-dot" /> {title}
        </span>
        {right ? (
          <span className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">{right}</span>
        ) : null}
      </div>
      {children}
    </div>
  );
}

function Empty({ children }: { children: ReactNode }) {
  return <p className="text-[11px] leading-snug" style={{ color: WARN }}>{children}</p>;
}

function Kv({ k, v, tone }: { k: string; v: ReactNode; tone?: string }) {
  return (
    <div className="flex items-baseline justify-between gap-2 text-[11px]">
      <span className="text-[var(--text-faint)]">{k}</span>
      <span className="tabular-nums text-[var(--text)]" style={tone ? { color: tone } : undefined}>
        {v}
      </span>
    </div>
  );
}

// ── LEFT rail ─────────────────────────────────────────────────────────────

export function NorthStarPanel({ m, now, view }: { m: OsManifest; now: string | null; view: OsView }) {
  const h = view.health;
  return (
    <Panel title="North Star" right={m.chief_of_staff_acting ? `${m.chief_of_staff} · acting` : m.chief_of_staff}>
      <div className="text-[14px] font-semibold leading-snug text-[var(--text)]">{m.north_star.metric}</div>
      <div className="mt-1.5 flex flex-col gap-0.5">
        <Kv k="Now" v={now ?? "not measured"} tone={now ? undefined : WARN} />
        {m.north_star.target !== undefined ? <Kv k="Target" v={String(m.north_star.target)} /> : null}
        {h ? (
          <>
            <Kv k="Runs · 7d" v={h.runs_recent} />
            <Kv k="Error rate · 7d" v={pct(h.error_rate_recent)} tone={h.error_rate_recent > 0.15 ? BAD : undefined} />
            <Kv k="Share of fleet spend" v={pct(h.spend_share)} />
          </>
        ) : (
          <Kv k="Health" v="unreadable" tone={BAD} />
        )}
      </div>
      <p className="mt-2 line-clamp-3 text-[10.5px] leading-snug text-[var(--text-dim)]">{m.mission}</p>
    </Panel>
  );
}

function loopState(operator: string, view: OsView): { text: string; tone?: string } {
  const h = view.health;
  if (!h) return { text: "no health", tone: BAD };
  if (h.silent.includes(operator)) return { text: "silent", tone: BAD };
  if (h.never_run.includes(operator)) return { text: "never run", tone: WARN };
  const row = h.roster.find((r) => r.agent === operator);
  if (!row || row.last_run_days === null) return { text: "no runs 30d", tone: WARN };
  const errs = Number(row.error_recent);
  if (errs > 0) return { text: `${errs} err · 7d`, tone: WARN };
  const d = Number(row.last_run_days);
  return { text: d === 0 ? "ran today" : `ran ${d}d ago`, tone: d > 7 ? WARN : undefined };
}

export function LoopsPanel({ view }: { view: OsView }) {
  const m = view.manifest;
  return (
    <Panel title="Loops" right={`${m.loops.length}`}>
      {m.loops.length ? (
        <ul className="flex flex-col gap-0.5">
          {m.loops.map((l) => {
            const s = loopState(l.operator, view);
            return (
              <li key={l.id} className="flex items-baseline justify-between gap-2 text-[11px]" title={l.note ?? l.config}>
                <span className="min-w-0 truncate text-[var(--text)]">
                  {l.id}
                  <span className="ml-1.5 text-[10px] text-[var(--text-faint)]">{l.operator}</span>
                </span>
                <span className="shrink-0 tabular-nums" style={{ color: s.tone ?? "var(--text-dim)" }}>
                  {s.text}
                </span>
              </li>
            );
          })}
        </ul>
      ) : (
        <Empty>{m.loops_note ?? "No loops — runs on Kenneth."}</Empty>
      )}
      <p className="mt-1.5 text-[9.5px] leading-snug text-[var(--text-faint)]">Status is the operator&rsquo;s last run (os/health.py, 30d).</p>
    </Panel>
  );
}

// ── RIGHT rail ────────────────────────────────────────────────────────────

export function ConsolesPanel({ m }: { m: OsManifest }) {
  if (!m.dashboards.length) return null;
  return (
    <Panel title="Consoles">
      <ul className="flex flex-col gap-0.5">
        {m.dashboards.slice(0, 6).map((d) => {
          const href = d.split(" ")[0];
          const rest = d.slice(href.length).trim();
          return (
            <li key={d} className="flex items-baseline gap-2 truncate text-[11px]" title={rest}>
              <Link href={href} className="shrink-0 text-accent hover:underline">
                {href}
              </Link>
              <span className="truncate text-[var(--text-faint)]">{rest}</span>
            </li>
          );
        })}
      </ul>
    </Panel>
  );
}

/** OUTCRY: hunter's roles + extro's outreach desk, both from readNetwork(). */
export async function RolesOutreachPanel() {
  let snap: Awaited<ReturnType<typeof import("@/lib/network").readNetwork>> | null = null;
  let err: string | null = null;
  try {
    const { readNetwork } = await import("@/lib/network");
    snap = await readNetwork();
  } catch (e) {
    err = e instanceof Error ? e.message.split("\n")[0] : "network read failed";
  }
  if (!snap) {
    return (
      <Panel title="Roles & Outreach">
        <Empty>Couldn&rsquo;t read the network/career board{err ? ` (${err})` : ""}.</Empty>
      </Panel>
    );
  }
  const c = snap.career;
  const closing = c.live
    .filter((r) => r.daysToClose !== null && r.daysToClose >= 0)
    .sort((a, b) => (a.daysToClose ?? 0) - (b.daysToClose ?? 0))
    .slice(0, 4);
  const submitted = c.run.lastRun?.submitted;
  return (
    <Panel title="Roles & Outreach" right={<Link href="/network" className="hover:text-accent">network ›</Link>}>
      <div className="grid grid-cols-2 gap-x-3 gap-y-0.5">
        <Kv k="Live roles" v={c.live.length} />
        <Kv k="Apply queue" v={c.queue.items.length} />
        <Kv k="Contacts" v={snap.contacts.length} />
        <Kv k="Due now" v={snap.dueNow.length} tone={snap.dueNow.length ? WARN : undefined} />
        <Kv k="Awaiting you" v={snap.awaiting.length} tone={snap.awaiting.length ? WARN : undefined} />
        <Kv k="Submitted" v={submitted ?? "–"} tone={submitted === 0 ? WARN : undefined} />
      </div>
      {closing.length ? (
        <ul className="mt-2 flex flex-col gap-0.5 border-t border-white/5 pt-1.5">
          {closing.map((r) => (
            <li key={r.slug} className="flex items-baseline justify-between gap-2 text-[11px]" title={r.role}>
              <span className="min-w-0 truncate text-[var(--text-dim)]">{r.employer}</span>
              <span className="shrink-0 tabular-nums" style={{ color: (r.daysToClose ?? 99) <= 7 ? WARN : "var(--text-faint)" }}>
                {r.daysToClose === 0 ? "closes today" : `${r.daysToClose}d`}
              </span>
            </li>
          ))}
        </ul>
      ) : (
        <p className="mt-2 text-[10.5px] text-[var(--text-faint)]">No live role with a dated close.</p>
      )}
      {c.errors.length ? <p className="mt-1 text-[10px]" style={{ color: BAD }}>{c.errors.length} career read error(s)</p> : null}
    </Panel>
  );
}

/** BALLAST: the week's non-negotiables (nonneg.py) + today's session (Bolt block). */
export async function SelfPanels() {
  const [{ getWeek }, { getTodayWorkout }] = await Promise.all([import("@/lib/nonneg"), import("@/lib/workout")]);
  const [week, workout] = await Promise.all([
    getWeek().catch((e: unknown) => (e instanceof Error ? e : new Error("nonneg.py failed"))),
    getTodayWorkout().catch((e: unknown) => (e instanceof Error ? e : new Error("workout read failed"))),
  ]);
  const stateTone: Record<string, string | undefined> = { HELD: undefined, "ON TRACK": undefined, MISSED: BAD, UNKNOWN: WARN };
  const logged = workout instanceof Error ? 0 : workout.week.filter(Boolean).length;
  return (
    <>
      <Panel
        title="Non-Negotiables"
        right={week instanceof Error ? undefined : week.week}
      >
        {week instanceof Error ? (
          <Empty>Couldn&rsquo;t read os/self/nonneg.py ({week.message.split("\n")[0]}).</Empty>
        ) : !week.known_slots ? (
          <Empty>No check-ins logged this week. Runs on Kenneth.</Empty>
        ) : (
          <>
            <Kv k="Held" v={`${week.nonneg_held}/${week.n_nonneg}`} />
            <Kv k="Days logged" v={`${Math.round(week.coverage * 100)}%`} tone={week.coverage < 0.5 ? WARN : undefined} />
            <ul className="mt-1.5 flex flex-col gap-0.5 border-t border-white/5 pt-1.5">
              {week.results.map((r) => (
                <li key={r.id} className="flex items-baseline justify-between gap-2 text-[11px]" title={r.compass_line}>
                  <span className="min-w-0 truncate text-[var(--text-dim)]">{r.need}</span>
                  <span className="shrink-0 text-[10px] uppercase tracking-wide2" style={{ color: stateTone[r.state] ?? "var(--text-dim)" }}>
                    {r.state.toLowerCase()}
                  </span>
                </li>
              ))}
            </ul>
          </>
        )}
      </Panel>
      <Panel title="Training" right={<Link href="/train" className="hover:text-accent">train ›</Link>}>
        {workout instanceof Error ? (
          <Empty>Couldn&rsquo;t read today&rsquo;s block ({workout.message.split("\n")[0]}).</Empty>
        ) : !workout.blockSlug ? (
          <Empty>No Bolt block on file. Nothing programmed.</Empty>
        ) : (
          <>
            <Kv k={workout.dayFull} v={workout.cnsTag ? `${workout.cnsTag} CNS` : "—"} />
            <Kv k="Phase" v={workout.phase || "—"} />
            <Kv k="Sessions logged · week" v={`${logged}/7`} />
          </>
        )}
      </Panel>
    </>
  );
}
