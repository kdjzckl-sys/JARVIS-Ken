"use client";

import { useEffect, useRef } from "react";
import type { ContactView } from "@/lib/network";
import type { ReferralHit } from "@/lib/career-parse.mjs";
import { CRM_IDS, CRM_META, crmLabel, type CrmId } from "./crm";
import { Badge, Button, Icon, SectionLabel } from "./ds";
import { laneMeta } from "./lane";

/** A CRM assignment request — the body of POST /api/network/crm. */
export interface CrmAssignRequest {
  slug: string;
  /** `"unclassified"` holds the contact in no CRM on purpose. */
  crm?: CrmId | "unclassified";
  secondary?: CrmId[];
  /** Delete Kenneth's override; the classifier answers again. */
  clear?: boolean;
}

export const CRM_SOURCE_LABEL: Record<string, string> = {
  override: "set by you",
  field: "from the file's crm: field",
  lane: "from the file's lane",
  content: "inferred from role / firm",
  none: "no rule could place it",
};

/**
 * The whole contact file, as a slide-over.
 *
 * The queue answers "what do I do next"; this answers "who is this and what does
 * the file actually say". It is deliberately near-verbatim — the file is the
 * authority on itself and a paraphrase here would put the board's summary in
 * front of extro's own words.
 *
 * ONE THING HERE IS NOT FROM THE CONTACT FILE: `hunter`. It comes from
 * `areas/career/roles/*.md`, and it is labelled as hunter's, in its own section,
 * because a referral verdict written by the career lane is a claim about a
 * relationship that extro did not make. Its bars are rendered as bars — a rule
 * hunter recorded about a person ("not an Optiver referral and must not be used
 * as one") must never be shown as an opportunity.
 */
export function ContactDrawer({
  contact: c,
  hunter = [],
  onClose,
  onAssign,
  assignPending = false,
  assignDisabled = false,
}: {
  contact: ContactView | null;
  /** Roles hunter named this contact on. Empty for almost everyone. */
  hunter?: ReferralHit[];
  onClose: () => void;
  onAssign?: (req: CrmAssignRequest) => void;
  assignPending?: boolean;
  /** The override store is unreadable — every reassign is refused server-side too. */
  assignDisabled?: boolean;
}) {
  const closeRef = useRef<HTMLButtonElement | null>(null);

  useEffect(() => {
    if (!c) return;
    closeRef.current?.focus();
    const onKey = (e: KeyboardEvent) => {
      if (e.key === "Escape") onClose();
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [c, onClose]);

  if (!c) return null;
  const meta = laneMeta(c.lane);

  return (
    <div className="fixed inset-0 z-50 flex justify-end">
      <button
        type="button"
        aria-label="Close contact file"
        onClick={onClose}
        className="absolute inset-0"
        style={{ background: "rgba(4,5,8,0.6)" }}
      />
      <div
        role="dialog"
        aria-modal="true"
        aria-label={`${c.name} contact file`}
        className="nx-scroll relative h-full w-full max-w-2xl overflow-y-auto px-6 py-5"
        style={{ background: "var(--nx-surface)", borderLeft: "1px solid var(--nx-line-2)" }}
      >
        <header className="flex items-start justify-between gap-6">
          <div className="min-w-0">
            <h2 className="nx-h2">{c.name}</h2>
            <p className="nx-body mt-1">{c.role || c.gate.seat || "No seat recorded"}</p>
            <p className="nx-mono mt-1">{c.slug}.md</p>
          </div>
          {/* Plain element rather than <Button>: this one needs the ref to take
              focus when the drawer opens, which is what makes Escape and the
              tab order behave for a modal. */}
          <button
            ref={closeRef}
            type="button"
            onClick={onClose}
            className="nx-btn shrink-0"
            data-variant="secondary"
            data-size="sm"
          >
            Close
          </button>
        </header>

        <div className="mt-4 flex flex-wrap gap-1.5">
          <Badge tone={c.crm.primary ? "accent" : "warn"}>CRM: {crmLabel(c.crm.primary)}</Badge>
          {c.crm.secondary.map((s) => (
            <Badge key={s}>also {CRM_META[s].label}</Badge>
          ))}
          <Badge>{meta.label}</Badge>
          <Badge>{c.priority || "no"} priority</Badge>
          <Badge>{c.status || "no status"}</Badge>
          <Badge>how met: {c.howMet || "not recorded"}</Badge>
          {c.pirateOverlap && <Badge tone="warn">Fund overlap</Badge>}
          {!c.gateComplete && <Badge tone="danger">Confirm identity</Badge>}
          {c.blockedBy && <Badge tone="danger">Blocked by {c.blockedBy}</Badge>}
          {/* CRM-SPEC constraint 4 — no address is ever invented for a contact. */}
          <Badge>No email on file</Badge>
        </div>

        <section className="mt-5">
          <SectionLabel>Why them</SectionLabel>
          <p className="nx-body mt-1.5">{c.gate.whyThem || "—"}</p>
        </section>

        {onAssign && (
          <CrmSection
            contact={c}
            onAssign={onAssign}
            pending={assignPending}
            disabled={assignDisabled}
          />
        )}

        <dl className="mt-5 grid grid-cols-2 gap-x-6 gap-y-3 sm:grid-cols-3">
          <Meta k="Sourced" v={c.sourced} />
          <Meta k="First touch" v={c.firstTouch || "not yet"} />
          <Meta k="Planned first" v={c.plannedFirstTouch || "—"} />
          <Meta k="Next touch" v={c.nextTouch || "—"} />
          <Meta k="Last touch" v={c.lastTouch || "none logged"} />
          <Meta k="Cadence" v={c.cadence.label} />
        </dl>

        {c.drafts.length > 0 && (
          <section className="mt-6">
            <div className="mb-2 flex items-baseline gap-2">
              <SectionLabel>Messages</SectionLabel>
              <span className="nx-meta nx-num">{c.drafts.length}</span>
              <span className="nx-meta">verbatim, as parsed</span>
            </div>
            <div className="flex flex-col gap-3">
              {c.drafts.map((d) => (
                <div
                  key={d.index}
                  className="px-4 py-3"
                  style={{ border: "1px solid var(--nx-line)", borderRadius: "var(--nx-r)" }}
                >
                  <div className="mb-2 flex flex-wrap items-baseline justify-between gap-x-3 gap-y-1">
                    <span className="nx-h3">{d.label}</span>
                    <span className="flex items-center gap-1.5">
                      {d.retired && <Badge tone="danger">Retired</Badge>}
                      <Badge tone={d.quality.ok ? "ok" : "warn"}>
                        {d.quality.ok ? "Sendable" : "Not ready"}
                      </Badge>
                      <span className="nx-mono">
                        {d.chars}
                        {d.limit !== null ? `/${d.limit}` : ""}
                      </span>
                    </span>
                  </div>
                  <p className="nx-body whitespace-pre-wrap" style={{ color: "var(--nx-fg)" }}>
                    {d.body || "(no message body)"}
                  </p>
                </div>
              ))}
            </div>
          </section>
        )}

        {hunter.length > 0 && (
          <section className="mt-6">
            <div className="mb-2 flex items-baseline gap-2">
              <SectionLabel>Hunter — career board</SectionLabel>
              <span className="nx-meta nx-num">{hunter.length}</span>
              <span className="nx-meta">from areas/career/roles/, not this contact file</span>
            </div>
            <ul className="flex flex-col gap-2.5">
              {hunter.map((h) => (
                <li key={h.slug}>
                  <div className="flex flex-wrap items-baseline gap-x-2.5 gap-y-1">
                    <Badge tone={h.barred ? "danger" : "ok"}>
                      {h.barred ? "Barred as a referral" : "Referral path"}
                    </Badge>
                    <span className="nx-body" style={{ color: "var(--nx-fg)" }}>
                      {h.employer}
                      {h.role ? ` · ${h.role}` : ""}
                    </span>
                    <span className="nx-meta">
                      {h.status}
                      {h.score !== null ? ` · fit ${h.score}` : ""}
                    </span>
                  </div>
                  {h.note && (
                    <p
                      className="nx-body mt-1"
                      style={{ color: h.barred ? "var(--nx-danger)" : "var(--nx-fg-2)" }}
                    >
                      {h.note}
                    </p>
                  )}
                </li>
              ))}
            </ul>
          </section>
        )}

        <Prose label="Why this person matters" text={c.prose.whyMatters} />
        <Prose label="Hard rule" text={c.prose.hardRule} flag />
        <Prose label="Fund overlap" text={c.prose.overlap} />
        <Prose label="Why no message this pass" text={c.prose.staging} />
        <Prose label="Follow-up trigger" text={c.prose.followUp} />
        <Prose label="Cadence" text={c.prose.cadence} />
        <Prose label="Notes" text={c.prose.notes} />

        {c.touchpoints.length > 0 && (
          <section className="mt-6">
            <div className="mb-2 flex items-baseline gap-2">
              <SectionLabel>Touchpoints</SectionLabel>
              <span className="nx-meta nx-num">{c.touchpoints.length}</span>
            </div>
            <ul className="flex flex-col gap-2">
              {c.touchpoints.map((t, i) => (
                <li key={i} className="grid grid-cols-[92px_minmax(0,1fr)] gap-3">
                  <span className="nx-mono">{t.date}</span>
                  <span className="nx-body">{t.text}</span>
                </li>
              ))}
            </ul>
          </section>
        )}

        {c.sourceUrls.length > 0 && (
          <section className="mt-6 pb-4">
            <div className="mb-2 flex items-baseline gap-2">
              <SectionLabel>Source URLs</SectionLabel>
              <span className="nx-meta nx-num">{c.sourceUrls.length}</span>
            </div>
            <ul className="flex flex-col gap-1">
              {c.sourceUrls.map((u, i) => (
                <li key={i} className="nx-mono break-all">
                  {u}
                </li>
              ))}
            </ul>
          </section>
        )}
      </div>
    </div>
  );
}

/**
 * Which CRM this contact is in, why, and the controls to move it.
 *
 * Every control writes `crm-overrides.json` and nothing else. The contact file is
 * extro's; extro writes `crm:` into it the next time it touches this contact,
 * and the override keeps winning until it is cleared here.
 */
function CrmSection({
  contact: c,
  onAssign,
  pending,
  disabled,
}: {
  contact: ContactView;
  onAssign: (req: CrmAssignRequest) => void;
  pending: boolean;
  disabled: boolean;
}) {
  const a = c.crm;
  const off = pending || disabled;
  const toggleSecondary = (id: CrmId) => {
    const next = a.secondary.includes(id) ? a.secondary.filter((s) => s !== id) : [...a.secondary, id];
    onAssign({ slug: c.slug, crm: a.primary ?? "unclassified", secondary: next });
  };
  return (
    <section
      className="mt-5 px-4 py-3"
      style={{ border: "1px solid var(--nx-line)", borderRadius: "var(--nx-r)" }}
      aria-label="CRM assignment"
    >
      <div className="flex flex-wrap items-baseline gap-x-2 gap-y-1">
        <SectionLabel>CRM</SectionLabel>
        <span className="nx-h3">{crmLabel(a.primary)}</span>
        <span className="nx-meta">· {CRM_SOURCE_LABEL[a.source] ?? a.source}</span>
      </div>
      <p className="nx-body mt-1">{a.reason}</p>
      {a.source === "override" && a.classifier !== a.primary && (
        <p className="nx-meta mt-1">
          Without your override: {crmLabel(a.classifier)} — {a.classifierReason}
        </p>
      )}

      <div className="mt-3 flex flex-wrap items-center gap-1.5">
        <span className="nx-meta mr-1">Move to</span>
        {CRM_IDS.map((id) => (
          <Button
            key={id}
            size="sm"
            variant="secondary"
            disabled={off || a.primary === id}
            aria-pressed={a.primary === id}
            onClick={() => onAssign({ slug: c.slug, crm: id })}
          >
            {a.primary === id && <Icon name="check" className="!h-3 !w-3" />}
            {CRM_META[id].label}
          </Button>
        ))}
        {a.primary !== null && (
          <Button size="sm" variant="ghost" disabled={off} onClick={() => onAssign({ slug: c.slug, crm: "unclassified" })}>
            Hold unclassified
          </Button>
        )}
        {a.source === "override" && (
          <Button size="sm" variant="ghost" disabled={off} onClick={() => onAssign({ slug: c.slug, clear: true })}>
            Clear override
          </Button>
        )}
      </div>

      <div className="mt-2 flex flex-wrap items-center gap-1.5">
        <span className="nx-meta mr-1">Also tag</span>
        {CRM_IDS.filter((id) => id !== a.primary).map((id) => {
          const on = a.secondary.includes(id);
          return (
            <Button
              key={id}
              size="sm"
              variant="ghost"
              disabled={off}
              aria-pressed={on}
              onClick={() => toggleSecondary(id)}
              title={on ? `Remove the ${CRM_META[id].label} tag` : `Tag as also relevant to ${CRM_META[id].label}`}
            >
              {on && <Icon name="check" className="!h-3 !w-3" />}
              {CRM_META[id].label}
            </Button>
          );
        })}
      </div>
      <p className="nx-meta mt-2">
        {disabled
          ? "Reassigning is disabled: crm-overrides.json is unreadable."
          : "Writes areas/network/crm-overrides.json only — this contact file is extro's and is never edited from here."}
      </p>
    </section>
  );
}

function Meta({ k, v }: { k: string; v: string }) {
  return (
    <div className="min-w-0">
      <dt className="nx-label">{k}</dt>
      <dd className="nx-mono mt-1" style={{ color: "var(--nx-fg)" }}>
        {v}
      </dd>
    </div>
  );
}

function Prose({ label, text, flag }: { label: string; text: string; flag?: boolean }) {
  if (!text) return null;
  return (
    <section className="mt-6">
      <SectionLabel>{label}</SectionLabel>
      <p
        className="nx-body mt-1.5 whitespace-pre-wrap"
        style={flag ? { color: "var(--nx-danger)" } : undefined}
      >
        {text}
      </p>
    </section>
  );
}
