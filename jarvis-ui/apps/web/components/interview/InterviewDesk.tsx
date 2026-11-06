"use client";

import Link from "next/link";
import { InterviewConsole } from "./InterviewConsole";

/**
 * /interview: Belfort's S&T Interview Desk. Sales & Trading prep (not IB): teach first, then quiz on
 * real reported questions, then a full superday. The interactive core is <InterviewConsole/>; the right
 * rail is static reference.
 */

const CANON: { title: string; body: string }[] = [
  { title: "Equity derivatives", body: "the greeks · vol & skew · put-call parity & synthetics · straddles." },
  { title: "Rates", body: "duration, DV01 & convexity · the curve & the Fed · swaps." },
  { title: "Commodities", body: "futures, basis & carry · contango / backwardation · storage." },
  { title: "Cash & delta one", body: "market making & the bid-ask · ETFs, baskets & program trading." },
  { title: "Math & markets", body: "expected value & odds · fast mental math · pitch a trade off today's tape." },
  { title: "Basic technicals", body: "the three statements · EV, multiples & DCF intuition · bond math & time value · options payoffs · macro data · credit spreads & CDS." },
  { title: "Fit", body: "why S&T · sales or trading · why this desk · your story in 90 seconds." },
  { title: "Anything else", body: "type any markets or S&T subject in Learn or Quiz: repo, gamma scalping, basis trades, what moves the 10-year…" },
];

export function InterviewDesk() {
  return (
    <main className="flex min-h-screen w-screen flex-col overflow-x-hidden">
      <header className="flex items-center justify-between border-b px-6 py-3" style={{ borderColor: "var(--accent-edge)" }}>
        <div className="flex items-baseline gap-3">
          <h1 className="text-accent text-[16px] font-medium uppercase tracking-wide2">Belfort</h1>
          <span className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">S&amp;T Interview Desk</span>
        </div>
        <nav className="flex items-baseline gap-4">
          <Link href="/learn" className="text-[12px] uppercase tracking-wide2 text-[var(--text-dim)] hover:text-accent">
            learn ›
          </Link>
          <Link href="/markets" className="text-[12px] uppercase tracking-wide2 text-[var(--text-dim)] hover:text-accent">
            markets ›
          </Link>
          <Link href="/dash" className="text-[12px] uppercase tracking-wide2 text-[var(--text-dim)] hover:text-accent">
            dashboards ›
          </Link>
        </nav>
      </header>

      <section className="mx-auto grid w-full max-w-6xl flex-1 grid-cols-1 gap-6 px-4 py-6 sm:px-6 lg:grid-cols-[1fr_300px]">
        <div className="min-w-0 rounded-lg border p-5" style={{ borderColor: "var(--accent-edge)", background: "var(--bg-raised)" }}>
          <p className="mb-4 text-[12px] leading-relaxed text-[var(--text-dim)]">
            Sales &amp; Trading prep. <span className="text-[var(--text)]">Learn</span> a topic first,{" "}
            <span className="text-[var(--text)]">quiz</span> on real questions desks have been reported asking, and run a{" "}
            <span className="text-[var(--text)]">mock</span> superday when it&apos;s solid. Graded to the desk bar: right, fast, with a view.
          </p>
          <InterviewConsole />
        </div>

        <aside className="flex flex-col gap-4">
          <div className="rounded-lg border p-4" style={{ borderColor: "var(--accent-edge)" }}>
            <h2 className="mb-2 text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">the S&amp;T canon</h2>
            <ul className="flex flex-col gap-3">
              {CANON.map((c) => (
                <li key={c.title} className="flex flex-col gap-0.5">
                  <span className="text-[12px] font-medium text-[var(--text)]">{c.title}</span>
                  <span className="text-[11px] leading-relaxed text-[var(--text-dim)]">{c.body}</span>
                </li>
              ))}
            </ul>
          </div>

          <div className="rounded-lg border p-4" style={{ borderColor: "var(--accent-edge)" }}>
            <h2 className="mb-2 text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">how it works</h2>
            <ul className="flex flex-col gap-2 text-[11px] leading-relaxed text-[var(--text-dim)]">
              <li>
                <span className="text-[var(--text)]">Learn</span>: any topic or anything you type, from scratch or at interview depth.
                The idea, a worked number, how desks use it, how it&apos;s really asked, the trap. Then one check question, coached.
              </li>
              <li>
                <span className="text-[var(--text)]">Quiz</span>: real questions from a 390-question bank, each reported by public
                sources. When the bank has none for a subject, Belfort writes a practice question and labels it. A hint if you&apos;re
                stuck, then a hard grade.
              </li>
              <li>
                <span className="text-[var(--text)]">Your deck</span>: every graded rep is saved. Misses come back tomorrow, and the
                same cards show up in <Link href="/learn" className="text-accent underline">/learn</Link>.
              </li>
              <li>
                <span className="text-[var(--text)]">Mock</span>: five in a row, no feedback until the end, then offer / no-offer.
              </li>
              <li>⌘⏎ / Ctrl+⏎ submits.</li>
            </ul>
          </div>
        </aside>
      </section>
    </main>
  );
}
