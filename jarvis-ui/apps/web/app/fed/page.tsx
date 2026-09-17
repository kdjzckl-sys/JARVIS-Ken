import { getFed, type CalibrationBin, type Driver, type Score } from "@/lib/fed";

export const dynamic = "force-dynamic";

/**
 * /fed — the FOMC reaction-function engine.
 *
 * Server-rendered from the same loader /api/fed serves, so the first paint is
 * the real number rather than a spinner. Everything on this page is
 * walk-forward: the scorecard is out-of-sample by construction, and the
 * baselines sit next to the model rather than below the fold, because a 75%
 * accuracy headline means nothing until you know the Fed holds 71% of the time.
 */
export default async function FedPage() {
  const d = await getFed();
  const f = d.forecast;

  return (
    <main className="min-h-screen bg-[var(--bg)] text-[var(--text)] px-4 py-8 sm:px-8">
      <div className="mx-auto w-full max-w-5xl">
        <header className="mb-8 flex flex-wrap items-baseline justify-between gap-2 border-b border-[var(--accent-edge)] pb-4">
          <div>
            <h1 className="text-xl font-semibold tracking-wide text-[var(--accent)]">
              FOMC · reaction function
            </h1>
            <p className="mt-1 text-xs text-[var(--text-faint)]">
              Ordered logit on 36 years of decisions · point-in-time data · walk-forward scored
            </p>
          </div>
          <span className="font-mono text-[11px] text-[var(--text-faint)]">
            {new Date(d.asOf).toLocaleString()}
          </span>
        </header>

        {!f ? (
          <Empty message={d.missing ?? "No forecast available."} />
        ) : (
          <>
            {/* ── the call ─────────────────────────────────────────────── */}
            <section className="mb-10">
              <div className="mb-4 flex flex-wrap items-baseline gap-x-4 gap-y-1">
                <h2 className="text-lg text-[var(--text)]">
                  Next meeting{" "}
                  <span className="font-mono text-[var(--accent)]">{f.meeting}</span>
                </h2>
                <span className="text-xs text-[var(--text-dim)]">
                  {f.days_away} days away
                  {f.sep ? " · SEP / projections meeting" : ""}
                </span>
              </div>

              <div className="grid gap-6 md:grid-cols-[1.4fr_1fr]">
                <div className="rounded-lg border border-[var(--accent-edge)] bg-[var(--bg-raised)] p-5">
                  {Object.entries(f.probs).map(([name, p]) => (
                    <ProbBar key={name} name={name} p={p} />
                  ))}
                  <div className="mt-4 flex flex-wrap gap-x-6 gap-y-1 border-t border-[var(--accent-edge)] pt-3 font-mono text-xs">
                    <span>
                      P(cut) <b className="text-[var(--ok)]">{pct(f.p_cut)}</b>
                    </span>
                    <span>
                      P(hold) <b>{pct(f.p_hold)}</b>
                    </span>
                    <span>
                      P(hike) <b className="text-[var(--urgent)]">{pct(f.p_hike)}</b>
                    </span>
                  </div>
                </div>

                <div className="rounded-lg border border-[var(--accent-edge)] bg-[var(--bg-raised)] p-5 font-mono text-sm">
                  <Stat label="current target (upper)" value={`${fx(f.current_target_upper)}%`} />
                  <Stat
                    label="expected move"
                    value={`${f.expected_bp >= 0 ? "+" : ""}${f.expected_bp.toFixed(1)} bp`}
                    tone={f.expected_bp > 2 ? "up" : f.expected_bp < -2 ? "down" : undefined}
                  />
                  <Stat label="implied target" value={`${fx(f.implied_target_upper)}%`} />
                  <p className="mt-4 border-t border-[var(--accent-edge)] pt-3 text-[11px] leading-relaxed text-[var(--text-faint)]">
                    Read the probability, not the argmax. The model&apos;s job is to
                    say 30% when it is 30% — check the calibration table below.
                  </p>
                </div>
              </div>
            </section>

            {/* ── drivers ──────────────────────────────────────────────── */}
            <section className="mb-10 grid gap-6 md:grid-cols-2">
              <DriverList
                title="pushing toward tightening"
                tone="up"
                rows={f.drivers_tightening.slice(0, 6)}
              />
              <DriverList
                title="pushing toward easing"
                tone="down"
                rows={f.drivers_easing.slice(0, 6)}
              />
            </section>

            {/* ── scorecard ────────────────────────────────────────────── */}
            {d.score ? <Scorecard s={d.score} /> : null}
            {d.calibration ? <Calibration bins={d.calibration} /> : null}

            {/* ── history ──────────────────────────────────────────────── */}
            <section className="mb-10">
              <h3 className="mb-3 text-sm uppercase tracking-wider text-[var(--accent-2)]">
                recent decisions
              </h3>
              <div className="overflow-x-auto rounded-lg border border-[var(--accent-edge)]">
                <table className="w-full font-mono text-xs">
                  <tbody>
                    {d.history.slice(0, 14).map((h) => (
                      <tr key={h.date} className="border-b border-[var(--accent-edge)] last:border-0">
                        <td className="px-3 py-2 text-[var(--text-dim)]">{h.date}</td>
                        <td
                          className={`px-3 py-2 text-right ${
                            h.delta_bp > 0
                              ? "text-[var(--urgent)]"
                              : h.delta_bp < 0
                                ? "text-[var(--ok)]"
                                : "text-[var(--text-faint)]"
                          }`}
                        >
                          {h.delta_bp > 0 ? "+" : ""}
                          {h.delta_bp.toFixed(0)}bp
                        </td>
                        <td className="px-3 py-2">{h.label_name}</td>
                        <td className="px-3 py-2 text-right text-[var(--text-dim)]">
                          {h.target_before.toFixed(2)}% → {h.target_after.toFixed(2)}%
                        </td>
                        <td className="px-3 py-2 text-[10px] text-[var(--text-faint)]">
                          {h.scheduled ? "" : "UNSCHEDULED"}
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </section>

            <footer className="border-t border-[var(--accent-edge)] pt-4 text-[11px] leading-relaxed text-[var(--text-faint)]">
              Model trained {f.model.trained.slice(0, 10)} on {f.model.n_meetings} scheduled
              meetings through {f.model.train_to}. No statement language, no dot plot, no fed
              funds futures — the market-expectation columns are Treasury-vs-effective-funds
              spreads standing in for CME pricing. Weakest at turning points, which is where it
              matters most. Not advice; a prior to argue with.
            </footer>
          </>
        )}
      </div>
    </main>
  );
}

/* ── pieces ─────────────────────────────────────────────────────────────── */

function ProbBar({ name, p }: { name: string; p: number }) {
  const tone = name.startsWith("cut")
    ? "var(--ok)"
    : name.startsWith("hike")
      ? "var(--urgent)"
      : "var(--accent-2)";
  return (
    <div className="mb-2 flex items-center gap-3 font-mono text-xs">
      <span className="w-16 shrink-0 text-[var(--text-dim)]">{name}</span>
      <span className="w-12 shrink-0 text-right">{pct(p)}</span>
      <span className="h-2 flex-1 overflow-hidden rounded-sm bg-white/5">
        <span
          className="block h-full rounded-sm"
          style={{ width: `${Math.max(p * 100, 0.6)}%`, background: tone }}
        />
      </span>
    </div>
  );
}

function Stat({ label, value, tone }: { label: string; value: string; tone?: "up" | "down" }) {
  const color =
    tone === "up" ? "text-[var(--urgent)]" : tone === "down" ? "text-[var(--ok)]" : "";
  return (
    <div className="mb-3 flex items-baseline justify-between gap-3">
      <span className="text-[11px] text-[var(--text-faint)]">{label}</span>
      <span className={`text-base ${color}`}>{value}</span>
    </div>
  );
}

function DriverList({
  title,
  tone,
  rows,
}: {
  title: string;
  tone: "up" | "down";
  rows: Driver[];
}) {
  const color = tone === "up" ? "text-[var(--urgent)]" : "text-[var(--ok)]";
  return (
    <div className="rounded-lg border border-[var(--accent-edge)] bg-[var(--bg-raised)] p-5">
      <h3 className={`mb-3 text-xs uppercase tracking-wider ${color}`}>{title}</h3>
      <table className="w-full font-mono text-xs">
        <tbody>
          {rows.map((r) => (
            <tr key={r.feature}>
              <td className="py-1 pr-2 text-[var(--text-dim)]">{r.feature}</td>
              <td className="py-1 pr-2 text-right">{r.value === null ? "n/a" : fx(r.value)}</td>
              <td className={`py-1 text-right ${color}`}>
                {r.contribution > 0 ? "+" : ""}
                {r.contribution.toFixed(2)}
              </td>
            </tr>
          ))}
        </tbody>
      </table>
      <p className="mt-3 text-[10px] text-[var(--text-faint)]">
        contribution = β × standardised value, in latent units
      </p>
    </div>
  );
}

function Scorecard({ s }: { s: Score }) {
  return (
    <section className="mb-10">
      <h3 className="mb-1 text-sm uppercase tracking-wider text-[var(--accent-2)]">
        walk-forward scorecard
      </h3>
      <p className="mb-3 text-[11px] text-[var(--text-faint)]">
        {s.n} meetings, {s.from} → {s.to}. Refit at every step on prior meetings only.
      </p>
      <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-4">
        <Metric label="direction accuracy" value={pct(s.accuracy_direction)} big />
        <Metric label="exact-size accuracy" value={pct(s.accuracy_5class)} big />
        <Metric label="mean |error|" value={`${s.mae_bp.toFixed(1)} bp`} big />
        <Metric label="log loss" value={s.log_loss.toFixed(3)} big />
      </div>
      <div className="mt-3 grid gap-3 sm:grid-cols-3">
        <Metric label="baseline: always hold" value={pct(s.baseline_always_hold)} />
        <Metric label="baseline: market-implied" value={pct(s.baseline_market_direction)} />
        <Metric label="baseline: repeat last" value={pct(s.baseline_persistence)} />
      </div>
      <div className="mt-3 grid gap-3 sm:grid-cols-3">
        <Metric
          label={`when the Fed moved (n=${s.n_moves})`}
          value={pct(s.move_accuracy_direction)}
        />
        <Metric label="…exact size right" value={pct(s.move_accuracy_5class)} />
        <Metric label="false alarms on holds" value={pct(s.false_alarm_rate)} />
      </div>
    </section>
  );
}

function Metric({ label, value, big }: { label: string; value: string; big?: boolean }) {
  return (
    <div className="rounded-lg border border-[var(--accent-edge)] bg-[var(--bg-raised)] px-4 py-3">
      <div className="text-[10px] uppercase tracking-wider text-[var(--text-faint)]">{label}</div>
      <div className={`mt-1 font-mono ${big ? "text-2xl text-[var(--accent)]" : "text-lg"}`}>
        {value}
      </div>
    </div>
  );
}

function Calibration({ bins }: { bins: CalibrationBin[] }) {
  const live = bins.filter((b) => b.n > 0);
  if (!live.length) return null;
  return (
    <section className="mb-10">
      <h3 className="mb-1 text-sm uppercase tracking-wider text-[var(--accent-2)]">
        calibration of P(move)
      </h3>
      <p className="mb-3 text-[11px] text-[var(--text-faint)]">
        When it said 30%, did it happen 30% of the time? This matters more than accuracy.
      </p>
      <div className="overflow-x-auto rounded-lg border border-[var(--accent-edge)]">
        <table className="w-full font-mono text-xs">
          <thead className="text-[var(--text-faint)]">
            <tr className="border-b border-[var(--accent-edge)]">
              <th className="px-3 py-2 text-left font-normal">model said</th>
              <th className="px-3 py-2 text-right font-normal">n</th>
              <th className="px-3 py-2 text-right font-normal">predicted</th>
              <th className="px-3 py-2 text-right font-normal">happened</th>
            </tr>
          </thead>
          <tbody>
            {live.map((b) => (
              <tr key={b.bin} className="border-b border-[var(--accent-edge)] last:border-0">
                <td className="px-3 py-2">{b.bin}</td>
                <td className="px-3 py-2 text-right text-[var(--text-dim)]">{b.n}</td>
                <td className="px-3 py-2 text-right">{pct(b.predicted ?? 0)}</td>
                <td className="px-3 py-2 text-right text-[var(--accent)]">
                  {pct(b.actual ?? 0)}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </section>
  );
}

function Empty({ message }: { message: string }) {
  return (
    <div className="rounded-lg border border-[var(--accent-edge)] bg-[var(--bg-raised)] p-8 text-center">
      <p className="text-sm text-[var(--text-dim)]">{message}</p>
      <code className="mt-3 block font-mono text-xs text-[var(--accent)]">
        cd os/career/fomc &amp;&amp; python cli.py all
      </code>
    </div>
  );
}

const pct = (p: number) => `${(p * 100).toFixed(1)}%`;
const fx = (v: number | null) => (v === null || v === undefined ? "n/a" : v.toFixed(2));
