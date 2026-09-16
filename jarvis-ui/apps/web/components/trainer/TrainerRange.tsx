"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { RepConsole, type Persona } from "./RepConsole";

/**
 * /trainer — the Range. Maverick's live-rep console with the learning layer
 * alongside it.
 *
 * The rails are not decoration. They are there so Kenneth can never practise
 * against a feeling: the drill queue is ranked by what his own tape says he
 * actually hits, and every posterior carries the label that says how much of it
 * is measurement and how much is still the prior. A trainer that hid those
 * labels would let him believe a number built from four reps.
 */

interface Posterior {
  label: string;
  weight: number;
  posterior: number;
  n: number;
  confidence: string;
  trend: number | null;
}
interface DrillRow {
  objection: string;
  priority: number;
  real_count: number;
  handled_posterior: number;
  confidence: string;
  what_it_is: string;
}
interface Learn {
  inputs: { reps: number; real_calls: number; connected_calls: number; logged_calls: number; mined_calls: number };
  posteriors: Record<string, Posterior>;
  focus_dimension: { id: string; label: string; posterior: number; confidence: string };
  drill_queue_mode: string;
  drill_queue: DrillRow[];
  join: { status: string; gate?: { reps: number; reps_required: number; connected_calls: number; calls_required: number }; why?: string };
}
interface State {
  ok: boolean;
  learn: Learn;
  personas: Persona[];
  personaClass: string | null;
  error?: string;
}

const CONF_COLOR: Record<string, string> = {
  prior: "var(--text-faint)",
  "blended-thin": "var(--accent-2)",
  blended: "var(--accent-dim)",
  observed: "var(--ok)",
};

function Panel({ title, children }: { title: string; children: React.ReactNode }) {
  return (
    <div className="rounded-lg border p-4" style={{ borderColor: "var(--accent-edge)" }}>
      <h2 className="mb-2.5 text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">{title}</h2>
      {children}
    </div>
  );
}

export function TrainerRange() {
  const [state, setState] = useState<State | null>(null);
  const [err, setErr] = useState<string | null>(null);

  useEffect(() => {
    let alive = true;
    fetch("/api/trainer/state", { cache: "no-store" })
      .then((r) => r.json())
      .then((j: State) => {
        if (!alive) return;
        if (!j.ok) setErr(j.error ?? "the learning layer did not run");
        else setState(j);
      })
      .catch(() => alive && setErr("could not reach the learning layer"));
    return () => {
      alive = false;
    };
  }, []);

  const learn = state?.learn;
  const i = learn?.inputs;

  return (
    <main className="flex min-h-screen w-screen flex-col overflow-x-hidden">
      <header
        className="flex items-center justify-between border-b px-6 py-3"
        style={{ borderColor: "var(--accent-edge)" }}
      >
        <div className="flex items-baseline gap-3">
          <h1 className="text-accent text-[16px] font-medium uppercase tracking-wide2">Maverick</h1>
          <span className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">The Range</span>
        </div>
        <nav className="flex items-baseline gap-4">
          <Link href="/dial" className="text-[12px] uppercase tracking-wide2 text-[var(--text-dim)] hover:text-accent">
            dial ›
          </Link>
          <Link href="/pipeline" className="text-[12px] uppercase tracking-wide2 text-[var(--text-dim)] hover:text-accent">
            pipeline ›
          </Link>
          <Link href="/dash" className="text-[12px] uppercase tracking-wide2 text-[var(--text-dim)] hover:text-accent">
            dashboards ›
          </Link>
        </nav>
      </header>

      <section className="mx-auto grid w-full max-w-6xl flex-1 grid-cols-1 gap-6 px-6 py-6 lg:grid-cols-[1fr_320px]">
        <div
          className="rounded-lg border p-5"
          style={{ borderColor: "var(--accent-edge)", background: "var(--bg-raised)" }}
        >
          <p className="mb-4 text-[12px] leading-relaxed text-[var(--text-dim)]">
            A live rep against a prospect built from your own tape. They screen, deflect, and hang up the
            way the real ones did. The score is arithmetic, not an opinion — and every rep is logged before
            you see the read.
          </p>
          {err ? (
            <p className="text-[12px] text-[var(--urgent)]">{err}</p>
          ) : state ? (
            <RepConsole personas={state.personas} />
          ) : (
            <p className="text-[12px] text-[var(--text-dim)]">loading the deck…</p>
          )}
        </div>

        <aside className="flex flex-col gap-4">
          {learn && i ? (
            <>
              <Panel title="the tape">
                <div className="flex flex-col gap-1.5 text-[11px] text-[var(--text-dim)]">
                  <div className="flex justify-between">
                    <span>real call outcomes</span>
                    <span className="text-[var(--text)]">{i.real_calls}</span>
                  </div>
                  <div className="flex justify-between">
                    <span>&nbsp;&nbsp;connected</span>
                    <span className="text-[var(--text)]">{i.connected_calls}</span>
                  </div>
                  <div className="flex justify-between">
                    <span>&nbsp;&nbsp;console-logged</span>
                    <span style={{ color: i.logged_calls < 5 ? "var(--urgent)" : "var(--text)" }}>
                      {i.logged_calls}
                    </span>
                  </div>
                  <div className="flex justify-between">
                    <span>&nbsp;&nbsp;recovered from prose</span>
                    <span className="text-[var(--text)]">{i.mined_calls}</span>
                  </div>
                  <div className="mt-1 flex justify-between border-t pt-1.5" style={{ borderColor: "var(--accent-edge)" }}>
                    <span>reps logged</span>
                    <span style={{ color: i.reps === 0 ? "var(--urgent)" : "var(--text)" }}>{i.reps}</span>
                  </div>
                </div>
                {i.logged_calls < 5 ? (
                  <p className="mt-2 text-[10px] leading-relaxed text-[var(--text-faint)]">
                    Most outcomes were recovered from note prose by regex. Dispositioning calls in{" "}
                    <Link href="/dial" className="text-accent">
                      /dial
                    </Link>{" "}
                    makes this exact.
                  </p>
                ) : null}
              </Panel>

              <Panel title={`drill queue — ${learn.drill_queue_mode}`}>
                <ul className="flex flex-col gap-2.5">
                  {learn.drill_queue.slice(0, 5).map((d, n) => (
                    <li key={d.objection} className="flex flex-col gap-0.5">
                      <div className="flex items-baseline justify-between gap-2">
                        <span className="text-[12px] font-medium text-[var(--text)]">
                          {n + 1}. {d.objection}
                        </span>
                        <span
                          className="text-[10px] tabular-nums"
                          style={{ color: d.real_count ? "var(--accent)" : "var(--text-faint)" }}
                        >
                          {d.real_count ? `heard ${d.real_count}×` : "never heard"}
                        </span>
                      </div>
                      <span className="text-[10px] leading-relaxed text-[var(--text-faint)]">{d.what_it_is}</span>
                    </li>
                  ))}
                </ul>
              </Panel>

              <Panel title="where you stand">
                <ul className="flex flex-col gap-2">
                  {Object.entries(learn.posteriors)
                    .sort((a, b) => b[1].weight - a[1].weight)
                    .map(([id, p]) => (
                      <li key={id} className="flex flex-col gap-1">
                        <div className="flex items-baseline justify-between gap-2">
                          <span className="text-[11px] text-[var(--text)]">{p.label}</span>
                          <span className="text-[11px] tabular-nums text-[var(--text-dim)]">
                            {p.posterior.toFixed(2)}
                          </span>
                        </div>
                        <div className="h-1 w-full rounded" style={{ background: "var(--accent-edge)" }}>
                          <div
                            className="h-1 rounded"
                            style={{
                              width: `${Math.round(p.posterior * 100)}%`,
                              background: CONF_COLOR[p.confidence] ?? "var(--accent-2)",
                            }}
                          />
                        </div>
                        <span className="text-[9px] uppercase tracking-wide2" style={{ color: CONF_COLOR[p.confidence] }}>
                          {p.confidence}
                          {p.n ? ` · n=${p.n}` : ""}
                        </span>
                      </li>
                    ))}
                </ul>
                <p className="mt-2.5 text-[10px] leading-relaxed text-[var(--text-faint)]">
                  <span style={{ color: CONF_COLOR.prior }}>prior</span> means no reps yet — the number is
                  the starting assumption, taken from your real tape, not a measurement.
                </p>
              </Panel>

              <Panel title="does practice move the tape?">
                <p
                  className="text-[12px] font-medium"
                  style={{ color: learn.join.status === "MEASURED" ? "var(--ok)" : "var(--text-dim)" }}
                >
                  {learn.join.status}
                </p>
                {learn.join.gate ? (
                  <p className="mt-1 text-[10px] leading-relaxed text-[var(--text-faint)]">
                    reps {learn.join.gate.reps}/{learn.join.gate.reps_required} · connected calls{" "}
                    {learn.join.gate.connected_calls}/{learn.join.gate.calls_required}
                    {learn.join.why ? ` — ${learn.join.why}` : ""}
                  </p>
                ) : null}
              </Panel>
            </>
          ) : null}

          {state?.personaClass ? (
            <p className="text-[10px] leading-relaxed text-[var(--text-faint)]">
              Personas are class {state.personaClass}: built from cohort statistics only. No prospect name,
              company or number is in this lane.
            </p>
          ) : null}
        </aside>
      </section>
    </main>
  );
}
