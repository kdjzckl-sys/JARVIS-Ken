"use client";

import { useMemo, useState } from "react";
import type { ContactView, NetworkSnapshot } from "@/lib/network";
import type { Draft } from "@/lib/network-parse.mjs";
import { CRM_META, crmFunnel, type CrmId } from "./crm";
import { Badge, EmptyState, Icon, type Tone } from "./ds";
import { CHANNEL_LABEL } from "./lane";

/**
 * Drafts — every message on file in ONE CRM, with its verdict state, under the
 * CRM's funnel.
 *
 * The queue shows only what needs a call right now; this is the ledger behind
 * it. It answers "how much has this CRM actually produced, and where is it
 * stuck" — which, for every CRM on this board as of 2026-10-15, is at the send:
 * drafts exist, verdicts are rare, and `sent` has never moved off zero. The
 * funnel says that in numbers rather than letting a long list imply activity.
 *
 * Read-only. Verdicts are recorded in the Queue, where the research gate and the
 * full message sit beside the buttons.
 */

type Status = "awaiting" | "notready" | "locked" | "approved" | "sent" | "declined" | "hold" | "retired";

const STATUS: Record<Status, { label: string; tone: Tone; rank: number }> = {
  awaiting: { label: "Awaiting your call", tone: "accent", rank: 0 },
  notready: { label: "Not ready", tone: "warn", rank: 1 },
  locked: { label: "Locked", tone: "danger", rank: 2 },
  hold: { label: "On hold", tone: "neutral", rank: 3 },
  approved: { label: "Approved · queued", tone: "ok", rank: 4 },
  sent: { label: "Sent", tone: "ok", rank: 5 },
  declined: { label: "Declined", tone: "neutral", rank: 6 },
  retired: { label: "Retired", tone: "neutral", rank: 7 },
};

function statusOf(c: ContactView, d: Draft): Status {
  if (d.retired) return "retired";
  const v = c.decisions[d.index];
  if (v) {
    if (v.decision === "yes") return v.kpi.sent_at ? "sent" : "approved";
    if (v.decision === "no") return "declined";
    return "hold";
  }
  if (!c.canApprove) return "locked";
  if (!d.quality.ok) return "notready";
  return "awaiting";
}

type Filter = "all" | Status;

export function DraftsView({
  snapshot,
  crm,
  onOpen,
}: {
  /** Already scoped to ONE CRM by the shell. */
  snapshot: NetworkSnapshot;
  crm: CrmId;
  onOpen: (slug: string) => void;
}) {
  const [query, setQuery] = useState("");
  const [filter, setFilter] = useState<Filter>("all");
  const funnel = useMemo(() => crmFunnel(snapshot), [snapshot]);
  const contactSlugs = useMemo(() => new Set(snapshot.contacts.map((c) => c.slug)), [snapshot.contacts]);

  const rows = useMemo(() => {
    const all = [...snapshot.contacts, ...snapshot.fundTargets].flatMap((c) =>
      c.drafts.map((d) => ({ c, d, status: statusOf(c, d) })),
    );
    return all.sort(
      (a, b) =>
        STATUS[a.status].rank - STATUS[b.status].rank ||
        (a.d.sendDate || "9999").localeCompare(b.d.sendDate || "9999") ||
        a.c.name.localeCompare(b.c.name),
    );
  }, [snapshot.contacts, snapshot.fundTargets]);

  const byStatus = useMemo(() => {
    const m: Partial<Record<Status, number>> = {};
    for (const r of rows) m[r.status] = (m[r.status] ?? 0) + 1;
    return m;
  }, [rows]);

  const visible = useMemo(() => {
    const q = query.trim().toLowerCase();
    return rows.filter(
      (r) =>
        (filter === "all" || r.status === filter) &&
        (!q ||
          r.c.name.toLowerCase().includes(q) ||
          r.c.firm.toLowerCase().includes(q) ||
          r.d.label.toLowerCase().includes(q)),
    );
  }, [rows, query, filter]);

  const STAGES: { k: string; v: number; hint: string }[] = [
    { k: "People", v: funnel.people, hint: "contact files in this CRM" },
    { k: "Identity confirmed", v: funnel.identityConfirmed, hint: "all five gate fields resolved" },
    { k: "With a message", v: funnel.withMessage, hint: "at least one live draft" },
    { k: "Drafts", v: funnel.drafts, hint: "live drafts (retired excluded)" },
    { k: "Sendable", v: funnel.sendable, hint: "clear the research gate and the identity gate" },
    { k: "Decided", v: funnel.decided, hint: "your verdict recorded" },
    { k: "Approved", v: funnel.approved, hint: "yes — queued as a draft, never sent from here" },
    { k: "Sent", v: funnel.sent, hint: "sent_at stamped in decisions.json" },
    { k: "Replied", v: funnel.replied, hint: "replied_at stamped" },
    { k: "Call booked", v: funnel.booked, hint: "call_booked_at stamped" },
  ];

  return (
    <div className="flex h-full min-h-0 flex-col">
      <div className="shrink-0 px-6 py-4" style={{ borderBottom: "1px solid var(--nx-line)" }}>
        <div className="flex items-baseline gap-2">
          <h2 className="nx-h3">{CRM_META[crm].label} funnel</h2>
          <span className="nx-meta">counted from the files on disk — contact files only</span>
        </div>
        <ol className="mt-3 grid grid-cols-2 gap-2 sm:grid-cols-5 xl:grid-cols-10">
          {STAGES.map((s) => (
            <li
              key={s.k}
              className="px-3 py-2"
              title={s.hint}
              style={{ background: "var(--nx-raised)", borderRadius: "var(--nx-r)" }}
            >
              <div className="nx-label truncate">{s.k}</div>
              <div
                className="nx-num mt-0.5"
                style={{
                  fontSize: 20,
                  fontWeight: 600,
                  color: s.k === "Sent" && s.v === 0 && funnel.drafts > 0 ? "var(--nx-danger)" : "var(--nx-fg)",
                }}
              >
                {s.v}
              </div>
            </li>
          ))}
        </ol>
        {crm === "st" && snapshot.fundTargets.length > 0 && (
          <p className="nx-meta mt-2">
            Hall Street Fund invitations ({snapshot.fundTargets.length} invitees with drafts) are listed below
            but not counted in the funnel — the fund desk carries their own stage funnel.
          </p>
        )}
      </div>

      <div
        className="flex shrink-0 flex-wrap items-center gap-3 px-6 py-3"
        style={{ borderBottom: "1px solid var(--nx-line)" }}
      >
        <span className="nx-meta nx-num">
          {visible.length === rows.length ? rows.length : `${visible.length} of ${rows.length}`} drafts
        </span>
        <label className="nx-meta flex items-center gap-2">
          Show
          <select
            value={filter}
            onChange={(e) => setFilter(e.target.value as Filter)}
            className="nx-input"
            style={{ width: 200 }}
            aria-label="Filter drafts by state"
          >
            <option value="all">All states</option>
            {(Object.keys(STATUS) as Status[]).map((s) => (
              <option key={s} value={s}>
                {STATUS[s].label} ({byStatus[s] ?? 0})
              </option>
            ))}
          </select>
        </label>
        <div className="relative ml-auto min-w-0">
          <span
            className="pointer-events-none absolute left-2.5 top-1/2 -translate-y-1/2"
            style={{ color: "var(--nx-fg-3)" }}
          >
            <Icon name="search" className="!h-3.5 !w-3.5" />
          </span>
          <input
            type="search"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Search drafts"
            aria-label="Search drafts by contact, firm or draft label"
            className="nx-input w-56"
            style={{ paddingLeft: 30 }}
          />
        </div>
      </div>

      <div className="nx-scroll min-h-0 flex-1 overflow-y-auto">
        {rows.length === 0 ? (
          <EmptyState title="No drafts in this CRM">
            extro has not written a message for anyone assigned here yet.
          </EmptyState>
        ) : visible.length === 0 ? (
          <EmptyState title="No matches">No draft matches that search and filter.</EmptyState>
        ) : (
          <table className="nx-table">
            <colgroup>
              <col style={{ width: "24%" }} />
              <col />
              <col style={{ width: 110 }} />
              <col style={{ width: 104 }} />
              <col style={{ width: 170 }} />
            </colgroup>
            <thead>
              <tr>
                <th scope="col">Contact</th>
                <th scope="col">Draft</th>
                <th scope="col">Channel</th>
                <th scope="col">Send date</th>
                <th scope="col">State</th>
              </tr>
            </thead>
            <tbody>
              {visible.map(({ c, d, status }) => (
                <tr key={`${c.slug}:${d.index}`}>
                  <td>
                    {contactSlugs.has(c.slug) ? (
                      <button
                        type="button"
                        onClick={() => onOpen(c.slug)}
                        className="block max-w-full truncate text-left hover:underline"
                        style={{ color: "var(--nx-fg)", fontWeight: 500 }}
                      >
                        {c.name}
                      </button>
                    ) : (
                      <span className="block truncate" style={{ color: "var(--nx-fg)", fontWeight: 500 }}>
                        {c.name}
                      </span>
                    )}
                    <span className="nx-meta block truncate">
                      {c.lane === "fund" ? "Hall Street Fund invitee" : c.firm || "no firm on file"}
                    </span>
                  </td>
                  <td>
                    <span className="block truncate" title={d.label}>
                      {d.label}
                    </span>
                    {status === "notready" && d.quality.reasons[0] && (
                      <span className="nx-meta block truncate" title={d.quality.reasons.join("; ")}>
                        {d.quality.reasons[0]}
                      </span>
                    )}
                    {status === "locked" && (
                      <span className="nx-meta block truncate" title={c.blockedBy || c.gateMissing.join(", ")}>
                        {c.blockedBy ? `blocked by ${c.blockedBy}` : `unresolved: ${c.gateMissing.join(", ")}`}
                      </span>
                    )}
                  </td>
                  <td>
                    <span className="nx-meta">{CHANNEL_LABEL[d.channel] ?? d.channel}</span>
                  </td>
                  <td>
                    <span className="nx-mono">{d.sendDate || "—"}</span>
                  </td>
                  <td>
                    <Badge tone={STATUS[status].tone}>{STATUS[status].label}</Badge>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
      </div>
    </div>
  );
}
