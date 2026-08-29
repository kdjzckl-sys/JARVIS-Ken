"use client";

import { useEffect, useState } from "react";
import type { DecisionValue, EvidenceItem } from "@/lib/network-parse.mjs";
import { researchRefusal } from "@/lib/network-parse.mjs";
import { CHANNEL_LABEL, laneMeta, whenLabel } from "./lane";
import { Empty, Head, Rule, State } from "./ui";
import type { WorkItem } from "./work";

/**
 * THE READING SURFACE — one draft, everything needed to judge it, nothing else.
 *
 * The signature of this board is the EVIDENCE LEDGER directly under the message:
 * the sourced facts extro built the draft from, each with the page it came from
 * and the date it was retrieved. That pairing is the whole argument of the
 * redesign. A message you cannot audit is a message you should not send, and
 * Kenneth's complaint — that the drafts read generic — is not a styling problem,
 * it is the absence of this column. Reading "Spoke on the Women in Wealth panel,
 * Feb 2026, shu.edu, retrieved 07-28" next to the sentence that cites it is how
 * you tell research from filler in two seconds.
 *
 * When the ledger is thin, the verdict controls are not here. The draft cannot be
 * queued — the API refuses it independently (`researchRefusal`, the same function
 * called here, so the board and the server cannot tell different stories) — and
 * what is offered instead is the action that actually applies: send it back.
 */
export function DraftPane({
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

  // The note belongs to the draft being read, not to the pane. Clearing it on
  // selection change stops a note typed about one person being submitted against
  // the next one.
  useEffect(() => {
    setNote("");
  }, [item?.id]);

  if (!item) {
    return (
      <div className="px-5 pt-1">
        <Head label="draft" />
        <Empty>Select a row to read the draft and the research behind it.</Empty>
      </div>
    );
  }

  const c = item.contact;
  const d = item.draft;
  const meta = laneMeta(c.lane);
  const busy = pending === `${c.slug}:${item.draftIndex}`;
  const refusal = d ? researchRefusal(d) : null;
  const late = item.days !== null && item.days < 0;

  return (
    <div className="rail-scroll h-full overflow-y-auto px-5 pt-1 pb-8">
      {/* ── who ────────────────────────────────────────────────────────── */}
      <header>
        <div className="flex flex-wrap items-baseline justify-between gap-x-4 gap-y-1">
          <h2 className="nw-title">{c.name}</h2>
          <button
            type="button"
            onClick={() => onOpenContact(c.slug)}
            className="nw-label hover:text-[var(--nw-ink)]"
            style={{ color: "var(--nw-mute)" }}
          >
            full file ›
          </button>
        </div>
        <p className="nw-body mt-0.5">{c.role || c.gate.seat || "no seat recorded"}</p>

        <div className="mt-2 flex flex-wrap items-baseline gap-x-4 gap-y-1">
          <State>{meta.label}</State>
          <State>{c.priority || "no"} priority</State>
          <span className="nw-meta" style={{ color: late ? "var(--nw-flag)" : "var(--nw-mute)" }}>
            {c.due.target
              ? `${c.due.target} · ${whenLabel(item.days)}`
              : item.late
                ? "past the lane ceiling, nothing logged"
                : "no touch date set"}
          </span>
          <span className="nw-meta" style={{ color: "var(--nw-mute)" }}>
            {meta.game}
          </span>
        </div>
      </header>

      {/* CRM-SPEC constraint 6. Placed above the draft on purpose: it is a
          constraint on what Kenneth may do next, and reading it after approving
          is reading it too late. */}
      {item.collision && (
        <div
          className="mt-3 px-3 py-2"
          style={{ borderLeft: "2px solid var(--nw-flag)", background: "rgba(212,105,74,0.06)" }}
        >
          <div className="nw-label" style={{ color: "var(--nw-flag)" }}>
            both asks armed
          </div>
          <p className="nw-body mt-1">
            pirate&apos;s Hall Street Fund ask for this person is <b>{item.collision.status}</b>{" "}
            {item.collision.nextTouch ? `— ${item.collision.nextTouch}` : "with no next step recorded"}
            , and this 1:1 touch lands within the collision window. The split is by ask, not by
            person: send one, and let the other wait.
          </p>
        </div>
      )}

      {c.gate.whyThem && (
        <div className="mt-4">
          <div className="nw-label">why them</div>
          <p className="nw-body mt-1 max-w-[72ch]">{c.gate.whyThem}</p>
        </div>
      )}

      <div className="mt-4">
        <Rule />
      </div>

      {/* ── the draft ──────────────────────────────────────────────────── */}
      {!d ? (
        <div className="mt-3">
          <Head label="no draft" rule="extro has not written a message for this touch" />
          <Empty>
            {c.prose.staging
              ? "The file says why, in its own words:"
              : "The file gives no reason. Either extro owes a draft on its next pass, or this touch is one Kenneth writes himself."}
          </Empty>
          {c.prose.staging && (
            <p className="nw-body max-w-[72ch] whitespace-pre-wrap">{c.prose.staging}</p>
          )}
        </div>
      ) : (
        <div className="mt-3">
          <Head
            plain
            label={d.label}
            rule={`${CHANNEL_LABEL[d.channel] ?? d.channel}${d.sendDate ? ` · send ${d.sendDate}` : ""}`}
            right={
              <span
                className="nw-meta"
                style={{
                  color:
                    d.limit !== null && d.chars > d.limit ? "var(--nw-flag)" : "var(--nw-mute)",
                }}
              >
                {d.chars}
                {d.limit !== null ? `/${d.limit}` : ""} chars
                {/* The file's own count has been wrong before (12 claimed vs 7
                    real, 2026-07-29). The parsed number is authoritative and the
                    disagreement is stated rather than reconciled. */}
                {d.statedChars !== null && d.statedChars !== d.chars
                  ? ` · file claims ${d.statedChars}`
                  : ""}
              </span>
            }
          />

          {d.subject && (
            <div className="mb-2">
              <span className="nw-label">subject </span>
              <span className="nw-body" style={{ color: "var(--nw-ink)" }}>
                {d.subject}
              </span>
            </div>
          )}

          <blockquote className="nw-quote">
            {d.body || "(no message body in this draft block)"}
          </blockquote>

          <EvidenceLedger items={d.evidence} groundedBy={d.quality.groundedBy} />

          {/* ── the verdict ───────────────────────────────────────────── */}
          <div className="mt-5">
            <Rule strong />
          </div>

          {!c.canApprove ? (
            <Blocked
              headline={c.blockedBy ? "hard-blocked" : "identity unconfirmed"}
              reasons={[
                c.blockedBy
                  ? `The file's own rule bars this touch: ${c.blockedBy}. No verdict is offered here and the API refuses every verdict for this contact.`
                  : `Unresolved gate field(s): ${c.gateMissing.join(", ")}. A contact whose identity is not confirmed gets no approve action at all.`,
              ]}
            />
          ) : refusal ? (
            <>
              <Blocked headline={refusal.headline} reasons={refusal.reasons} />
              <div className="mt-3 flex flex-wrap items-center gap-2">
                <input
                  type="text"
                  value={note}
                  onChange={(e) => setNote(e.target.value)}
                  placeholder="what extro should fix (optional)"
                  aria-label={`Note on the ${c.name} draft`}
                  className="nw-input min-w-0 flex-1"
                />
                <button
                  type="button"
                  className="nw-btn"
                  data-tone="stop"
                  disabled={busy}
                  onClick={() =>
                    onDecide(
                      c.slug,
                      item.draftIndex,
                      "no",
                      note || `sent back — ${refusal.reasons[0]}`,
                    )
                  }
                >
                  {busy ? "…" : "send back to extro"}
                </button>
                <button
                  type="button"
                  className="nw-btn"
                  disabled={busy}
                  onClick={() => onDecide(c.slug, item.draftIndex, "hold", note)}
                >
                  hold
                </button>
              </div>
            </>
          ) : (
            <div className="mt-3">
              {/* Said in Kenneth's words, at the moment of the click, and not
                  in caps. The old line named the file the queue lives in, which
                  answers a question he is not asking while deciding whether to
                  send a message to a person. */}
              <div className="nw-body mb-2" style={{ color: "var(--nw-mute)" }}>
                Queue it saves this message to send by hand. Nothing goes out from here.
              </div>
              <div className="flex flex-wrap items-center gap-2">
                <input
                  type="text"
                  value={note}
                  onChange={(e) => setNote(e.target.value)}
                  placeholder="note (optional)"
                  aria-label={`Note on the ${c.name} draft`}
                  className="nw-input min-w-0 flex-1"
                />
                <button
                  type="button"
                  className="nw-btn"
                  data-tone="go"
                  disabled={busy}
                  onClick={() => onDecide(c.slug, item.draftIndex, "yes", note)}
                >
                  {busy ? "…" : "queue it"}
                </button>
                <button
                  type="button"
                  className="nw-btn"
                  data-tone="stop"
                  disabled={busy}
                  onClick={() => onDecide(c.slug, item.draftIndex, "no", note)}
                >
                  reject
                </button>
                <button
                  type="button"
                  className="nw-btn"
                  disabled={busy}
                  onClick={() => onDecide(c.slug, item.draftIndex, "hold", note)}
                >
                  hold
                </button>
              </div>
            </div>
          )}

          {/* Sibling drafts already decided. Approving Wood's post-accept DM
              reads differently once her first touch is a yes. */}
          {Object.keys(c.decisions).length > 0 && (
            <p className="nw-meta mt-3" style={{ color: "var(--nw-mute)" }}>
              already decided on this contact:{" "}
              {Object.entries(c.decisions)
                .map(([idx, rec]) => `draft ${idx} ${rec.decision} (${rec.decided_at})`)
                .join(" · ")}
            </p>
          )}
        </div>
      )}

      {c.prose.followUp && (
        <div className="mt-6">
          <Head label="follow-up trigger" rule="conditional — not queued here" />
          <p className="nw-body max-w-[72ch] whitespace-pre-wrap">{c.prose.followUp}</p>
        </div>
      )}
    </div>
  );
}

/**
 * The evidence ledger. A fixed mono grid: kind, the fact, the source it came
 * from. Invalid rows keep their place and carry their own problem text, because
 * "extro wrote three broken evidence lines" and "extro wrote none" are different
 * failures and the writer needs to be able to tell which one it made.
 */
function EvidenceLedger({
  items,
  groundedBy,
}: {
  items: EvidenceItem[];
  groundedBy: string[];
}) {
  return (
    <section className="mt-4" aria-label="Research evidence">
      <Head
        label="evidence"
        count={items.length ? `${items.filter((e) => e.valid).length}/${items.length}` : undefined}
        rule="the sourced facts this message is built on"
      />

      {items.length === 0 ? (
        <p className="nw-body" style={{ color: "var(--nw-mute)" }}>
          None. The draft states no researched fact, so there is nothing here to check it against.
        </p>
      ) : (
        <ul className="space-y-0">
          {items.map((e, i) => (
            <li
              key={i}
              className="grid grid-cols-[68px_minmax(0,1fr)] gap-x-3 py-2"
              style={{ borderTop: i === 0 ? "none" : "1px solid var(--nw-rule)" }}
            >
              <span
                className="nw-label pt-[2px]"
                style={{ color: e.valid ? "var(--nw-mute)" : "var(--nw-flag)" }}
              >
                {e.kind}
              </span>
              <div className="min-w-0">
                <p className="nw-body" style={{ color: "var(--nw-ink)" }}>
                  {e.fact}
                </p>
                <p className="nw-meta mt-0.5 break-all" style={{ color: "var(--nw-mute)" }}>
                  {e.source || "no source given"}
                  {e.retrieved ? ` · retrieved ${e.retrieved}` : ""}
                </p>
                {e.problems.map((p, j) => (
                  <p key={j} className="nw-meta mt-0.5" style={{ color: "var(--nw-flag)" }}>
                    {p}
                  </p>
                ))}
              </div>
            </li>
          ))}
        </ul>
      )}

      {groundedBy.length > 0 && (
        <p className="nw-meta mt-2" style={{ color: "var(--nw-mute)" }}>
          the message names: {groundedBy.slice(0, 8).join(", ")}
        </p>
      )}
    </section>
  );
}

/** Why this draft cannot go out, in the same words the API returns. */
function Blocked({ headline, reasons }: { headline: string; reasons: string[] }) {
  return (
    <div
      className="mt-3 px-3 py-2"
      style={{ borderLeft: "2px solid var(--nw-flag)", background: "rgba(212,105,74,0.06)" }}
      role="status"
    >
      <div className="nw-label" style={{ color: "var(--nw-flag)" }}>
        {headline}
      </div>
      <ul className="mt-1 space-y-0.5">
        {reasons.map((r, i) => (
          <li key={i} className="nw-body">
            {r}
          </li>
        ))}
      </ul>
    </div>
  );
}
