"use client";

import { useEffect } from "react";
import type { ContactView } from "@/lib/network";
import { Chip } from "./Primitives";
import { CHANNEL_LABEL, laneMeta } from "./lane";

/**
 * The full contact file, read-only.
 *
 * Read-only is not a simplification — it is the contract. `contacts/<slug>.md`
 * is extro's file and a UI write there would collide with the daily pass, so
 * this drawer renders and never edits. Everything shown is parsed from that one
 * file; nothing is composed or inferred.
 */
export function ContactDrawer({
  contact,
  onClose,
}: {
  contact: ContactView | null;
  onClose: () => void;
}) {
  useEffect(() => {
    if (!contact) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key === "Escape") onClose();
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [contact, onClose]);

  if (!contact) return null;
  const c = contact;
  const meta = laneMeta(c.lane);

  return (
    <div className="fixed inset-0 z-50 flex justify-end">
      <button
        type="button"
        aria-label="Close contact"
        onClick={onClose}
        className="absolute inset-0"
        style={{ background: "rgba(5,5,6,0.65)" }}
      />
      <aside
        className="rail-scroll relative h-full w-full max-w-xl overflow-y-auto p-5"
        style={{
          background: "linear-gradient(180deg, rgba(26,27,33,0.97), rgba(12,13,17,0.97))",
          borderLeft: `2px solid ${meta.color}`,
        }}
        aria-label={`${c.name} contact file`}
      >
        <header className="flex items-start justify-between gap-4">
          <div className="min-w-0">
            <h2 className="text-[17px] font-medium text-[var(--text)]">{c.name}</h2>
            <div className="text-[12px] text-[var(--text-dim)]">{c.role}</div>
          </div>
          <button
            type="button"
            onClick={onClose}
            className="shrink-0 text-[11px] uppercase tracking-wide2 text-[var(--text-dim)] hover:text-accent"
          >
            close
          </button>
        </header>

        <div className="mt-3 flex flex-wrap gap-1.5">
          <Chip tone="accent">{meta.label}</Chip>
          <Chip>{c.priority} priority</Chip>
          <Chip>{c.status}</Chip>
          <Chip>how met: {c.howMet}</Chip>
          {c.pirateOverlap && <Chip tone="steel">pirate overlap</Chip>}
          {!c.gateComplete && <Chip tone="urgent">confirm identity</Chip>}
          {c.blockedBy && <Chip tone="urgent">blocked by {c.blockedBy}</Chip>}
          {/* Constraint 4 — no address is ever invented for a contact. */}
          <Chip>no email on file</Chip>
        </div>

        <Field label="Why them">{c.gate.whyThem || "—"}</Field>
        <Field label="Seat">{c.gate.seat || "—"}</Field>
        <Field label="Source">{c.gate.sourceUrl || "—"}</Field>

        <div className="mt-4 grid grid-cols-2 gap-3 text-[11px]">
          <Meta label="sourced" value={c.sourced} />
          <Meta label="first touch" value={c.firstTouch || "not yet"} />
          <Meta label="planned first touch" value={c.plannedFirstTouch || "—"} />
          <Meta label="next touch" value={c.nextTouch || "—"} />
          <Meta label="last touch" value={c.lastTouch || "none logged"} />
          <Meta label="cadence ceiling" value={c.cadence.label} />
        </div>

        {c.drafts.length > 0 && (
          <section className="mt-5">
            <h3 className="cmd-head">Drafts ({c.drafts.length})</h3>
            <div className="mt-2 space-y-3">
              {c.drafts.map((d) => (
                <div
                  key={d.index}
                  className="rounded p-3"
                  style={{ background: "rgba(0,0,0,0.25)", border: "1px solid var(--accent-edge)" }}
                >
                  <div className="flex flex-wrap items-center justify-between gap-2">
                    <span className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">
                      {d.label}
                    </span>
                    <div className="flex gap-1">
                      <Chip tone="steel">{CHANNEL_LABEL[d.channel] ?? d.channel}</Chip>
                      <Chip tone={d.limit !== null && d.chars > d.limit ? "urgent" : "dim"}>
                        {d.chars} chars
                      </Chip>
                      {c.decisions[d.index] && (
                        <Chip tone="ok">{c.decisions[d.index].decision}</Chip>
                      )}
                    </div>
                  </div>
                  {d.channelNote && (
                    <p className="mt-1.5 text-[10.5px] leading-snug text-[var(--text-faint)]">
                      {d.channelNote}
                    </p>
                  )}
                  {d.subject && (
                    <div className="mt-1.5 text-[11px] text-[var(--text-dim)]">
                      <span className="text-[var(--text-faint)]">Subject: </span>
                      {d.subject}
                    </div>
                  )}
                  <blockquote
                    className="mt-2 whitespace-pre-wrap pl-3 text-[12px] leading-relaxed text-[var(--text)]"
                    style={{ borderLeft: "2px solid var(--accent)" }}
                  >
                    {d.body}
                  </blockquote>
                </div>
              ))}
            </div>
          </section>
        )}

        <Prose label="Why this person matters" text={c.prose.whyMatters} />
        <Prose label="Hard rule" text={c.prose.hardRule} tone="urgent" />
        <Prose label="Pirate overlap" text={c.prose.overlap} />
        <Prose label="Why no draft this pass" text={c.prose.staging} />
        <Prose label="Follow-up trigger" text={c.prose.followUp} />
        <Prose label="Cadence" text={c.prose.cadence} />
        <Prose label="Notes" text={c.prose.notes} />

        {c.touchpoints.length > 0 && (
          <section className="mt-5">
            <h3 className="cmd-head">Touchpoints</h3>
            <ul className="mt-2 space-y-1.5">
              {c.touchpoints.map((t, i) => (
                <li key={i} className="text-[11px] leading-snug text-[var(--text-dim)]">
                  {t.text}
                </li>
              ))}
            </ul>
          </section>
        )}

        {c.sourceUrls.length > 0 && (
          <section className="mt-5 pb-4">
            <h3 className="cmd-head">Source URLs</h3>
            <ul className="mt-2 space-y-1">
              {c.sourceUrls.map((u) => (
                <li key={u} className="break-all text-[10.5px] text-[var(--text-faint)]">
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

function Field({ label, children }: { label: string; children: React.ReactNode }) {
  return (
    <div className="mt-4">
      <div className="text-[9.5px] uppercase tracking-wide2 text-[var(--text-faint)]">{label}</div>
      <div className="mt-0.5 text-[11.5px] leading-snug text-[var(--text-dim)]">{children}</div>
    </div>
  );
}

function Meta({ label, value }: { label: string; value: string }) {
  return (
    <div>
      <div className="text-[9.5px] uppercase tracking-wide2 text-[var(--text-faint)]">{label}</div>
      <div className="text-[11.5px] text-[var(--text)]">{value}</div>
    </div>
  );
}

function Prose({ label, text, tone }: { label: string; text: string; tone?: "urgent" }) {
  if (!text) return null;
  return (
    <section className="mt-5">
      <h3 className="cmd-head" style={tone === "urgent" ? { color: "var(--urgent)" } : undefined}>
        {label}
      </h3>
      <p className="mt-1.5 whitespace-pre-wrap text-[11.5px] leading-relaxed text-[var(--text-dim)]">
        {text}
      </p>
    </section>
  );
}
