"use client";

import { useEffect, useRef } from "react";
import type { ContactView } from "@/lib/network";
import type { ReferralHit } from "@/lib/career-parse.mjs";
import { researchRefusal } from "@/lib/network-parse.mjs";
import { CHANNEL_LABEL, laneMeta } from "./lane";
import { Head, Rule, State } from "./ui";

/**
 * The full contact file, read-only.
 *
 * Read-only is the contract, not a simplification: `contacts/<slug>.md` is
 * extro's file and a UI write there would collide with the daily pass. Everything
 * shown is parsed from that one file; nothing is composed, inferred, or filled in.
 *
 * This is the reference view, not the working view — deciding happens in the
 * worklist. So it carries the whole file (every draft, every prose section, the
 * touchpoint log) rather than the one draft in front of Kenneth.
 *
 * ONE THING HERE IS NOT FROM THE CONTACT FILE: `hunter`. It comes from
 * `areas/career/roles/*.md`, and it is labelled as hunter's, in its own section,
 * for that reason — the rest of this drawer is a promise that everything shown
 * is in the one file named at the top, and quietly mixing a second agent's
 * writing into it would break that promise. It earns its place because a hard
 * rule hunter recorded about a person ("not a resume, an internship request, or
 * a referral ask") is exactly what Kenneth needs before he opens their file to
 * write to them.
 */
export function ContactDrawer({
  contact,
  hunter = [],
  onClose,
}: {
  contact: ContactView | null;
  /** Roles hunter named this contact on. Empty for almost everyone. */
  hunter?: ReferralHit[];
  onClose: () => void;
}) {
  const panelRef = useRef<HTMLElement | null>(null);
  const closeRef = useRef<HTMLButtonElement | null>(null);
  const restoreTo = useRef<Element | null>(null);

  useEffect(() => {
    if (!contact) return;
    restoreTo.current = document.activeElement;
    closeRef.current?.focus();

    const onKey = (e: KeyboardEvent) => {
      if (e.key === "Escape") {
        onClose();
        return;
      }
      // Focus stays inside the drawer while it is open — it covers the board,
      // so tabbing to a control behind it would move focus somewhere invisible.
      if (e.key !== "Tab" || !panelRef.current) return;
      const focusable = panelRef.current.querySelectorAll<HTMLElement>(
        'a[href], button:not([disabled]), input, [tabindex]:not([tabindex="-1"])',
      );
      if (!focusable.length) return;
      const first = focusable[0];
      const last = focusable[focusable.length - 1];
      if (e.shiftKey && document.activeElement === first) {
        e.preventDefault();
        last.focus();
      } else if (!e.shiftKey && document.activeElement === last) {
        e.preventDefault();
        first.focus();
      }
    };
    window.addEventListener("keydown", onKey);
    return () => {
      window.removeEventListener("keydown", onKey);
      (restoreTo.current as HTMLElement | null)?.focus?.();
    };
  }, [contact, onClose]);

  if (!contact) return null;
  const c = contact;
  const meta = laneMeta(c.lane);

  return (
    <div className="nw fixed inset-0 z-50 flex justify-end">
      <button
        type="button"
        aria-label="Close contact file"
        onClick={onClose}
        tabIndex={-1}
        className="absolute inset-0"
        style={{ background: "rgba(5,5,6,0.72)" }}
      />
      <aside
        ref={panelRef}
        role="dialog"
        aria-modal="true"
        aria-label={`${c.name} contact file`}
        className="rail-scroll relative h-full w-full max-w-2xl overflow-y-auto px-6 py-5"
        style={{ background: "#0c0d11", borderLeft: "1px solid var(--nw-rule-strong)" }}
      >
        <header className="flex items-start justify-between gap-6">
          <div className="min-w-0">
            <h2 className="nw-title">{c.name}</h2>
            <p className="nw-body mt-0.5">{c.role || c.gate.seat || "no seat recorded"}</p>
            <p className="nw-meta mt-1" style={{ color: "var(--nw-mute)" }}>
              {c.slug}.md
            </p>
          </div>
          <button
            ref={closeRef}
            type="button"
            onClick={onClose}
            className="nw-btn shrink-0"
          >
            close
          </button>
        </header>

        <div className="mt-3 flex flex-wrap gap-x-4 gap-y-1">
          <State>{meta.label}</State>
          <State>{c.priority || "no"} priority</State>
          <State>{c.status || "no status"}</State>
          <State>how met: {c.howMet || "not recorded"}</State>
          {c.pirateOverlap && <State tone="sel">fund overlap</State>}
          {!c.gateComplete && <State tone="flag">confirm identity</State>}
          {c.blockedBy && <State tone="flag">blocked by {c.blockedBy}</State>}
          {/* Constraint 4 — no address is ever invented for a contact. */}
          <State>no email on file</State>
        </div>

        <div className="mt-5">
          <Rule />
        </div>

        <section className="mt-4">
          <div className="nw-label">why them</div>
          <p className="nw-body mt-1">{c.gate.whyThem || "—"}</p>
        </section>

        <dl className="mt-4 grid grid-cols-2 gap-x-6 gap-y-2 sm:grid-cols-3">
          <Meta k="sourced" v={c.sourced} />
          <Meta k="first touch" v={c.firstTouch || "not yet"} />
          <Meta k="planned first" v={c.plannedFirstTouch || "—"} />
          <Meta k="next touch" v={c.nextTouch || "—"} />
          <Meta k="last touch" v={c.lastTouch || "none logged"} />
          <Meta k="cadence" v={c.cadence.label} />
        </dl>

        {c.drafts.length > 0 && (
          <section className="mt-6">
            <Head label="drafts" count={c.drafts.length} rule="verbatim, as parsed" />
            <div className="space-y-5">
              {c.drafts.map((d) => {
                const refusal = researchRefusal(d);
                const decided = c.decisions[d.index];
                return (
                  <article key={d.index}>
                    <div className="flex flex-wrap items-baseline justify-between gap-x-4 gap-y-1">
                      <span className="nw-label" style={{ color: "var(--nw-ink)" }}>
                        {d.label}
                      </span>
                      <span className="flex flex-wrap items-baseline gap-x-3">
                        <State>{CHANNEL_LABEL[d.channel] ?? d.channel}</State>
                        <span
                          className="nw-meta"
                          style={{
                            color:
                              d.limit !== null && d.chars > d.limit
                                ? "var(--nw-flag)"
                                : "var(--nw-mute)",
                          }}
                        >
                          {d.chars}
                          {d.limit !== null ? `/${d.limit}` : ""}
                        </span>
                        {decided && <State tone="ok">{decided.decision}</State>}
                        {refusal && <State tone="flag">{refusal.code}</State>}
                      </span>
                    </div>
                    {d.subject && (
                      <p className="nw-body mt-1">
                        <span className="nw-label">subject </span>
                        {d.subject}
                      </p>
                    )}
                    <blockquote className="nw-quote mt-1.5">{d.body}</blockquote>
                    {d.evidence.length > 0 && (
                      <ul className="mt-1.5 space-y-1">
                        {d.evidence.map((e, i) => (
                          <li key={i} className="nw-meta" style={{ color: "var(--nw-mute)" }}>
                            <span style={{ color: e.valid ? "var(--nw-dim)" : "var(--nw-flag)" }}>
                              {e.kind}
                            </span>
                            {" — "}
                            {e.fact} — {e.source || "no source"}
                          </li>
                        ))}
                      </ul>
                    )}
                    {refusal && (
                      <p className="nw-meta mt-1.5" style={{ color: "var(--nw-flag)" }}>
                        {refusal.headline}: {refusal.reasons.join("; ")}
                      </p>
                    )}
                  </article>
                );
              })}
            </div>
          </section>
        )}

        {hunter.length > 0 && (
          <section className="mt-6">
            <Head
              label="hunter — career board"
              count={hunter.length}
              rule="from areas/career/roles/, not this contact file"
            />
            <ul className="space-y-2">
              {hunter.map((h) => (
                <li key={h.slug}>
                  <div className="flex flex-wrap items-baseline gap-x-3 gap-y-1">
                    <State tone={h.barred ? "flag" : "ok"}>
                      {h.barred ? "barred as a referral" : "referral path"}
                    </State>
                    <span className="nw-body" style={{ color: "var(--nw-ink)" }}>
                      {h.employer}
                      {h.role ? ` · ${h.role}` : ""}
                    </span>
                    <span className="nw-meta" style={{ color: "var(--nw-mute)" }}>
                      {h.status}
                      {h.score !== null ? ` · fit ${h.score}` : ""}
                    </span>
                  </div>
                  {h.note && (
                    <p
                      className="nw-body mt-0.5"
                      style={{ color: h.barred ? "var(--nw-flag)" : "var(--nw-mute)" }}
                    >
                      {h.note}
                    </p>
                  )}
                </li>
              ))}
            </ul>
          </section>
        )}

        <Prose label="why this person matters" text={c.prose.whyMatters} />
        <Prose label="hard rule" text={c.prose.hardRule} flag />
        <Prose label="fund overlap" text={c.prose.overlap} />
        <Prose label="why no draft this pass" text={c.prose.staging} />
        <Prose label="follow-up trigger" text={c.prose.followUp} />
        <Prose label="cadence" text={c.prose.cadence} />
        <Prose label="notes" text={c.prose.notes} />

        {c.touchpoints.length > 0 && (
          <section className="mt-6">
            <Head label="touchpoints" count={c.touchpoints.length} />
            <ul className="space-y-1.5">
              {c.touchpoints.map((t, i) => (
                <li key={i} className="nw-body">
                  {t.text}
                </li>
              ))}
            </ul>
          </section>
        )}

        {c.sourceUrls.length > 0 && (
          <section className="mt-6">
            <Head label="source urls" count={c.sourceUrls.length} />
            <ul className="space-y-1">
              {c.sourceUrls.map((u) => (
                <li key={u} className="nw-meta break-all" style={{ color: "var(--nw-mute)" }}>
                  {u}
                </li>
              ))}
            </ul>
          </section>
        )}
      </aside>
    </div>
  );
}

function Meta({ k, v }: { k: string; v: string }) {
  return (
    <div>
      <dt className="nw-label">{k}</dt>
      <dd className="nw-meta mt-0.5" style={{ color: "var(--nw-ink)" }}>
        {v}
      </dd>
    </div>
  );
}

function Prose({ label, text, flag }: { label: string; text: string; flag?: boolean }) {
  if (!text) return null;
  return (
    <section className="mt-6">
      <div className="nw-label" style={flag ? { color: "var(--nw-flag)" } : undefined}>
        {label}
      </div>
      <p className="nw-body mt-1 whitespace-pre-wrap">{text}</p>
    </section>
  );
}
