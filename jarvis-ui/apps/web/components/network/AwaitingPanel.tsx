"use client";

import { useState } from "react";
import type { ContactView } from "@/lib/network";
import type { DecisionValue } from "@/lib/network-parse.mjs";
import { Chip, EmptyState, Panel } from "./Primitives";
import { CHANNEL_LABEL, laneMeta } from "./lane";

/**
 * PANEL 2 — Awaiting decision. One card per undecided `## Draft`.
 *
 * The card shows the draft VERBATIM, because Kenneth is approving the exact text
 * that gets queued — not a summary of it. Alongside it: the parsed character
 * count (never the file's claimed one, which has been wrong before), the
 * why-them line that justifies the person existing, and the source URL that
 * proves it.
 *
 * Yes queues the draft. It does not send it. Nothing on this surface sends.
 */
export function AwaitingPanel({
  items,
  onDecide,
  pending,
}: {
  items: { contact: ContactView; draftIndex: number }[];
  onDecide: (slug: string, draftIndex: number, decision: DecisionValue, note: string) => void;
  pending: string | null;
}) {
  const [notes, setNotes] = useState<Record<string, string>>({});

  return (
    <Panel
      title="Awaiting decision"
      count={String(items.length)}
      rule="yes queues a draft for manual send — it never sends"
    >
      {items.length === 0 ? (
        <EmptyState headline="Every parsed draft has a decision. New ones appear when extro's next pass writes them." />
      ) : (
        <div className="grid gap-3 xl:grid-cols-2">
          {items.map(({ contact: c, draftIndex }) => {
            const draft = c.drafts.find((d) => d.index === draftIndex);
            if (!draft) return null;
            const key = `${c.slug}:${draftIndex}`;
            const meta = laneMeta(c.lane);
            const overLimit = draft.limit !== null && draft.chars > draft.limit;
            const countMismatch =
              draft.statedChars !== null && draft.statedChars !== draft.chars;
            const busy = pending === key;

            return (
              <article
                key={key}
                className="rounded p-3"
                style={{
                  background: "var(--bg-raised)",
                  border: "1px solid var(--accent-edge)",
                  borderLeft: `2px solid ${meta.color}`,
                }}
              >
                <header className="flex items-start justify-between gap-3">
                  <div className="min-w-0">
                    <div className="text-[13px] font-medium text-[var(--text)]">{c.name}</div>
                    <div className="truncate text-[11px] text-[var(--text-dim)]">{c.role}</div>
                  </div>
                  <div className="flex shrink-0 flex-wrap justify-end gap-1">
                    <Chip tone="steel">{CHANNEL_LABEL[draft.channel] ?? draft.channel}</Chip>
                    {/* Hard constraint 4: no email address is ever invented. No
                        contact file records one, so the UI says so out loud. */}
                    <Chip>no email on file</Chip>
                    {draft.sendDate && <Chip tone="accent">send {draft.sendDate}</Chip>}
                  </div>
                </header>

                {c.gate.whyThem && (
                  <p className="mt-2 text-[11px] leading-snug text-[var(--text-dim)]">
                    {c.gate.whyThem}
                  </p>
                )}

                <div className="mt-2 text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">
                  {draft.label}
                </div>

                {draft.subject && (
                  <div className="mt-1.5 text-[11px] text-[var(--text-dim)]">
                    <span className="text-[var(--text-faint)]">Subject: </span>
                    {draft.subject}
                  </div>
                )}

                <blockquote
                  className="mt-2 whitespace-pre-wrap py-1 pl-3 text-[12px] leading-relaxed text-[var(--text)]"
                  style={{ borderLeft: "2px solid var(--accent)" }}
                >
                  {draft.body || "(no message body in this draft block)"}
                </blockquote>

                <div className="mt-2 flex flex-wrap items-center gap-1.5">
                  <Chip tone={overLimit ? "urgent" : "dim"}>
                    {draft.chars} chars{draft.limit !== null ? ` / ${draft.limit} limit` : ""}
                  </Chip>
                  {countMismatch && (
                    <Chip
                      tone="urgent"
                      title="The file claims a different length than the parsed message. The parsed count is authoritative."
                    >
                      file claims {draft.statedChars}
                    </Chip>
                  )}
                  {c.gate.sourceUrl && (
                    <span className="truncate text-[10px] text-[var(--text-faint)]" title={c.gate.sourceUrl}>
                      src {c.gate.sourceUrl}
                    </span>
                  )}
                </div>

                {/* CRM-SPEC hard constraint 5: an unresolved gate field or a
                    hard block means NO approve action at all — not a disabled
                    button, no action. The API refuses these independently. */}
                {!c.canApprove ? (
                  <div
                    className="mt-3 rounded p-2 text-[11px]"
                    style={{ border: "1px solid var(--urgent)", color: "var(--urgent)" }}
                  >
                    <Chip tone="urgent">{c.blockedBy ? "blocked" : "confirm identity"}</Chip>
                    <span className="ml-2">
                      {c.blockedBy
                        ? `Hard-blocked behind ${c.blockedBy}. No approve action.`
                        : `Unresolved gate field(s): ${c.gateMissing.join(", ")}. No approve action.`}
                    </span>
                  </div>
                ) : (
                  <div className="mt-3 flex flex-wrap items-center gap-2">
                    <input
                      type="text"
                      value={notes[key] ?? ""}
                      onChange={(e) => setNotes((n) => ({ ...n, [key]: e.target.value }))}
                      placeholder="note (optional)"
                      aria-label={`Note on the ${c.name} draft`}
                      className="min-w-0 flex-1 rounded px-2 py-1 text-[11px] outline-none"
                      style={{
                        background: "rgba(0,0,0,0.25)",
                        border: "1px solid var(--accent-edge)",
                        color: "var(--text)",
                      }}
                    />
                    <div className="flex gap-1">
                      <DecideButton
                        label="Yes"
                        tone="var(--ok)"
                        busy={busy}
                        title="Queue this draft for manual send"
                        onClick={() => onDecide(c.slug, draftIndex, "yes", notes[key] ?? "")}
                      />
                      <DecideButton
                        label="No"
                        tone="var(--urgent)"
                        busy={busy}
                        title="Reject this draft"
                        onClick={() => onDecide(c.slug, draftIndex, "no", notes[key] ?? "")}
                      />
                      <DecideButton
                        label="Hold"
                        tone="var(--accent-2)"
                        busy={busy}
                        title="Park this draft without rejecting it"
                        onClick={() => onDecide(c.slug, draftIndex, "hold", notes[key] ?? "")}
                      />
                    </div>
                  </div>
                )}

                {/* Sibling drafts already decided. The card's own draft is by
                    definition undecided (that is why it is here), so what's
                    useful is the rest of the contact's thread — approving Wood's
                    post-accept DM reads differently once her first touch is a
                    yes. Per-draft keys are what make this showable at all. */}
                {Object.keys(c.decisions).length > 0 && (
                  <div className="mt-2 text-[10px] text-[var(--text-faint)]">
                    already decided on this contact:{" "}
                    {Object.entries(c.decisions)
                      .map(([idx, rec]) => `draft ${idx} — ${rec.decision} (${rec.decided_at})`)
                      .join(" · ")}
                  </div>
                )}
              </article>
            );
          })}
        </div>
      )}
    </Panel>
  );
}

function DecideButton({
  label,
  tone,
  busy,
  title,
  onClick,
}: {
  label: string;
  tone: string;
  busy: boolean;
  title: string;
  onClick: () => void;
}) {
  return (
    <button
      type="button"
      onClick={onClick}
      disabled={busy}
      title={title}
      className="rounded px-3 py-1 text-[11px] font-medium uppercase tracking-wide2 transition-colors disabled:opacity-40"
      style={{ color: tone, border: `1px solid ${tone}`, background: "transparent" }}
    >
      {busy ? "…" : label}
    </button>
  );
}
