"use client";

import { useMemo } from "react";
import type { ContactView, NetworkSnapshot } from "@/lib/network";
import { CRM_SOURCE_LABEL, type CrmAssignRequest } from "./ContactDrawer";
import { CRM_IDS, CRM_META, crmLabel } from "./crm";
import { Badge, Button, EmptyState } from "./ds";
import { laneMeta } from "./lane";

/**
 * Unclassified — contacts that belong to no CRM yet, and the one-click way to
 * put each one in a CRM.
 *
 * These are contacts the classifier refused to guess about: a college or
 * faculty contact with no clear founder or finance signal, a conflicting pair of
 * signals, or a `crm:` field holding a value that is not one of the four ids.
 * Leaving them here is the honest default — a wrong CRM puts a person on the
 * wrong worklist under the wrong cadence.
 *
 * Assigning writes `areas/network/crm-overrides.json` and nothing else. The
 * contact file stays extro's.
 *
 * Below the list: every override in force, so a call Kenneth made can be seen
 * and taken back. An override is the only CRM fact on this board that no agent
 * wrote, so it must never be invisible.
 */
export function UnclassifiedView({
  snapshot,
  contacts,
  onOpen,
  onAssign,
  pending,
  disabled,
}: {
  snapshot: NetworkSnapshot;
  contacts: ContactView[];
  onOpen: (slug: string) => void;
  onAssign: (req: CrmAssignRequest) => void;
  pending: string | null;
  disabled: boolean;
}) {
  const overridden = useMemo(
    () => snapshot.contacts.filter((c) => c.crm.source === "override"),
    [snapshot.contacts],
  );
  const { counts, sources, orphanOverrides } = snapshot.crm;
  const total = snapshot.contacts.length;

  return (
    <div className="nx-scroll h-full min-h-0 overflow-y-auto">
      <div className="px-6 py-4" style={{ borderBottom: "1px solid var(--nx-line)" }}>
        <p className="nx-body nx-measure">
          {total} contact files.{" "}
          {CRM_IDS.map((id) => `${CRM_META[id].label} ${counts[id]}`).join(" · ")} ·{" "}
          <b style={{ color: "var(--nx-fg)" }}>unclassified {counts.unclassified}</b>.
        </p>
        <p className="nx-meta mt-1 nx-measure">
          How each was placed: lane {sources.lane} · crm: field {sources.field} · role/firm {sources.content} ·
          your overrides {sources.override} · no rule {sources.none}. Assigning writes{" "}
          <code>crm-overrides.json</code> only — contact files are never edited from here.
          {disabled && " Reassigning is disabled: the override file is unreadable."}
        </p>
        {orphanOverrides.length > 0 && (
          <p className="nx-meta mt-1" style={{ color: "var(--nx-warn)" }}>
            {orphanOverrides.length} override(s) name no contact file (renamed or removed):{" "}
            {orphanOverrides.join(", ")}. Kept, not pruned.
          </p>
        )}
      </div>

      {contacts.length === 0 ? (
        <EmptyState title="Nothing unclassified">Every contact on file is in a CRM.</EmptyState>
      ) : (
        <table className="nx-table">
          <colgroup>
            <col style={{ width: "24%" }} />
            <col />
            <col style={{ width: 380 }} />
          </colgroup>
          <thead>
            <tr>
              <th scope="col">Contact</th>
              <th scope="col">Why unclassified</th>
              <th scope="col">Assign to</th>
            </tr>
          </thead>
          <tbody>
            {contacts.map((c) => {
              const busy = pending === `crm:${c.slug}`;
              return (
                <tr key={c.slug}>
                  <td>
                    <button
                      type="button"
                      onClick={() => onOpen(c.slug)}
                      className="block max-w-full truncate text-left hover:underline"
                      style={{ color: "var(--nx-fg)", fontWeight: 500 }}
                    >
                      {c.name}
                    </button>
                    <span className="nx-meta block truncate">
                      {laneMeta(c.lane).label} · {c.firm || "no firm on file"}
                    </span>
                  </td>
                  <td>
                    <span className="block truncate" title={c.role}>
                      {c.role || "—"}
                    </span>
                    <span className="nx-meta block truncate" title={c.crm.reason}>
                      {c.crm.reason}
                    </span>
                  </td>
                  <td>
                    <div className="flex flex-wrap gap-1.5">
                      {CRM_IDS.map((id) => (
                        <Button
                          key={id}
                          size="sm"
                          variant="secondary"
                          disabled={busy || disabled}
                          onClick={() => onAssign({ slug: c.slug, crm: id })}
                        >
                          {CRM_META[id].label}
                        </Button>
                      ))}
                    </div>
                  </td>
                </tr>
              );
            })}
          </tbody>
        </table>
      )}

      <div
        className="mt-6 flex items-baseline gap-2.5 px-6 py-2.5"
        style={{ background: "var(--nx-raised)", borderBottom: "1px solid var(--nx-line)", borderTop: "1px solid var(--nx-line)" }}
      >
        <h3 className="nx-h3">Your overrides</h3>
        <span className="nx-meta nx-num">{overridden.length}</span>
        <span className="nx-meta">calls you made that outrank the file and the classifier</span>
      </div>
      {overridden.length === 0 ? (
        <EmptyState title="No overrides">Every assignment comes from the files themselves.</EmptyState>
      ) : (
        <table className="nx-table">
          <colgroup>
            <col style={{ width: "24%" }} />
            <col />
            <col style={{ width: 200 }} />
          </colgroup>
          <thead className="sr-only">
            <tr>
              <th scope="col">Contact</th>
              <th scope="col">Assignment</th>
              <th scope="col">Action</th>
            </tr>
          </thead>
          <tbody>
            {overridden.map((c) => (
              <tr key={c.slug}>
                <td>
                  <button
                    type="button"
                    onClick={() => onOpen(c.slug)}
                    className="block max-w-full truncate text-left hover:underline"
                    style={{ color: "var(--nx-fg)", fontWeight: 500 }}
                  >
                    {c.name}
                  </button>
                </td>
                <td>
                  <span className="flex flex-wrap items-center gap-1.5">
                    <Badge tone="accent">{crmLabel(c.crm.primary)}</Badge>
                    <span className="nx-meta truncate">
                      {CRM_SOURCE_LABEL.override} · without it: {crmLabel(c.crm.classifier)}
                    </span>
                  </span>
                </td>
                <td>
                  <Button
                    size="sm"
                    variant="ghost"
                    disabled={pending === `crm:${c.slug}` || disabled}
                    onClick={() => onAssign({ slug: c.slug, clear: true })}
                  >
                    Clear override
                  </Button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </div>
  );
}
