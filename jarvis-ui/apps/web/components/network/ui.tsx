"use client";

import type { ReactNode } from "react";

/**
 * The board's small vocabulary. Six parts, and that is the whole kit.
 *
 * The previous build had a `Panel` with a glass background, a border, a blur and
 * a drop shadow, and every section on the board was one — so a run-health
 * footnote had the same visual weight as the draft awaiting a verdict. There is
 * no panel component here on purpose. Sections are a label and a hairline;
 * hierarchy comes from position and space, which is free and does not compete.
 */

/** A section head: a small uppercase label, a count, and the governing rule. */
export function Head({
  label,
  count,
  rule,
  right,
  plain = false,
}: {
  label: string;
  /** The number this section is about. Rendered tabular, beside the label. */
  count?: number | string;
  /** The rule or definition that makes the section mean something. */
  rule?: string;
  right?: ReactNode;
  /**
   * The label is PROSE FROM A FILE, not a section name — render it as a name
   * rather than an uppercase eyebrow.
   *
   * A draft's heading is written by extro and runs to a full sentence
   * ("Draft — first touch — THE SEND (was “Variant B”; promoted to
   * primary 2026-08-27)"). Set in the eyebrow style it became the loudest line
   * on the pane, in caps, above the message it was only labelling.
   */
  plain?: boolean;
}) {
  return (
    <div className="flex flex-wrap items-baseline justify-between gap-x-4 gap-y-1 pb-2">
      <div className="flex flex-wrap items-baseline gap-x-3 gap-y-1">
        <h2 className={plain ? "nw-name" : "nw-label"}>{label}</h2>
        {count !== undefined && (
          <span className="nw-meta" style={{ color: "var(--nw-ink)" }}>
            {count}
          </span>
        )}
        {rule && <span className="nw-body" style={{ color: "var(--nw-mute)" }}>{rule}</span>}
      </div>
      {right}
    </div>
  );
}

/**
 * A state word. Text, not a pill — the old board had four bordered chips per
 * card and they read as a row of buttons.
 *
 * `tone` is the only colour decision made outside the design tokens, and it has
 * exactly three non-neutral values because the board only has three states worth
 * colouring.
 */
export function State({
  tone = "neutral",
  children,
  title,
}: {
  tone?: "neutral" | "flag" | "ok" | "sel";
  children: ReactNode;
  title?: string;
}) {
  const color = {
    neutral: "var(--nw-mute)",
    flag: "var(--nw-flag)",
    ok: "var(--nw-ok)",
    sel: "var(--nw-sel)",
  }[tone];
  return (
    <span className="nw-label" style={{ color }} title={title}>
      {children}
    </span>
  );
}

/** A labelled fact. The label is mono and quiet; the value carries the weight. */
export function Fact({
  label,
  children,
  mono = false,
}: {
  label: string;
  children: ReactNode;
  mono?: boolean;
}) {
  return (
    <div className="min-w-0">
      <div className="nw-label">{label}</div>
      <div
        className={mono ? "nw-meta mt-0.5 break-words" : "nw-body mt-0.5"}
        style={{ color: "var(--nw-ink)" }}
      >
        {children}
      </div>
    </div>
  );
}

/**
 * An empty state that states the fact and stops.
 *
 * No illustration, no encouragement, no exclamation mark. If the file itself
 * says what it needs in order to stop being empty, those words are quoted —
 * the file is the authority on its own blockers and paraphrasing it would put
 * the board's guess in front of the file's statement.
 */
export function Empty({ children, needs }: { children: ReactNode; needs?: string[] }) {
  return (
    <div className="py-3">
      <p className="nw-body" style={{ color: "var(--nw-mute)" }}>
        {children}
      </p>
      {needs && needs.length > 0 && (
        <ul className="mt-2 space-y-1">
          {needs.map((n, i) => (
            <li key={i} className="nw-body flex gap-2" style={{ color: "var(--nw-mute)" }}>
              <span className="nw-label shrink-0 pt-[3px]">needs</span>
              <span>{n}</span>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}

/**
 * A callout. Tone is a data attribute, not an inline border.
 *
 * Replaces the 2px coloured `border-left` these all used to carry. That stripe
 * is the reflex every AI-built dashboard reaches for, and on this board it was
 * a fourth signalling device competing with three that already mean something.
 * The tinted ground and the coloured label say the same thing with less.
 */
export function Note({
  tone,
  title,
  role,
  children,
}: {
  tone?: "flag" | "ok";
  /** The one-line verdict. Carries the tone colour; the body stays readable. */
  title?: string;
  role?: "alert" | "status";
  children?: ReactNode;
}) {
  return (
    <div className="nw-note" data-tone={tone} role={role}>
      {title && (
        <div
          className="nw-label"
          style={tone ? { color: `var(--nw-${tone})` } : undefined}
        >
          {title}
        </div>
      )}
      {children}
    </div>
  );
}

/** Hard-error banner. A corrupt store is shown, never silently swallowed. */
export function ErrorBanner({ errors }: { errors: string[] }) {
  if (!errors.length) return null;
  return (
    <div className="mb-3">
      <Note tone="flag" role="alert" title="store unreadable — every write is refused">
        {errors.map((e, i) => (
          <div key={i} className="nw-meta nw-measure mt-1" style={{ color: "var(--nw-ink)" }}>
            {e}
          </div>
        ))}
      </Note>
    </div>
  );
}

/**
 * A drawn chevron. `‹` and `▾` are glyphs from whichever face resolves first —
 * their weight drifts from the text beside them and they sit off the optical
 * centre. One SVG, one stroke width, four directions.
 */
export function Chevron({ dir }: { dir: "left" | "right" | "down" }) {
  const d = {
    left: "M6.5 1.5 2.5 5.5l4 4",
    right: "M3.5 1.5l4 4-4 4",
    down: "M1.5 3.5l4 4 4-4",
  }[dir];
  return (
    <svg className="nw-chev" viewBox="0 0 11 11" aria-hidden focusable="false">
      <path d={d} />
    </svg>
  );
}

/** A hairline. Used instead of a card edge, everywhere. */
export function Rule({ strong = false }: { strong?: boolean }) {
  return (
    <div
      aria-hidden
      style={{
        height: 1,
        background: strong ? "var(--nw-rule-strong)" : "var(--nw-rule)",
      }}
    />
  );
}
