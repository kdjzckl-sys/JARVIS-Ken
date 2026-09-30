import Link from "next/link";
import { getAllOs, northStarNow } from "@/lib/os";

/**
 * The five operating systems on the home bridge: codename in its accent, the
 * north star and its latest reading, and recent error rate. Each row opens that
 * OS's own bridge (/os/<id>). Server-rendered from the manifests + os/health.py,
 * the same sources the bridges read; Heartbeat refreshes the route every 5 min.
 */
export async function OsSystemsPanel() {
  let views: Awaited<ReturnType<typeof getAllOs>> = [];
  try {
    views = await getAllOs();
  } catch {
    return null;
  }
  const rows = await Promise.all(
    views.map(async (v) => ({ v, now: await northStarNow(v.manifest).catch(() => null) })),
  );

  return (
    <div className="pointer-events-auto flex w-full shrink-0 flex-col">
      <div className="mb-2 flex items-center justify-between">
        <span className="cmd-head flex items-center gap-2">
          <span className="live-dot" /> Systems · OS
        </span>
        <Link
          href="/os"
          className="text-[10px] uppercase tracking-wide2 text-[var(--text-dim)] hover:text-accent"
        >
          all ›
        </Link>
      </div>
      <div className="flex flex-col gap-1.5">
        {rows.map(({ v, now }) => {
          const m = v.manifest;
          const err = v.health ? Math.round(v.health.error_rate_recent * 100) : null;
          return (
            <Link
              key={m.id}
              href={`/os/${m.id}`}
              className="cmd-panel group block px-2.5 py-1.5 transition-colors hover:bg-white/[0.03]"
              title={`${m.identity.codename} bridge -- terminal: ${m.identity.codename.toLowerCase()}`}
            >
              <div className="flex items-baseline justify-between gap-2">
                <span
                  className="text-[11px] font-semibold uppercase tracking-[0.2em]"
                  style={{ color: m.identity.accent, textShadow: `0 0 10px ${m.identity.accent}55` }}
                >
                  {m.identity.codename}
                </span>
                <span className="shrink-0 text-[10px] tabular-nums text-[var(--text-faint)]">
                  {m.chief_of_staff ?? "-"}
                  {err !== null && (
                    <>
                      {" · "}
                      <span style={{ color: err >= 20 ? "#e5484d" : "var(--text-dim)" }}>{err}% err</span>
                    </>
                  )}
                </span>
              </div>
              <div className="mt-0.5 truncate text-[10px] text-[var(--text-dim)]">
                {m.north_star.metric}
              </div>
              <div className="truncate text-[10px] text-[var(--text-faint)] group-hover:text-[var(--text-dim)]">
                {now ?? "not measured yet"}
              </div>
            </Link>
          );
        })}
      </div>
    </div>
  );
}
