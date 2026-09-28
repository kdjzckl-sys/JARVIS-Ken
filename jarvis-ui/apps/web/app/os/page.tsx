import Link from "next/link";
import type { CSSProperties } from "react";
import { getAllOs, northStarNow } from "@/lib/os";
import { pct, osFace } from "./shared";

export const dynamic = "force-dynamic";

export const metadata = { title: "OS · JARVIS" };

export default async function OsIndexPage() {
  const all = await getAllOs();
  const now = await Promise.all(all.map((v) => northStarNow(v.manifest)));
  const err = all[0]?.healthError;

  return (
    <main className="min-h-screen w-full overflow-x-hidden">
      <header className="mx-auto flex max-w-5xl items-center justify-between px-5 py-4">
        <Link href="/" className="text-[13px] text-[var(--text-dim)] hover:text-accent">
          ‹ Bridge
        </Link>
        <span className="text-[12px] text-[var(--text-faint)]">
          {all[0]?.generated ? `Health as of ${all[0].generated}, last 30 days` : "Health unavailable"}
        </span>
      </header>

      <section className="mx-auto max-w-5xl px-5 pb-6 pt-4">
        <h1 className="text-[15px] text-[var(--text-dim)]">
          <span className="text-accent">JARVIS</span> is the kernel. Five systems run under it.
        </h1>
        {err ? (
          <p className="mt-2 text-[13px] text-[#ff8a7a]">
            Couldn&rsquo;t read fleet health ({err}). Run <code>python os/health.py</code> to see why.
          </p>
        ) : null}
      </section>

      <ol className="mx-auto max-w-5xl px-5 pb-24">
        {all.map(({ manifest: m, health: h }, i) => {
          const idle = m.loops.length === 0;
          return (
            <li key={m.id} style={{ "--os": m.identity.accent } as CSSProperties}>
              <Link
                href={`/os/${m.id}`}
                className="group grid grid-cols-1 gap-x-10 gap-y-3 border-t border-white/10 py-7 outline-none transition-colors hover:bg-white/[0.02] focus-visible:bg-white/[0.03] md:grid-cols-[minmax(0,1.1fr)_minmax(0,1fr)]"
              >
                <div className="border-l-2 border-transparent pl-4 transition-colors group-hover:border-[var(--os)] group-focus-visible:border-[var(--os)]">
                  <div
                    className="text-[clamp(44px,8vw,84px)] leading-[0.9] text-[var(--os)]"
                    style={osFace}
                  >
                    {m.identity.codename}
                  </div>
                  <div className="mt-2 text-[14px] text-[var(--text)]">{m.identity.tagline}</div>
                  <div className="mt-1 text-[12.5px] text-[var(--text-faint)]">
                    {m.name} · run by {m.chief_of_staff}
                    {m.chief_of_staff_acting ? " (acting)" : ""}
                  </div>
                </div>

                <div className="self-end pl-4 md:pl-0">
                  <div className="text-[13px] text-[var(--text-dim)]">North star</div>
                  <div className="text-[17px] leading-snug text-[var(--text)]">{m.north_star.metric}</div>
                  {now[i] ? (
                    <div className="mt-1 text-[13px] text-[var(--text-dim)]">Now: {now[i]}</div>
                  ) : (
                    <div className="mt-1 text-[13px] text-[#ffb86b]">Not measured yet</div>
                  )}
                  <dl className="mt-3 grid grid-cols-4 gap-3 text-[12px] text-[var(--text-faint)]">
                    <Stat k="Agents" v={String(m.agents.length)} />
                    <Stat k="Loops" v={String(m.loops.length)} warn={idle} />
                    <Stat k="Runs (7d)" v={h ? String(h.runs_recent) : "–"} />
                    <Stat k="Fleet spend" v={h ? pct(h.spend_share) : "–"} />
                  </dl>
                </div>
              </Link>
            </li>
          );
        })}
      </ol>
    </main>
  );
}

function Stat({ k, v, warn }: { k: string; v: string; warn?: boolean }) {
  return (
    <div>
      <dt>{k}</dt>
      <dd
        className={`text-[20px] tabular-nums ${warn ? "text-[#ffb86b]" : "text-[var(--text)]"}`}
        style={osFace}
      >
        {v}
      </dd>
    </div>
  );
}
