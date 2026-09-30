import Link from "next/link";
import { notFound, redirect } from "next/navigation";
import type { CSSProperties } from "react";
import {
  entryLabel,
  getCodenames,
  getOs,
  isOsId,
  northStarNow,
  OS_IDS,
  resolveOsSlug,
  type OsView,
  type RosterRow,
} from "@/lib/os";
import { CopyCommand } from "../../CopyCommand";
import { osFace, pct } from "../../shared";

export const dynamic = "force-dynamic";

type Params = { params: Promise<{ id: string }> };

export async function generateMetadata({ params }: Params) {
  const { id } = await params;
  return { title: `${id} · detail · OS · JARVIS` };
}

export default async function OsConsolePage({ params }: Params) {
  const { id: slug } = await params;
  if (!isOsId(slug)) {
    // /os/torque -> /os/auctus. Codenames are for people; ids are canonical.
    const id = await resolveOsSlug(slug);
    if (!id) notFound();
    redirect(`/os/${id}/detail`);
  }

  const view = await getOs(slug);
  const codenames = await getCodenames();
  const m = view.manifest;
  const northNow = await northStarNow(m);
  const why = Array.isArray(m.north_star.why) ? m.north_star.why : m.north_star.why ? [m.north_star.why] : [];

  return (
    <main
      className="min-h-screen w-full overflow-x-hidden"
      style={{ "--os": m.identity.accent } as CSSProperties}
    >
      <header className="mx-auto flex max-w-5xl flex-wrap items-center justify-between gap-3 px-5 py-4">
        <span className="flex gap-4">
          <Link href={`/os/${slug}`} className="text-[13px] text-[var(--text-dim)] hover:text-[var(--os)]">
            ‹ {m.identity.codename} bridge
          </Link>
          <Link href="/os" className="text-[13px] text-[var(--text-faint)] hover:text-[var(--os)]">
            All systems
          </Link>
        </span>
        <nav className="flex flex-wrap gap-4 text-[13px]" aria-label="Other systems">
          {OS_IDS.filter((x) => x !== slug).map((x) => (
            <Link
              key={x}
              href={`/os/${x}/detail`}
              className="text-[var(--text-faint)] hover:text-[var(--text)]"
              style={osFace}
            >
              {codenames[x]}
            </Link>
          ))}
        </nav>
      </header>

      {/* Hero: the codename, then the one number this OS exists to move. */}
      <section className="mx-auto max-w-5xl px-5 pb-10 pt-6">
        <h1 className="text-[clamp(64px,15vw,168px)] leading-[0.82] text-[var(--os)]" style={osFace}>
          {m.identity.codename}
        </h1>
        <p className="mt-4 max-w-[60ch] text-[18px] text-[var(--text)]">{m.identity.tagline}</p>
        <p className="mt-2 max-w-[70ch] text-[14px] leading-relaxed text-[var(--text-dim)]">{m.mission}</p>

        <div className="mt-10 grid gap-8 border-t border-white/10 pt-6 md:grid-cols-[minmax(0,1.3fr)_minmax(0,1fr)]">
          <div>
            <div className="text-[13px] text-[var(--text-dim)]">North star</div>
            <div className="mt-1 text-[clamp(26px,4vw,38px)] leading-tight text-[var(--text)]" style={osFace}>
              {m.north_star.metric}
            </div>
            <div className="mt-3 flex flex-wrap gap-x-8 gap-y-2 text-[14px]">
              <span>
                <span className="text-[var(--text-faint)]">Now </span>
                {northNow ? (
                  <span className="text-[var(--text)]">{northNow}</span>
                ) : (
                  <span className="text-[#ffb86b]">not measured</span>
                )}
              </span>
              {m.north_star.target !== undefined ? (
                <span>
                  <span className="text-[var(--text-faint)]">Target </span>
                  <span className="text-[var(--text)]">{String(m.north_star.target)}</span>
                </span>
              ) : null}
            </div>
            {why.length ? (
              <div className="mt-4 max-w-[68ch] space-y-2 text-[13px] leading-relaxed text-[var(--text-dim)]">
                {why.map((w, i) => (
                  <p key={i}>{w}</p>
                ))}
              </div>
            ) : null}
          </div>
          <HealthPanel view={view} />
        </div>
      </section>

      <div className="mx-auto grid max-w-5xl gap-12 px-5 pb-24 md:grid-cols-[minmax(0,1.3fr)_minmax(0,1fr)]">
        <div className="space-y-12">
          <Roster view={view} />
          <Section title="Loops" empty={m.loops_note ?? "No loops. Nothing here runs unless you run it."}>
            {m.loops.length ? (
              <ul className="divide-y divide-white/5">
                {m.loops.map((l) => (
                  <li key={l.id} className="py-2.5">
                    <div className="flex items-baseline justify-between gap-4 text-[14px]">
                      <span className="text-[var(--text)]">{l.id}</span>
                      <span className="text-[12.5px] text-[var(--text-faint)]">operated by {l.operator}</span>
                    </div>
                    {l.note ? <p className="mt-1 text-[12.5px] text-[var(--text-dim)]">{l.note}</p> : null}
                  </li>
                ))}
              </ul>
            ) : null}
          </Section>
          <Builds m={m} />
        </div>

        <aside className="space-y-12">
          <Section title="Commands" empty="No commands declared.">
            {m.commands.length ? (
              <>
                <p className="mb-3 text-[12.5px] text-[var(--text-faint)]">Click to copy, then paste into Claude Code.</p>
                <div className="flex flex-wrap gap-2">
                  {m.commands.map((c) => (
                    <CopyCommand key={c} cmd={c} />
                  ))}
                </div>
              </>
            ) : null}
          </Section>

          <Section title="Dashboards" empty="No dashboards yet.">
            {m.dashboards.length ? (
              <ul className="space-y-1.5 text-[14px]">
                {m.dashboards.map((d) => {
                  const href = d.split(" ")[0];
                  const rest = d.slice(href.length).trim();
                  return (
                    <li key={d}>
                      <Link href={href} className="text-[var(--os)] underline-offset-4 hover:underline">
                        {href}
                      </Link>
                      {rest ? <span className="ml-2 text-[12.5px] text-[var(--text-faint)]">{rest}</span> : null}
                    </li>
                  );
                })}
              </ul>
            ) : null}
          </Section>

          <Section title="Hard rules">
            <ul className="space-y-3 text-[13.5px] leading-relaxed text-[var(--text-dim)]">
              {m.hard_rules.map((r) => (
                <li key={r} className="border-l-2 border-[var(--os)]/60 pl-3" style={{ borderColor: "color-mix(in srgb, var(--os) 55%, transparent)" }}>
                  {r}
                </li>
              ))}
            </ul>
          </Section>

          <Section title="Owns">
            <dl className="space-y-3 text-[13px]">
              <Owned k="Areas" v={m.areas.map(entryLabel)} />
              <Owned k="Tooling" v={m.bins.map((b) => b.path)} />
              <Owned k="Goals" v={m.goals} />
              <Owned k="Scheduled tasks" v={(m.scheduled_tasks ?? []).map((t) => t.replace(/^JARVIS-(Agent-)?/, ""))} />
            </dl>
          </Section>

          <Section title="Why this name">
            <p className="text-[13px] leading-relaxed text-[var(--text-dim)]">{m.identity.why}</p>
            <p className="mt-3 text-[12.5px] text-[var(--text-faint)]">
              Class {m.class}. {m.class_reason}
            </p>
          </Section>
        </aside>
      </div>
    </main>
  );
}

function Section({ title, empty, children }: { title: string; empty?: string; children?: React.ReactNode }) {
  const has = Array.isArray(children) ? children.some(Boolean) : Boolean(children);
  return (
    <section>
      <h2 className="mb-3 text-[20px] text-[var(--text)]" style={osFace}>
        {title}
      </h2>
      {has ? children : <p className="text-[13px] text-[#ffb86b]">{empty}</p>}
    </section>
  );
}

function Owned({ k, v }: { k: string; v: string[] }) {
  if (!v.length) return null;
  return (
    <div>
      <dt className="text-[var(--text-faint)]">{k}</dt>
      <dd className="mt-0.5 leading-relaxed text-[var(--text-dim)]">{v.join(", ")}</dd>
    </div>
  );
}

function HealthPanel({ view }: { view: OsView }) {
  const { manifest: m, health: h, healthError } = view;
  return (
    <div className="md:border-l md:border-white/10 md:pl-8">
      <div className="text-[13px] text-[var(--text-dim)]">
        Run by <span className="text-[var(--text)]">{m.chief_of_staff}</span>
        {m.chief_of_staff_acting ? <span className="text-[#ffb86b]"> (acting, not filled)</span> : null}
      </div>
      {h ? (
        <dl className="mt-4 grid grid-cols-2 gap-x-6 gap-y-4">
          <Big k="Runs, last 7 days" v={String(h.runs_recent)} />
          <Big k="Error rate, 7 days" v={pct(h.error_rate_recent)} warn={h.error_rate_recent > 0.15} />
          <Big k="Runs, 30 days" v={String(h.runs)} />
          <Big k="Share of fleet spend" v={pct(h.spend_share)} />
        </dl>
      ) : (
        <p className="mt-4 text-[13px] text-[#ff8a7a]">
          Couldn&rsquo;t read health{healthError ? ` (${healthError})` : ""}. Try <code>python os/health.py --os {m.id}</code>.
        </p>
      )}
      {h && (h.silent.length || h.never_run.length) ? (
        <div className="mt-4 space-y-1 text-[12.5px]">
          {h.silent.length ? <p className="text-[#ff8a7a]">Silent: {h.silent.join(", ")}</p> : null}
          {h.never_run.length ? <p className="text-[#ffb86b]">Never run: {h.never_run.join(", ")}</p> : null}
        </div>
      ) : null}
      {m.chief_of_staff_note && m.chief_of_staff_acting ? (
        <p className="mt-4 text-[12px] leading-relaxed text-[var(--text-faint)]">{m.chief_of_staff_note}</p>
      ) : null}
    </div>
  );
}

function Big({ k, v, warn }: { k: string; v: string; warn?: boolean }) {
  return (
    <div>
      <dt className="text-[12px] text-[var(--text-faint)]">{k}</dt>
      <dd className={`text-[30px] leading-none tabular-nums ${warn ? "text-[#ff8a7a]" : "text-[var(--text)]"}`} style={osFace}>
        {v}
      </dd>
    </div>
  );
}

function agentState(
  id: string,
  interactive: boolean | undefined,
  row: RosterRow | undefined,
  h: OsView["health"],
): { text: string; tone: "ok" | "warn" | "bad" | "quiet" } {
  if (h?.silent.includes(id)) return { text: "Silent", tone: "bad" };
  if (h?.never_run.includes(id)) return { text: "Never run", tone: "warn" };
  if (!row || row.last_run_days === null) {
    return interactive ? { text: "Runs inline", tone: "quiet" } : { text: "No runs in 30 days", tone: "warn" };
  }
  const errs = Number(row.error_recent);
  if (errs > 0) return { text: `${errs} ${errs === 1 ? "error" : "errors"} this week`, tone: "warn" };
  const d = Number(row.last_run_days);
  return { text: d === 0 ? "Ran today" : d === 1 ? "Ran yesterday" : `Ran ${d} days ago`, tone: d > 7 ? "warn" : "ok" };
}

const toneClass = {
  ok: "text-[var(--text-dim)]",
  warn: "text-[#ffb86b]",
  bad: "text-[#ff8a7a]",
  quiet: "text-[var(--text-faint)]",
} as const;

function Roster({ view }: { view: OsView }) {
  const { manifest: m, health: h } = view;
  const byAgent = new Map((h?.roster ?? []).map((r) => [r.agent, r]));
  return (
    <Section title={`Agents (${m.agents.length})`}>
      <ul className="divide-y divide-white/5">
        {m.agents.map((a) => {
          const row = byAgent.get(a.id);
          const s = agentState(a.id, a.interactive, row, h);
          const isCos = a.id === m.chief_of_staff;
          return (
            <li key={a.id} className="grid grid-cols-[minmax(0,1fr)_auto] gap-x-4 py-3">
              <div className="min-w-0">
                <span className={`text-[15px] ${isCos ? "text-[var(--os)]" : "text-[var(--text)]"}`}>{a.id}</span>
                {row ? (
                  <span className="ml-2 text-[12px] tabular-nums text-[var(--text-faint)]">{row.runs} runs</span>
                ) : null}
                <p className="mt-0.5 text-[12.5px] leading-snug text-[var(--text-dim)]">{a.role}</p>
              </div>
              <span className={`whitespace-nowrap text-[12.5px] ${toneClass[s.tone]}`}>{s.text}</span>
            </li>
          );
        })}
      </ul>
    </Section>
  );
}

function Builds({ m }: { m: OsView["manifest"] }) {
  const items = [
    ...(m.products ?? []).map((p) => ({ id: p.id, what: p.what, extra: p.status, door: p.front_door })),
    ...(m.systems ?? []).map((s) => ({ id: s.id, what: s.what, extra: s.honest_limit, door: s.front_door })),
    ...(m.products_incubating ?? []).map((p) => ({
      id: p.id,
      what: p.what,
      extra: p.graduates_when ? `Graduates when ${p.graduates_when}.` : undefined,
      door: undefined,
    })),
  ];
  if (!items.length) return null;
  return (
    <Section title={m.products_incubating?.length ? "Products and incubating" : "Products and systems"}>
      <ul className="space-y-5">
        {items.map((p) => (
          <li key={p.id}>
            <div className="flex flex-wrap items-baseline gap-x-3">
              <span className="text-[15px] text-[var(--text)]">{p.id}</span>
              {p.door ? <span className="text-[12.5px] text-[var(--os)]">{p.door}</span> : null}
            </div>
            <p className="mt-1 max-w-[70ch] text-[13px] leading-relaxed text-[var(--text-dim)] line-clamp-4">{p.what}</p>
            {p.extra ? <p className="mt-1 text-[12.5px] text-[var(--text-faint)]">{p.extra}</p> : null}
          </li>
        ))}
      </ul>
    </Section>
  );
}
