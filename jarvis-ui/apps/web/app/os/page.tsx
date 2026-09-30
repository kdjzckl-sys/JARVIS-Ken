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
    <main className="flex min-h-screen w-full flex-col overflow-x-hidden lg:h-dvh lg:overflow-hidden">
      <header className="flex items-center justify-between gap-4 px-5 py-3">
        <Link href="/" className="text-[13px] text-[var(--text-dim)] hover:text-accent">
          ‹ Bridge
        </Link>
        <h1 className="hidden text-[13px] text-[var(--text-dim)] sm:block">
          <span className="text-accent">JARVIS</span> is the kernel. Five systems run under it.
        </h1>
        <span className="text-[12px] text-[var(--text-faint)]">
          {all[0]?.generated ? `Health as of ${all[0].generated}, last 30 days` : "Health unavailable"}
        </span>
      </header>

      {err ? (
        <p className="px-5 pb-2 text-[13px] text-[#ff8a7a]">
          Couldn&rsquo;t read fleet health ({err}). Run <code>python os/health.py</code> to see why.
        </p>
      ) : null}

      <ol className="grid min-h-0 flex-1 grid-cols-1 border-t border-white/10 sm:grid-cols-2 lg:grid-cols-5">
        {all.map(({ manifest: m, health: h }, i) => {
          const idle = m.loops.length === 0;
          return (
            <li
              key={m.id}
              className="min-h-0 border-b border-white/10 sm:border-r lg:border-b-0 lg:last:border-r-0"
              style={{ "--os": m.identity.accent } as CSSProperties}
            >
              <Link
                href={`/os/${m.id}`}
                className="group flex h-full flex-col justify-between gap-6 border-t-2 border-transparent px-5 py-6 outline-none transition-colors hover:border-[var(--os)] hover:bg-white/[0.02] focus-visible:border-[var(--os)] focus-visible:bg-white/[0.03]"
              >
                <div>
                  <div
                    className="text-[clamp(34px,3.4vw,56px)] leading-[0.9] text-[var(--os)]"
                    style={osFace}
                  >
                    {m.identity.codename}
                  </div>
                  <div className="mt-3 text-[14px] leading-snug text-[var(--text)]">{m.identity.tagline}</div>
                  <div className="mt-2 text-[12.5px] text-[var(--text-faint)]">
                    {m.name} · run by {m.chief_of_staff}
                    {m.chief_of_staff_acting ? " (acting)" : ""}
                  </div>
                </div>

                <div>
                  <div className="text-[13px] text-[var(--text-dim)]">North star</div>
                  <div className="text-[16px] leading-snug text-[var(--text)]">{m.north_star.metric}</div>
                  {now[i] ? (
                    <div className="mt-1 text-[13px] text-[var(--text-dim)]">Now: {now[i]}</div>
                  ) : (
                    <div className="mt-1 text-[13px] text-[#ffb86b]">Not measured yet</div>
                  )}
                  <dl className="mt-4 grid grid-cols-2 gap-x-3 gap-y-3 text-[12px] text-[var(--text-faint)]">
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
