import Link from "next/link";
import {
  getAgentsActivity,
  BUSINESS_LABELS,
  BUSINESSES,
} from "@/lib/agentsActivity";

export const dynamic = "force-dynamic";

/**
 * Dashboard index — one tile per business, each showing how many agents are
 * working right now and a count of the roster. Click through to the per-
 * business dashboard.
 */
export default async function DashIndex() {
  const all = await getAgentsActivity();
  const byBiz = BUSINESSES.map((b) => {
    const agents = all.filter((a) => a.business === b);
    return {
      business: b,
      label: BUSINESS_LABELS[b],
      total: agents.length,
      working: agents.filter((a) => a.state === "thinking").length,
    };
  });

  return (
    <main className="flex h-screen w-screen flex-col overflow-hidden">
      <header className="flex items-center justify-between px-8 py-4">
        <h1 className="text-accent text-[18px] font-medium tracking-wide2 uppercase">
          Agent Dashboards
        </h1>
        <Link
          href="/"
          className="text-[12px] uppercase tracking-wide2 text-[var(--text-dim)] hover:text-accent"
        >
          orb ›
        </Link>
      </header>

      <section className="flex-1 px-8">
        <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-4">
          {byBiz.map((b) => (
            <Link
              key={b.business}
              href={`/dash/${b.business}`}
              className="flex flex-col gap-3 rounded-lg border p-5 transition-colors hover:border-accent"
              style={{
                background: "var(--bg-raised)",
                borderColor: "var(--accent-edge)",
              }}
            >
              <span className="text-accent text-[15px] font-medium tracking-wide2 uppercase">
                {b.label}
              </span>
              <span className="text-[12px] text-[var(--text-dim)]">
                {b.total} agents
              </span>
              <span className="text-[12px] text-[var(--text-faint)]">
                {b.working > 0 ? `${b.working} working now` : "all idle"}
              </span>
            </Link>
          ))}
        </div>
      </section>
    </main>
  );
}
