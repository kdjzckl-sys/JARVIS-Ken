"use client";

import Link from "next/link";
import { InterviewConsole } from "./InterviewConsole";

/**
 * /interview — Jordan Belfort's Interview Desk. A standalone dashboard for IB
 * interview prep, separate from the markets terminal. Belfort drills the full
 * canon and grades to the desk bar; the interactive core is <InterviewConsole/>.
 * The right rail is static reference — what he drills and how the two modes work.
 */

const CANON: { title: string; body: string }[] = [
  { title: "Technicals", body: "3-statement linkage · DCF & WACC · comps / precedents · EV vs equity · accretion / dilution · LBO & the paper LBO." },
  { title: "Fit / behavioral", body: "the 90-second story · why banking · why this group · strengths & weaknesses · deal talk." },
  { title: "Brainteasers", body: "probability & logic teasers · quick valuation / percentage mental math · composure under fire." },
  { title: "Markets", body: "why rates are moving · pitch me a stock · what's moving today — grounded in the live tape." },
];

export function InterviewDesk() {
  return (
    <main className="flex min-h-screen w-screen flex-col overflow-x-hidden">
      <header
        className="flex items-center justify-between border-b px-6 py-3"
        style={{ borderColor: "var(--accent-edge)" }}
      >
        <div className="flex items-baseline gap-3">
          <h1 className="text-accent text-[16px] font-medium uppercase tracking-wide2">Jordan Belfort</h1>
          <span className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">Interview Desk</span>
        </div>
        <nav className="flex items-baseline gap-4">
          <Link href="/markets" className="text-[12px] uppercase tracking-wide2 text-[var(--text-dim)] hover:text-accent">
            markets ›
          </Link>
          <Link href="/dash" className="text-[12px] uppercase tracking-wide2 text-[var(--text-dim)] hover:text-accent">
            dashboards ›
          </Link>
          <Link href="/" className="text-[12px] uppercase tracking-wide2 text-[var(--text-dim)] hover:text-accent">
            orb ›
          </Link>
        </nav>
      </header>

      <section className="mx-auto grid w-full max-w-6xl flex-1 grid-cols-1 gap-6 px-6 py-6 lg:grid-cols-[1fr_300px]">
        {/* The console */}
        <div
          className="rounded-lg border p-5"
          style={{ borderColor: "var(--accent-edge)", background: "var(--bg-raised)" }}
        >
          <p className="mb-4 text-[12px] leading-relaxed text-[var(--text-dim)]">
            The Wolf grades to a real superday — technically right <em>and</em> sold with conviction. Drill one rep at a
            time, or run a full mock interview and get a hire / no-hire debrief at the end.
          </p>
          <InterviewConsole />
        </div>

        {/* Reference rail */}
        <aside className="flex flex-col gap-4">
          <div
            className="rounded-lg border p-4"
            style={{ borderColor: "var(--accent-edge)" }}
          >
            <h2 className="mb-2 text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">the canon</h2>
            <ul className="flex flex-col gap-3">
              {CANON.map((c) => (
                <li key={c.title} className="flex flex-col gap-0.5">
                  <span className="text-[12px] font-medium text-[var(--text)]">{c.title}</span>
                  <span className="text-[11px] leading-relaxed text-[var(--text-dim)]">{c.body}</span>
                </li>
              ))}
            </ul>
          </div>

          <div
            className="rounded-lg border p-4"
            style={{ borderColor: "var(--accent-edge)" }}
          >
            <h2 className="mb-2 text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">how it works</h2>
            <ul className="flex flex-col gap-2 text-[11px] leading-relaxed text-[var(--text-dim)]">
              <li>
                <span className="text-[var(--text)]">Drill</span> — one question, you answer, hard grade with the model
                answer and the follow-up.
              </li>
              <li>
                <span className="text-[var(--text)]">Mock</span> — five in a row, no feedback until the end, then the
                scored debrief.
              </li>
              <li>⌘⏎ / Ctrl+⏎ submits your answer.</li>
            </ul>
          </div>
        </aside>
      </section>
    </main>
  );
}
