"use client";

import { useEffect, useState } from "react";
import type { DecisionValue, EvidenceItem } from "@/lib/network-parse.mjs";
import { researchRefusal } from "@/lib/network-parse.mjs";
import { Badge, Button, Callout, EmptyState, Icon, SectionLabel } from "./ds";
import { CHANNEL_LABEL, laneMeta, whenLabel } from "./lane";
import type { WorkItem } from "./work";

/**
 * THE READING SURFACE — one message, everything needed to judge it, nothing
 * else.
 *
 * The signature of this panel is the EVIDENCE LEDGER directly under the message:
 * the sourced facts extro built the draft from, each with the page it came from
 * and the date it was retrieved. That pairing is the whole argument. A message
 * you cannot audit is a message you should not send, and "the drafts read
 * generic" is not a styling complaint — it is the absence of this column.
 * Reading "Panelist, Women in Wealth, Feb 2026, shu.edu, retrieved 08-10" beside
 * the sentence that cites it is how you tell research from filler in two seconds.
 *
 * When the ledger is thin the verdict controls are not offered. The draft cannot
 * be queued — the API refuses it independently through `researchRefusal`, the
 * same function called here, so the panel and the server can never tell
 * different stories — and what is offered instead is the action that actually
 * applies: send it back.
 *
 * The action bar is PINNED to the bottom of the panel rather than sitting at the
 * end of the scroll. On a contact with a long evidence ledger and a follow-up
 * trigger, the buttons were below the fold, so the primary action on the board
 * was reachable only by scrolling past the thing it acts on.
 */
export function DetailPanel({
  item,
  onDecide,
  pending,
  onOpenContact,
}: {
  item: WorkItem | null;
  onDecide: (slug: string, draftIndex: number, decision: DecisionValue, note: string) => void;
  pending: string | null;
  onOpenContact: (slug: string) => void;
}) {
  const [note, setNote] = useState("");

  // Clear the note when the selection changes — a note typed about one person
  // must never ride along to the next verdict.
  useEffect(() => {
    setNote("");
  }, [item?.id]);

  if (!item) {
    return (
      <div className="flex h-full items-center justify-center">
        <EmptyState title="Nothing selected">
          Pick someone from the queue to read their message and record a verdict.
        </EmptyState>
      </div>
    );
  }

  const c = item.contact;
  const d = item.draft;
  const meta = laneMeta(c.lane);
  const busy = pending === `${c.slug}:${item.draftIndex}`;
  const refusal = d ? researchRefusal(d) : null;
  const late = item.days !== null && item.days < 0;
  const overLimit = d?.limit != null && d.chars > d.limit;

  return (
    <div className="flex h-full min-h-0 flex-col">
      <div className="nx-scroll min-h-0 flex-1 overflow-y-auto px-6 py-5">
        {/* ── who ─────────────────────────────────────────────────────────── */}
        <header>
          <div className="flex flex-wrap items-start justify-between gap-3">
            <div className="min-w-0">
              <h2 className="nx-h2">{c.name}</h2>
              <p className="nx-body mt-1">{c.role || c.gate.seat || "No seat recorded"}</p>
            </div>
            <Button size="sm" variant="secondary" onClick={() => onOpenContact(c.slug)}>
              <Icon name="external" className="!h-3.5 !w-3.5" />
              Open file
            </Button>
          </div>

          <div className="mt-3 flex flex-wrap items-center gap-1.5">
            <Badge>{meta.label}</Badge>
            {c.priority && <Badge>{c.priority} priority</Badge>}
            <Badge tone={late ? "danger" : "neutral"}>
              <Icon name="clock" className="!h-3 !w-3" />
              {c.due.target
                ? `${c.due.target} · ${whenLabel(item.days)}`
                : item.late
                  ? "Past the lane ceiling, nothing logged"
                  : "No touch date set"}
            </Badge>
            <span className="nx-meta">{meta.game}</span>
          </div>
        </header>

        {/* CRM-SPEC constraint 6. Above the message on purpose: it is a
            constraint on what Kenneth may do next, and reading it after
            approving is reading it too late. */}
        {item.collision && (
          <div className="mt-4">
            <Callout tone="warn" title="Both asks are armed">
              <p className="nx-body">
                pirate&apos;s Hall Street Fund ask for this person is{" "}
                <b style={{ color: "var(--nx-fg)" }}>{item.collision.status}</b>
                {item.collision.nextTouch ? ` — ${item.collision.nextTouch}` : " with no next step recorded"}
                , and this 1:1 touch lands inside the collision window. The split is by ask, not by
                person: send one and let the other wait.
              </p>
            </Callout>
          </div>
        )}

        {c.gate.whyThem && (
          <div className="mt-5">
            <SectionLabel>Why them</SectionLabel>
            <p className="nx-body nx-measure mt-1.5">{c.gate.whyThem}</p>
          </div>
        )}

        {/* ── the message ─────────────────────────────────────────────────── */}
        {!d ? (
          <div className="mt-5">
            <SectionLabel>No message</SectionLabel>
            <p className="nx-body nx-measure mt-1.5">
              {c.prose.staging
                ? "The file says why, in its own words:"
                : "The file gives no reason. Either extro owes a draft on its next pass, or this is a touch Kenneth writes himself."}
            </p>
            {c.prose.staging && (
              <p className="nx-body nx-measure mt-2 whitespace-pre-wrap">{c.prose.staging}</p>
            )}
          </div>
        ) : (
          <div className="mt-5">
            <div className="mb-2.5 flex flex-wrap items-baseline justify-between gap-x-4 gap-y-1">
              {/* The draft's heading is PROSE extro wrote and runs to a full
                  sentence. Set as an uppercase eyebrow it became the loudest
                  line on the panel, above the message it was only labelling. */}
              <h3 className="nx-h3">{d.label}</h3>
              <div className="flex items-center gap-2">
                <span className="nx-meta">
                  {CHANNEL_LABEL[d.channel] ?? d.channel}
                  {d.sendDate ? ` · send ${d.sendDate}` : ""}
                </span>
                <Badge tone={overLimit ? "danger" : "neutral"}>
                  <span className="nx-num">
                    {d.chars}
                    {d.limit !== null ? `/${d.limit}` : ""}
                  </span>
                </Badge>
                {/* The file's own count has been wrong before — 12 claimed
                    against 7 real, 2026-07-29. The parsed number is
                    authoritative and the disagreement is stated, not
                    reconciled. */}
                {d.statedChars !== null && d.statedChars !== d.chars && (
                  <Badge tone="warn">File claims {d.statedChars}</Badge>
                )}
              </div>
            </div>

            {d.subject && (
              <p className="nx-body mb-2">
                <span className="nx-label">Subject </span>
                <span style={{ color: "var(--nx-fg)" }}>{d.subject}</span>
              </p>
            )}

            <blockquote className="nx-message">
              {d.body || "(no message body in this draft block)"}
            </blockquote>

            <EvidenceLedger items={d.evidence} groundedBy={d.quality.groundedBy} />

            {/* Sibling drafts already decided. Approving Wood's post-accept DM
                reads differently once her first touch is a yes. */}
            {Object.keys(c.decisions).length > 0 && (
              <p className="nx-meta mt-4">
                Already decided on this contact:{" "}
                {Object.entries(c.decisions)
                  .map(([idx, rec]) => `draft ${idx} ${rec.decision} (${rec.decided_at})`)
                  .join(" · ")}
              </p>
            )}
          </div>
        )}

        {c.prose.followUp && (
          <div className="mt-6">
            <SectionLabel>Follow-up trigger</SectionLabel>
            <p className="nx-meta mt-1">Conditional — not queued here.</p>
            <p className="nx-body nx-measure mt-1.5 whitespace-pre-wrap">{c.prose.followUp}</p>
          </div>
        )}
      </div>

      {/* ── the action bar ───────────────────────────────────────────────── */}
      {d && (
        <div
          className="shrink-0 px-6 py-3"
          style={{ borderTop: "1px solid var(--nx-line-2)", background: "var(--nx-surface)" }}
        >
          {!c.canApprove ? (
            <Callout
              tone="danger"
              role="status"
              title={c.blockedBy ? "Hard-blocked by the file" : "Identity unconfirmed"}
            >
              <p className="nx-body">
                {c.blockedBy
                  ? `The file's own rule bars this touch: ${c.blockedBy}. No verdict is offered here and the API refuses every verdict for this contact.`
                  : `Unresolved gate field(s): ${c.gateMissing.join(", ")}. A contact whose identity is not confirmed gets no approve action at all.`}
              </p>
            </Callout>
          ) : refusal ? (
            <>
              <Callout tone="warn" role="status" title={refusal.headline}>
                <ul className="mt-0.5 space-y-0.5">
                  {refusal.reasons.map((r, i) => (
                    <li key={i} className="nx-body">
                      {r}
                    </li>
                  ))}
                </ul>
              </Callout>
              <div className="mt-3 flex flex-wrap items-center gap-2">
                <input
                  type="text"
                  value={note}
                  onChange={(e) => setNote(e.target.value)}
                  placeholder="What extro should fix (optional)"
                  aria-label={`Note on the ${c.name} draft`}
                  className="nx-input min-w-0 flex-1"
                />
                <Button
                  variant="danger"
                  disabled={busy}
                  onClick={() =>
                    onDecide(c.slug, item.draftIndex, "no", note || `sent back — ${refusal.reasons[0]}`)
                  }
                >
                  {busy ? "…" : "Send back to extro"}
                </Button>
                <Button variant="ghost" disabled={busy} onClick={() => onDecide(c.slug, item.draftIndex, "hold", note)}>
                  Hold
                </Button>
              </div>
            </>
          ) : (
            <>
              {/* Said in Kenneth's words at the moment of the click. The old line
                  named the file the queue lives in, which answers a question he
                  is not asking while deciding whether to message a person. */}
              <p className="nx-meta mb-2">
                Queue it saves this message to send by hand. Nothing goes out from here.
              </p>
              <div className="flex flex-wrap items-center gap-2">
                <input
                  type="text"
                  value={note}
                  onChange={(e) => setNote(e.target.value)}
                  placeholder="Note (optional)"
                  aria-label={`Note on the ${c.name} draft`}
                  className="nx-input min-w-0 flex-1"
                />
                <Button
                  variant="primary"
                  disabled={busy}
                  onClick={() => onDecide(c.slug, item.draftIndex, "yes", note)}
                >
                  <Icon name="check" className="!h-3.5 !w-3.5" />
                  {busy ? "…" : "Queue it"}
                </Button>
                <Button variant="danger" disabled={busy} onClick={() => onDecide(c.slug, item.draftIndex, "no", note)}>
                  Reject
                </Button>
                <Button variant="ghost" disabled={busy} onClick={() => onDecide(c.slug, item.draftIndex, "hold", note)}>
                  Hold
                </Button>
              </div>
            </>
          )}
        </div>
      )}
    </div>
  );
}

/**
 * The evidence ledger. A fixed grid: kind, the fact, the source it came from.
 * Invalid rows keep their place and carry their own problem text — "extro wrote
 * three broken evidence lines" and "extro wrote none" are different failures,
 * and the writer needs to be able to tell which one it made.
 */
function EvidenceLedger({ items, groundedBy }: { items: EvidenceItem[]; groundedBy: string[] }) {
  const valid = items.filter((e) => e.valid).length;
  return (
    <section className="mt-5" aria-label="Research evidence">
      <div className="mb-2 flex items-baseline gap-2">
        <SectionLabel>Evidence</SectionLabel>
        {items.length > 0 && (
          <Badge tone={valid === items.length ? "ok" : "warn"}>
            <span className="nx-num">
              {valid}/{items.length}
            </span>
          </Badge>
        )}
        <span className="nx-meta">the sourced facts this message is built on</span>
      </div>

      {items.length === 0 ? (
        <p className="nx-body">
          None. The draft states no researched fact, so there is nothing here to check it against.
        </p>
      ) : (
        <ul>
          {items.map((e, i) => (
            <li
              key={i}
              className="grid grid-cols-[74px_minmax(0,1fr)] gap-x-3 py-2.5"
              style={{ borderTop: i === 0 ? "none" : "1px solid var(--nx-line)" }}
            >
              <span
                className="nx-label pt-0.5"
                style={{ color: e.valid ? "var(--nx-fg-3)" : "var(--nx-danger)" }}
              >
                {e.kind}
              </span>
              <div className="min-w-0">
                <p className="nx-body" style={{ color: "var(--nx-fg)" }}>
                  {e.fact}
                </p>
                <p className="nx-mono mt-1 break-all">
                  {e.source || "no source given"}
                  {e.retrieved ? ` · retrieved ${e.retrieved}` : ""}
                </p>
                {e.problems.map((p, j) => (
                  <p key={j} className="nx-meta mt-0.5" style={{ color: "var(--nx-danger)" }}>
                    {p}
                  </p>
                ))}
              </div>
            </li>
          ))}
        </ul>
      )}

      {groundedBy.length > 0 && (
        <p className="nx-meta mt-2">The message names: {groundedBy.slice(0, 8).join(", ")}</p>
      )}
    </section>
  );
}
