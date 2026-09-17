import Link from "next/link";
import { getDiagnostic } from "@/lib/rates";
import { usd, pct, bp } from "@/lib/ratesView";
import type {
  Assumption,
  Diagnostic,
  Exposure,
  GateView,
  ScenarioRow,
} from "@/lib/ratesView";

export const dynamic = "force-dynamic";

/**
 * /rates — the Rate Exposure Diagnostic, the client-facing surface of the
 * Auctus GaaS built on the FOMC reaction-function engine.
 *
 * WHAT THIS PAGE IS NOT. It is not a Fed forecast. The engine's differential
 * gate is closed — on the 2026-09-17 walk-forward record the free 1y-minus-
 * funds spread calls move direction 91.7% against the engine's 65.3% — so the
 * page leads with exposure, prices the whole distribution, and states the
 * losing comparison on the same screen rather than in a footnote.
 */
export default async function RatesPage({
  searchParams,
}: {
  searchParams: Promise<{ client?: string }>;
}) {
  const { client } = await searchParams;
  let d: Diagnostic | null = null;
  let error: string | null = null;
  try {
    d = await getDiagnostic(client);
  } catch (e) {
    error = e instanceof Error ? e.message : "diagnostic failed";
  }

  return (
    <main className="min-h-screen px-8 py-8">
      <div className="mx-auto max-w-4xl">
        <header className="mb-8 flex items-baseline justify-between">
          <h1 className="text-xl font-semibold tracking-wide text-[var(--accent)]">
            Rate Exposure Diagnostic
            {d && (
              <span className="ml-3 text-[12px] font-normal text-[var(--text-faint)]">
                as of {d.exposure.as_of}
              </span>
            )}
          </h1>
          <Link
            href="/fed"
            className="text-[12px] uppercase tracking-wide2 text-[var(--text-dim)] hover:text-accent"
          >
            the engine ›
          </Link>
        </header>

        {error && (
          <div className="rounded-lg border border-red-500/60 bg-red-950/40 p-4 text-[13px] text-red-100">
            {error}
          </div>
        )}

        {d && (
          <>
            {d.banner && (
              <div className="mb-8 rounded-lg border border-[var(--accent)] bg-[var(--accent-edge)] px-4 py-3 text-[12px] leading-relaxed text-[var(--accent)]">
                {d.banner}
              </div>
            )}

            <Headline e={d.exposure} assumptions={d.assumptions} />
            <Ladder e={d.exposure} unavailable={d.probabilities_unavailable} />
            <Assumed assumptions={d.assumptions} />
            <Flags e={d.exposure} />
            <NotClaimed gate={d.gate} scope={d.scope_note} />
          </>
        )}
      </div>
    </main>
  );
}

function Headline({
  e,
  assumptions,
}: {
  e: Exposure;
  assumptions: Assumption[];
}) {
  // If repricing frequency was never confirmed, exposed_12m is not a measured
  // figure — it is the floating balance with a default of 1.0 applied. Showing
  // it in gold as "what is actually exposed" with no qualifier is the exact
  // display-vs-compute split the seam check exists to catch.
  const repricingAssumed = assumptions.some((a) => a.field === "repricing frequency");
  return (
    <section className="mb-10 grid gap-4 sm:grid-cols-3">
      <Stat label="total debt" value={usd(e.total_debt)} />
      <Stat
        label="floating"
        value={usd(e.floating_debt)}
        note={`${pct(e.floating_share)} of the book`}
      />
      <Stat
        label="repricing inside 12mo"
        value={usd(e.exposed_12m)}
        note={repricingAssumed ? "ASSUMED — see below" : "what is actually exposed"}
        accent
        assumed={repricingAssumed}
      />
    </section>
  );
}

function Stat({
  label,
  value,
  note,
  accent,
  assumed,
}: {
  label: string;
  value: string;
  note?: string;
  accent?: boolean;
  assumed?: boolean;
}) {
  return (
    <div
      className={`rounded-lg border p-4 ${
        assumed
          ? "border-dashed border-red-500/50"
          : "border-[var(--accent-edge)]"
      }`}
    >
      <div className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">
        {label}
      </div>
      <div
        className={`mt-1 text-[22px] font-semibold tabular-nums ${
          accent ? "text-[var(--accent)]" : "text-[var(--text)]"
        }`}
      >
        {value}
      </div>
      {note && (
        <div
          className={`mt-0.5 text-[11px] ${
            assumed ? "text-red-300" : "text-[var(--text-dim)]"
          }`}
        >
          {note}
        </div>
      )}
    </div>
  );
}

function Assumed({ assumptions }: { assumptions: Assumption[] }) {
  if (!assumptions.length) return null;
  return (
    <section className="mb-10">
      <h2 className="mb-1 text-[13px] uppercase tracking-wide2 text-[var(--text-dim)]">
        What we assumed, because your schedule did not say
      </h2>
      <p className="mb-4 text-[11px] text-[var(--text-faint)]">
        Each of these moves the figures above. None of them came from your
        documents.
      </p>
      <div className="rounded-lg border border-dashed border-red-500/40 p-4">
        {assumptions.map((a) => (
          <div
            key={a.field}
            className="mb-4 border-b border-[var(--accent-edge)] pb-3 last:mb-0 last:border-0 last:pb-0"
          >
            <div className="flex flex-wrap items-baseline justify-between gap-2">
              <span className="text-[12px] font-medium text-red-300">
                {a.field}
              </span>
              <span className="text-[10px] text-[var(--text-faint)]">
                {a.n} facilit{a.n > 1 ? "ies" : "y"} · affects {a.affects}
              </span>
            </div>
            <div className="mt-1 text-[12px] text-[var(--text)]">
              We assumed: {a.assumed}
            </div>
            <div className="mt-1 text-[11px] leading-relaxed text-[var(--text-dim)]">
              {a.why}
            </div>
          </div>
        ))}
      </div>
    </section>
  );
}

function Ladder({
  e,
  unavailable,
}: {
  e: Exposure;
  unavailable: string | null;
}) {
  // Bars are scaled to the largest ABSOLUTE cost so a cut and a hike of equal
  // size read as equal, rather than the cut looking smaller because it is
  // negative.
  const max = Math.max(...e.rows.map((r) => Math.abs(r.annual_cost)), 1);
  return (
    <section className="mb-10">
      <h2 className="mb-1 text-[13px] uppercase tracking-wide2 text-[var(--text-dim)]">
        What each outcome costs you, annually
      </h2>
      <p className="mb-4 text-[11px] text-[var(--text-faint)]">
        Every outcome is priced. This is a range you are exposed to, not a
        prediction of which one happens.
      </p>

      <div className="rounded-lg border border-[var(--accent-edge)] p-4">
        {e.rows.map((r) => (
          <Bar key={r.outcome} r={r} max={max} />
        ))}

        <div className="mt-4 flex flex-wrap items-baseline justify-between gap-2 border-t border-[var(--accent-edge)] pt-3">
          <span className="text-[12px] text-[var(--text-dim)]">
            range across the ladder{" "}
            <span className="ml-1 font-semibold tabular-nums text-[var(--accent)]">
              {usd(e.spread)}
            </span>
          </span>
          {e.expected_annual_cost !== null && (
            <span className="text-[12px] text-[var(--text-dim)]">
              probability-weighted{" "}
              <span className="ml-1 font-semibold tabular-nums text-[var(--text)]">
                {usd(e.expected_annual_cost, true)}
              </span>
            </span>
          )}
        </div>

        {unavailable && (
          <p className="mt-3 text-[11px] text-[var(--text-faint)]">
            Probabilities unavailable — {unavailable}. The exposure above does
            not depend on them.
          </p>
        )}
      </div>
    </section>
  );
}

function Bar({ r, max }: { r: ScenarioRow; max: number }) {
  const w = (Math.abs(r.annual_cost) / max) * 100;
  const cut = r.move_bp < 0;
  const zero = r.annual_cost === 0;
  return (
    <div className="flex items-center gap-3 py-1">
      <span className="w-[62px] text-[11px] text-[var(--text-dim)]">
        {r.outcome}
      </span>
      <span className="w-[52px] text-right text-[11px] tabular-nums text-[var(--text-faint)]">
        {bp(r.move_bp)}
      </span>
      <div className="relative h-[16px] flex-1 overflow-hidden rounded-[3px] bg-[var(--accent-edge)]">
        {!zero && (
          <div
            className={`h-full rounded-[3px] ${
              cut ? "bg-[var(--ok)]" : "bg-[var(--accent)]"
            }`}
            style={{ width: `${Math.max(w, 1.5)}%` }}
          />
        )}
      </div>
      <span
        className={`w-[86px] text-right text-[12px] font-medium tabular-nums ${
          zero
            ? "text-[var(--text-faint)]"
            : cut
              ? "text-[var(--ok)]"
              : "text-[var(--accent)]"
        }`}
      >
        {usd(r.annual_cost, true)}
      </span>
      <span className="w-[46px] text-right text-[11px] tabular-nums text-[var(--text-dim)]">
        {r.probability === null ? "—" : pct(r.probability, 1)}
      </span>
    </div>
  );
}

function Flags({ e }: { e: Exposure }) {
  const flags: string[] = [];
  if (e.uncapped_floating) {
    flags.push(
      `${e.uncapped_floating} floating facilit${e.uncapped_floating > 1 ? "ies" : "y"} carr${e.uncapped_floating > 1 ? "y" : "ies"} no cap — the hike column is unbounded for them.`,
    );
  }
  if (e.capped_facilities) {
    flags.push(
      `${e.capped_facilities} facilit${e.capped_facilities > 1 ? "ies are" : "y is"} capped, which is why the worst case is less than a straight ${bp(50)} on the whole floating balance.`,
    );
  }
  if (e.unparsed_count) {
    flags.push(
      `${e.unparsed_count} row${e.unparsed_count > 1 ? "s" : ""} from your schedule could not be parsed and ${e.unparsed_count > 1 ? "are" : "is"} EXCLUDED from every figure above. Not zero — unknown.`,
    );
  }
  if (!flags.length) return null;
  return (
    <section className="mb-10">
      <h2 className="mb-2 text-[13px] uppercase tracking-wide2 text-[var(--text-dim)]">
        What to look at first
      </h2>
      <ul className="rounded-lg border border-[var(--accent-edge)] p-4 text-[12px] leading-relaxed text-[var(--text)]">
        {flags.map((f) => (
          <li key={f} className="mb-1.5 last:mb-0">
            <span className="mr-2 text-[var(--accent)]">·</span>
            {f}
          </li>
        ))}
      </ul>
    </section>
  );
}

function NotClaimed({ gate, scope }: { gate: GateView; scope: string }) {
  return (
    <section className="mb-10">
      <h2 className="mb-2 text-[13px] uppercase tracking-wide2 text-[var(--text-dim)]">
        What we do not claim
      </h2>
      <div className="rounded-lg border border-[var(--accent-edge)] p-4">
        <div className="mb-3 flex items-baseline gap-3">
          <span
            className={`rounded px-2 py-0.5 text-[10px] uppercase tracking-wide2 ${
              gate.open
                ? "bg-[var(--accent-edge)] text-[var(--accent)]"
                : "bg-red-950/50 text-red-300"
            }`}
          >
            differential {gate.open ? "open" : "closed"}
          </span>
          {gate.n_moves !== null && (
            <span className="text-[11px] text-[var(--text-faint)]">
              walk-forward, {gate.n_meetings} meetings · {gate.n_moves} moves ·{" "}
              {gate.scored_from} → {gate.scored_to}
            </span>
          )}
        </div>

        <p className="mb-4 text-[12px] leading-relaxed text-[var(--text)]">
          {gate.reason}
        </p>

        {gate.move_direction !== null && (
          <div className="mb-4 flex max-w-md flex-col gap-1 text-[12px]">
            {/* ONE COLUMN, DESCENDING. In a 2-col grid these read left-to-right,
                so the free signal ended up BESIDE the engine instead of above
                it. The reader should go down the list and see where we place.
                The losing comparison goes first and is the only one emphasised:
                burying it under our own numbers would be the same flattering
                ordering the gate exists to prevent. */}
            <Row
              label="free 1y-minus-fed-funds spread"
              v={gate.curve_on_moves}
              tone="warn"
              note="on moves · costs nothing"
            />
            {/* Descending, so the engine lands where it actually places:
                last. Listing ours above momentum when momentum beats it is the
                same flattering ordering the gate exists to prevent. */}
            <Row label="momentum, on moves" v={gate.momentum_baseline} />
            <Row label="engine, on moves" v={gate.move_direction} />
            <Row
              label="engine, all meetings"
              v={gate.headline_direction}
              dim
              note="mostly measures predicting holds"
            />
            <Row
              label="always-hold"
              v={gate.always_hold}
              dim
              note="proves nothing"
            />
          </div>
        )}

        {gate.caveats.length > 0 && (
          <ul className="border-t border-[var(--accent-edge)] pt-3 text-[11px] leading-relaxed text-[var(--text-dim)]">
            {gate.caveats.map((c) => (
              <li key={c} className="mb-2 last:mb-0">
                {c}
              </li>
            ))}
          </ul>
        )}

        <p className="mt-4 border-t border-[var(--accent-edge)] pt-3 text-[11px] text-[var(--text-faint)]">
          {scope}
        </p>
      </div>
    </section>
  );
}

function Row({
  label,
  v,
  dim,
  note,
  tone,
}: {
  label: string;
  v: number | null;
  dim?: boolean;
  note?: string;
  tone?: "warn";
}) {
  if (v === null) return null;
  const labelTone = tone === "warn"
    ? "text-red-300"
    : dim
      ? "text-[var(--text-faint)]"
      : "text-[var(--text-dim)]";
  const valueTone = tone === "warn"
    ? "font-semibold text-red-300"
    : dim
      ? "text-[var(--text-faint)]"
      : "text-[var(--text)]";
  return (
    <div className="flex items-baseline justify-between gap-2">
      <span className={labelTone}>
        {label}
        {note && (
          <span className="ml-1 text-[10px] text-[var(--text-faint)]">({note})</span>
        )}
      </span>
      <span className={`tabular-nums ${valueTone}`}>{v.toFixed(1)}%</span>
    </div>
  );
}
