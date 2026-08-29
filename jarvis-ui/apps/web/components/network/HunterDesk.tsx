"use client";

import { useMemo } from "react";
import type { NetworkSnapshot } from "@/lib/network";
import type { CoverageGap, ReferralHit, Role } from "@/lib/career-parse.mjs";
import { Empty, Head, Note, Rule, State } from "./ui";
import { roleLaneLabel, whenLabel } from "./lane";

/**
 * THE HUNTER DESK — the career board, read through the one question this page
 * exists to answer: **who do I need to know?**
 *
 * This is not a copy of `/roles`. hunter's own board is organised by role — what
 * is open, what closes when, which packet is written. That view already exists
 * in `areas/career/apply-queue.md`, it is deliberately self-contained (ROLE-SPEC:
 * "if Kenneth has to open a second file to apply, the queue has failed"), and
 * mirroring its 600 lines of paste-ready packet text into a pane here would
 * create a second copy that drifts the moment hunter rewrites it.
 *
 * So this desk shows only the part of hunter's work that is ABOUT PEOPLE, which
 * is the part that was invisible:
 *
 *   1. THE DOORS HE DOESN'T HAVE. For five passes hunter has grepped all 85
 *      contact files against every employer it sourced and written the result —
 *      almost always "**None in CRM**" — into a role file. Each of those is a
 *      qualified networking target that arrives with a fit score and a deadline
 *      already attached. Nothing on this system was reading them.
 *   2. THE DOORS HE HAS, AND THE ONES THAT ARE NAILED SHUT. hunter records
 *      ecosystem-adjacent contacts specifically so a future pass does not
 *      "discover" them and burn the relationship. Those bars are shown as bars.
 *   3. THE CLOCK. What is closing, and whether hunter ran today.
 *
 * The board's other half — the full role list — is at the bottom, as reference,
 * one glance rather than one scroll.
 */
export function HunterDesk({
  snapshot,
  onOpen,
}: {
  snapshot: NetworkSnapshot;
  onOpen: (slug: string) => void;
}) {
  const { career, contacts, today } = snapshot;
  const { queue, gaps, referrals, roles, live, run } = career;

  /** Contacts hunter has named, flattened for the sweep table. */
  const sweep = useMemo(() => {
    const known = new Map(contacts.map((c) => [c.slug, c.name]));
    return Object.entries(referrals)
      .map(([slug, hits]) => ({
        slug,
        /** The CRM's name when the file exists; the slug when it does not — a
         *  role naming a contact file that isn't there is worth seeing, not
         *  papering over. */
        name: known.get(slug) ?? slug,
        exists: known.has(slug),
        hits,
        anyLive: hits.some((h) => !h.barred),
      }))
      .sort((a, b) => {
        if (a.anyLive !== b.anyLive) return a.anyLive ? -1 : 1;
        return a.name.localeCompare(b.name);
      });
  }, [referrals, contacts]);

  const submitted = run.lastRun?.submitted ?? null;

  return (
    <div className="px-5 pt-1 pb-8">
      {/* The count is gaps, not roles — the same number the tab shows. Two
          different figures under one word is how a header stops being read. */}
      <Head
        label="hunter"
        count={gaps.length}
        rule={`live roles with no door · ${live.length} live of ${roles.length} on the board · ${queue.items.length} in the apply queue · hunter never submits, the click is yours`}
      />

      {career.errors.length > 0 && (
        <div className="mb-4">
          <Note
            tone="flag"
            role="alert"
            title="career board partially unreadable — the CRM above is unaffected"
          >
            {career.errors.map((e, i) => (
              <div key={i} className="nw-meta nw-measure mt-1" style={{ color: "var(--nw-ink)" }}>
                {e}
              </div>
            ))}
          </Note>
        </div>
      )}

      {/* ── THE CLOCK ─────────────────────────────────────────────────────── */}
      <section>
        <Head
          label="apply queue"
          count={queue.items.length}
          rule={
            queue.updated
              ? `capped at ${queue.cap} · hunter rewrote it ${queue.updated} · the packets live in areas/career/apply-queue.md`
              : `capped at ${queue.cap} · areas/career/apply-queue.md`
          }
        />

        {queue.mismatch && (
          <p className="nw-meta mb-2" style={{ color: "var(--nw-flag)" }}>
            frontmatter claims {queue.reportedLiveItems} live items, {queue.items.length} numbered
            headings exist. The parsed number is authoritative.
          </p>
        )}
        {queue.overCap && (
          <p className="nw-meta mb-2" style={{ color: "var(--nw-flag)" }}>
            {queue.items.length} items against a self-imposed cap of {queue.cap}.
          </p>
        )}

        {queue.items.length === 0 ? (
          <Empty>
            No numbered items in areas/career/apply-queue.md. hunter writes them on its pass.
          </Empty>
        ) : (
          <table className="nw-table">
            <thead>
              <tr>
                <th scope="col" style={{ width: 28 }}>
                  #
                </th>
                <th scope="col" style={{ width: "26%" }}>
                  employer
                </th>
                <th scope="col">role</th>
                <th scope="col" style={{ width: 150 }}>
                  clock
                </th>
              </tr>
            </thead>
            <tbody>
              {queue.items.map((q) => {
                const late = q.daysToClose !== null && q.daysToClose <= 2;
                return (
                  <tr key={q.n}>
                    <td className="nw-meta" style={{ color: "var(--nw-mute)" }}>
                      {q.n}
                    </td>
                    <td>
                      <span className="nw-name">{q.employer}</span>
                    </td>
                    <td className="max-w-0">
                      <span className="block truncate" title={q.role || q.heading}>
                        {q.role || "—"}
                      </span>
                    </td>
                    <td className="max-w-0">
                      <span
                        className="nw-meta block truncate"
                        style={{ color: late ? "var(--nw-flag)" : "var(--nw-dim)" }}
                        /* The clock is whatever survived splitting the heading on
                           "·", and hunter writes editorial there ("rolling — ⭐
                           NEW, AND THE HIGHEST-SCORING ROLE..."). Truncated with
                           the full text on hover rather than reflowed: a queue
                           row is a clock, and one item's enthusiasm should not
                           set the height of the table. */
                        title={q.closesDate ? `${q.closesDate} — ${q.clock}` : q.clock}
                      >
                        {/* Recomputed against today, never read from the heading:
                            "0 DAYS" is written into the file and is true only on
                            the day hunter wrote it. */}
                        {q.closesDate ? whenLabel(q.daysToClose) : q.clock || "no date stated"}
                      </span>
                      {q.closesDate && (
                        <div className="nw-meta" style={{ color: "var(--nw-mute)" }}>
                          {q.closesDate}
                        </div>
                      )}
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        )}
      </section>

      <div className="my-6">
        <Rule strong />
      </div>

      {/* ── THE PRODUCT: doors that don't exist yet ───────────────────────── */}
      <section>
        <Head
          label="no door"
          count={gaps.length}
          rule="live, packet-eligible roles with nobody in the CRM to ask — the most qualified networking targets the system produces · hunter's own sweep, sorted by clock"
        />

        {gaps.length === 0 ? (
          <Empty>
            {live.length === 0
              ? "No live roles on the board, so nothing to need a door into."
              : "Every live packet-eligible role already has a referral path recorded."}
          </Empty>
        ) : (
          <div className="space-y-4">
            {gaps.map((g) => (
              <GapRow key={g.slug} gap={g} onOpen={onOpen} />
            ))}
          </div>
        )}
      </section>

      <div className="my-6">
        <Rule strong />
      </div>

      {/* ── THE SWEEP: people hunter has already ruled on ─────────────────── */}
      <section>
        <Head
          label="referral sweep"
          count={sweep.length}
          rule="contacts hunter named on a role · a bar is a warning it wrote so a future pass wouldn't burn them"
        />

        {sweep.length === 0 ? (
          <Empty>
            hunter has not named a single contact on any role. Every `## Referral path` section
            on the board reads &ldquo;None in CRM&rdquo;.
          </Empty>
        ) : (
          <div className="space-y-4">
            {sweep.map((s) => (
              <article key={s.slug}>
                <div className="flex flex-wrap items-baseline gap-x-3 gap-y-1">
                  {s.exists ? (
                    <button
                      type="button"
                      onClick={() => onOpen(s.slug)}
                      className="nw-name text-left hover:underline"
                    >
                      {s.name}
                    </button>
                  ) : (
                    <span className="nw-name">{s.name}</span>
                  )}
                  {!s.exists && (
                    <State tone="flag" title="a role file names this contact file, but it is not in areas/network/contacts/">
                      no such contact file
                    </State>
                  )}
                  {s.anyLive ? (
                    <State tone="ok">live path</State>
                  ) : (
                    <State tone="flag">barred on every role</State>
                  )}
                </div>
                <ul className="mt-1 space-y-1.5">
                  {s.hits.map((h) => (
                    <HitRow key={`${s.slug}:${h.slug}`} hit={h} />
                  ))}
                </ul>
              </article>
            ))}
          </div>
        )}
      </section>

      <div className="my-6">
        <Rule strong />
      </div>

      {/* ── REFERENCE: the whole board ────────────────────────────────────── */}
      <section>
        <Head
          label="board"
          count={roles.length}
          rule={
            run.lastRun
              ? `last pass ${run.lastRun.date} — sourced ${run.lastRun.sourced}, packets ${run.lastRun.packets}` +
                (submitted === null ? "" : `, submitted ${submitted}`)
              : "no structured run line in areas/career/hunter/state.md"
          }
        />

        {submitted === 0 && (
          /* The board's real finding, and it is not hunter's to fix: packets are
             written and nothing is sent. Stated once, flatly, in the place the
             number appears — not repeated as a nag on every pane. */
          <p className="nw-meta mb-2" style={{ color: "var(--nw-flag)" }}>
            0 submitted on the last pass. hunter writes packets; the submit click is Kenneth&rsquo;s
            and no agent will ever make it.
          </p>
        )}

        {roles.length === 0 ? (
          <Empty>No role files in areas/career/roles/.</Empty>
        ) : (
          <table className="nw-table">
            <thead>
              <tr>
                <th scope="col" style={{ width: "24%" }}>
                  employer
                </th>
                <th scope="col">role</th>
                <th scope="col" style={{ width: 96 }}>
                  lane
                </th>
                <th scope="col" style={{ width: 52 }}>
                  fit
                </th>
                <th scope="col" style={{ width: 108 }}>
                  closes
                </th>
                <th scope="col" style={{ width: 130 }}>
                  state
                </th>
              </tr>
            </thead>
            <tbody>
              {roles.map((r) => (
                <RoleRow key={r.slug} role={r} today={today} />
              ))}
            </tbody>
          </table>
        )}
      </section>
    </div>
  );
}

/**
 * One coverage gap.
 *
 * Rendered as a block rather than a table row because the interesting part is
 * the prose: WHY there is no door, and which contact looks like one but isn't.
 * A row would have to truncate that, and the truncated version — a name with no
 * bar attached — is exactly the misreading the bar exists to prevent.
 */
function GapRow({ gap, onOpen }: { gap: CoverageGap; onOpen: (slug: string) => void }) {
  const late = gap.daysToClose !== null && gap.daysToClose <= 14;
  return (
    <article>
      <div className="flex flex-wrap items-baseline justify-between gap-x-4 gap-y-1">
        <div className="flex flex-wrap items-baseline gap-x-3 gap-y-1">
          <span className="nw-name">{gap.employer || gap.slug}</span>
          <span className="nw-body" style={{ color: "var(--nw-mute)" }}>
            {gap.role}
          </span>
        </div>
        <div className="flex flex-wrap items-baseline gap-x-3 gap-y-1">
          <State>{roleLaneLabel(gap.lane)}</State>
          <span className="nw-meta" style={{ color: "var(--nw-ink)" }}>
            fit {gap.score ?? "—"}
          </span>
          <span
            className="nw-meta"
            style={{ color: late ? "var(--nw-flag)" : "var(--nw-dim)" }}
          >
            {gap.rolling
              ? "rolling"
              : gap.daysToClose !== null
                ? `${whenLabel(gap.daysToClose)} · ${gap.closes}`
                : gap.closes || "no close date"}
          </span>
          {gap.status === "unverified" && (
            <State tone="flag" title="first-party source not retrieved — held out of the apply queue by the gate">
              unverified
            </State>
          )}
        </div>
      </div>

      {gap.mentions.length > 0 ? (
        <p className="nw-body nw-measure mt-1" style={{ color: "var(--nw-mute)" }}>
          {/* hunter recorded no path, but a contact file mentions the employer.
              Both facts are shown; neither is resolved here. hunter reads the
              whole file and applies judgment, this is a substring match — so a
              hit means "open the file", not "you have a door". */}
          hunter recorded no path, but{" "}
          {gap.mentions.map((m, i) => (
            <span key={m.slug}>
              {i > 0 && ", "}
              <button
                type="button"
                onClick={() => onOpen(m.slug)}
                className="hover:underline"
                style={{ color: "var(--nw-ink)" }}
              >
                {m.name}
              </button>
            </span>
          ))}{" "}
          mention{gap.mentions.length === 1 ? "s" : ""} them. Substring match, not hunter&rsquo;s
          verdict — open the file before acting on it.
        </p>
      ) : null}
      {/* No paragraph in the no-mentions case. "Nobody in the CRM mentions them"
          is the DEFINITION of this section — the Head already says it — so
          printing it per row said nothing new nine times and cost about 40% of
          the desk's vertical space. A row now spends its height only on what is
          true of that row: who mentions them, or what is barred and why. */}

      {gap.barred.length > 0 && (
        <ul className="mt-1 space-y-1">
          {gap.barred.map((b) => (
            <li key={b.slug} className="nw-meta nw-measure" style={{ color: "var(--nw-flag)" }}>
              <span className="nw-label" style={{ color: "var(--nw-flag)" }}>
                barred{" "}
              </span>
              {b.slug} — {b.note}
            </li>
          ))}
        </ul>
      )}
    </article>
  );
}

function HitRow({ hit }: { hit: ReferralHit }) {
  return (
    <li className="nw-meta nw-measure" style={{ color: "var(--nw-mute)" }}>
      <span className="nw-label" style={{ color: hit.barred ? "var(--nw-flag)" : "var(--nw-ok)" }}>
        {hit.barred ? "barred" : "path"}{" "}
      </span>
      <span style={{ color: "var(--nw-ink)" }}>{hit.employer}</span>
      {hit.role ? ` · ${hit.role}` : ""}
      {hit.score !== null ? ` · fit ${hit.score}` : ""}
      {hit.note && <div className="mt-0.5">{hit.note}</div>}
    </li>
  );
}

function RoleRow({ role, today }: { role: Role; today: string }) {
  const late = role.daysToClose !== null && role.daysToClose <= 14;
  const dead = role.status === "killed" || role.status === "closed";
  return (
    <tr style={dead ? { opacity: 0.55 } : undefined}>
      <td>
        <span className="nw-name">{role.employer || role.slug}</span>
      </td>
      <td className="max-w-0">
        <span className="block truncate" title={role.role}>
          {role.role || "—"}
        </span>
      </td>
      <td>
        <span className="nw-meta" style={{ color: "var(--nw-mute)" }}>
          {roleLaneLabel(role.lane)}
        </span>
      </td>
      <td>
        <span className="nw-meta" style={{ color: "var(--nw-ink)" }}>
          {role.score ?? "—"}
        </span>
      </td>
      <td>
        {role.rolling ? (
          <span className="nw-meta" style={{ color: "var(--nw-dim)" }}>
            rolling
          </span>
        ) : role.closesDate ? (
          <>
            <span
              className="nw-meta"
              style={{ color: late && !dead ? "var(--nw-flag)" : "var(--nw-dim)" }}
            >
              {whenLabel(role.daysToClose)}
            </span>
            <div className="nw-meta" style={{ color: "var(--nw-mute)" }}>
              {role.closesDate}
            </div>
          </>
        ) : (
          <span className="nw-meta" style={{ color: "var(--nw-mute)" }}>
            {role.closes || "—"}
          </span>
        )}
      </td>
      <td>
        <div className="flex flex-wrap gap-x-3 gap-y-0.5">
          <State tone={role.live ? "sel" : "neutral"}>{role.status || "no status"}</State>
          {!role.gateComplete && (
            <State tone="flag" title={`ROLE-SPEC five-field gate: missing ${role.gateMissing.join(", ")}`}>
              gate hole
            </State>
          )}
          {role.dateConfidence === "estimated" && !role.rolling && (
            <State tone="flag" title="the close date is inferred from a prior cycle, not stated by the employer">
              date estimated
            </State>
          )}
          {role.packet === "drafted" && <State tone="ok">packet</State>}
          {role.referralContacts.some((c) => !c.barred) && <State tone="ok">has a path</State>}
          {role.revisit && role.revisit > today && (
            <State title={`hunter revisits on ${role.revisit}`}>revisit {role.revisit}</State>
          )}
        </div>
      </td>
    </tr>
  );
}
