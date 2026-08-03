"use client";

import type { ReactNode } from "react";

/**
 * Shared shell + small parts for the /network panels. Every colour is an
 * existing Command Bridge token so this route reads as the same cockpit as
 * /pipeline rather than a second design.
 */

export function Panel({
  title,
  count,
  rule,
  right,
  children,
}: {
  title: string;
  /** The number this panel is about — rendered tabular, next to the title. */
  count?: string;
  /** The governing rule or definition, stated plainly under the title. */
  rule?: string;
  right?: ReactNode;
  children: ReactNode;
}) {
  return (
    <section className="cmd-panel p-4">
      <div className="mb-3 flex items-baseline justify-between gap-4">
        <div className="flex items-baseline gap-3">
          <h2 className="cmd-head">{title}</h2>
          {count !== undefined && (
            <span className="text-[13px] font-semibold tabular-nums text-[var(--text)]">{count}</span>
          )}
          {rule && <span className="text-[11px] text-[var(--text-faint)]">{rule}</span>}
        </div>
        {right}
      </div>
      {children}
    </section>
  );
}

/** A small uppercase chip. `tone` picks the status-ramp colour. */
export function Chip({
  children,
  tone = "dim",
  title,
}: {
  children: ReactNode;
  tone?: "dim" | "accent" | "urgent" | "ok" | "steel";
  title?: string;
}) {
  const color = {
    dim: "var(--text-faint)",
    accent: "var(--accent)",
    urgent: "var(--urgent)",
    ok: "var(--ok)",
    steel: "var(--accent-2)",
  }[tone];
  return (
    <span
      title={title}
      className="inline-flex items-center rounded px-1.5 py-0.5 text-[9.5px] font-medium uppercase tracking-wide2 whitespace-nowrap"
      style={{ color, border: `1px solid ${color}`, opacity: 0.9 }}
    >
      {children}
    </span>
  );
}

/**
 * THE SIGNATURE ELEMENT: a contact's age against its lane's cadence ceiling.
 *
 * The CRM README's hardest rule is a ceiling per lane — S&T every 4-8 weeks and
 * never faster, Auctus 2-4 weeks, and so on — and "who has gone quiet" is
 * exactly the question of who has run past it. Rendering that as arithmetic
 * ("sourced 2026-07-28, ceiling 56 days") makes Kenneth do the subtraction on
 * every card. Rendering it as a filled bar makes it a glance: a sliver means
 * freshly sourced, a full coral bar means the ceiling is blown.
 *
 * The bar deliberately does NOT appear for a contact with a touch already
 * logged — the ceiling governs silence, and a logged touch means the clock is
 * a different one.
 */
export function CadenceMeter({
  ageDays,
  ceiling,
  untouched,
}: {
  ageDays: number | null;
  /** null = the lane has no elapsed-time cadence (`work`, `personal`) — no meter. */
  ceiling: number | null;
  untouched: boolean;
}) {
  if (!untouched || ageDays === null || ceiling === null || ceiling <= 0) return null;
  const ratio = Math.max(0, Math.min(1, ageDays / ceiling));
  const past = ageDays > ceiling;
  const near = !past && ratio >= 0.75;
  const color = past ? "var(--urgent)" : near ? "var(--accent)" : "var(--accent-2)";
  return (
    <div className="mt-2">
      <div
        className="h-[2px] w-full overflow-hidden rounded-full"
        style={{ background: "rgba(233,231,225,0.09)" }}
        role="img"
        aria-label={`${ageDays} of ${ceiling} days into the cadence ceiling${past ? ", past ceiling" : ""}`}
      >
        <div
          className="h-full rounded-full transition-[width] duration-500"
          style={{ width: `${Math.max(ratio * 100, 1.5)}%`, background: color }}
        />
      </div>
      <div className="mt-1 text-[9.5px] tabular-nums text-[var(--text-faint)]">
        {ageDays}d untouched / {ceiling}d ceiling
        {past && <span style={{ color: "var(--urgent)" }}> · past ceiling</span>}
      </div>
    </div>
  );
}

/**
 * An empty state that gives direction instead of mood. `needs` is what the
 * source file itself says it requires to stop being empty — quoted, not
 * paraphrased, because the file is the authority on its own blockers.
 */
export function EmptyState({ headline, needs }: { headline: string; needs?: string[] }) {
  return (
    <div
      className="rounded border border-dashed p-4"
      style={{ borderColor: "var(--accent-edge)" }}
    >
      <div className="text-[12px] text-[var(--text-dim)]">{headline}</div>
      {needs && needs.length > 0 && (
        <ul className="mt-2 space-y-1">
          {needs.map((n, i) => (
            <li key={i} className="flex gap-2 text-[11px] text-[var(--text-faint)]">
              <span style={{ color: "var(--accent)" }}>needs</span>
              <span>{n}</span>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}

/** Hard-error banner — a corrupt store is shown, never silently swallowed. */
export function ErrorBanner({ errors }: { errors: string[] }) {
  if (!errors.length) return null;
  return (
    <div
      className="rounded p-3 text-[11px]"
      style={{
        border: "1px solid var(--urgent)",
        background: "rgba(212,105,74,0.08)",
        color: "var(--urgent)",
      }}
      role="alert"
    >
      <div className="mb-1 font-medium uppercase tracking-wide2">Store unreadable — writes are refused</div>
      {errors.map((e, i) => (
        <div key={i} className="font-mono text-[10.5px] leading-relaxed">
          {e}
        </div>
      ))}
    </div>
  );
}
