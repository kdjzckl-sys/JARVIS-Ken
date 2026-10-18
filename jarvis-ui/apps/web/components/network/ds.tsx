"use client";

import type { ButtonHTMLAttributes, ReactNode } from "react";

/**
 * The Network CRM component vocabulary.
 *
 * Small on purpose — eight primitives and an icon set. The route it replaced
 * had a six-part kit with no button variants and no badge, so every control
 * ended up as bespoke inline styles and the approve action looked identical to
 * the two controls that park work. Here the variants ARE the hierarchy: there
 * is exactly one filled button style and exactly one accent colour, and a
 * component either uses them or it is not the primary thing on the screen.
 *
 * Everything renders from `.nx-*` classes in globals.css. No inline colour
 * literals live in this file — a token is the only way to name a colour on this
 * route, so a future edit cannot quietly introduce a fifth grey.
 */

/* ── button ──────────────────────────────────────────────────────────────── */

type ButtonVariant = "primary" | "secondary" | "ghost" | "danger";

export function Button({
  variant = "secondary",
  size,
  children,
  ...rest
}: {
  variant?: ButtonVariant;
  size?: "sm";
  children: ReactNode;
} & ButtonHTMLAttributes<HTMLButtonElement>) {
  return (
    <button type="button" className="nx-btn" data-variant={variant} data-size={size} {...rest}>
      {children}
    </button>
  );
}

/* ── badge ───────────────────────────────────────────────────────────────── */

export type Tone = "neutral" | "ok" | "warn" | "danger" | "accent";

/**
 * A state word. It always carries its LABEL, never colour alone — the board is
 * read by one person under time pressure and a bare coloured dot is a legend
 * lookup he does not have time for.
 */
export function Badge({
  tone = "neutral",
  children,
  title,
}: {
  tone?: Tone;
  children: ReactNode;
  title?: string;
}) {
  return (
    <span className="nx-badge" data-tone={tone === "neutral" ? undefined : tone} title={title}>
      {children}
    </span>
  );
}

/* ── panel ───────────────────────────────────────────────────────────────── */

export function Panel({ children, className = "" }: { children: ReactNode; className?: string }) {
  return <section className={`nx-panel ${className}`}>{children}</section>;
}

export function PanelHead({
  title,
  count,
  hint,
  right,
}: {
  title: string;
  count?: number | string;
  hint?: string;
  right?: ReactNode;
}) {
  return (
    <div className="nx-panel-head">
      <h2 className="nx-h3">{title}</h2>
      {count !== undefined && (
        <span className="nx-badge nx-num">{count}</span>
      )}
      {hint && <span className="nx-meta truncate">{hint}</span>}
      {right && <div className="ml-auto flex items-center gap-2">{right}</div>}
    </div>
  );
}

/* ── section label ───────────────────────────────────────────────────────── */

export function SectionLabel({ children }: { children: ReactNode }) {
  return <div className="nx-label">{children}</div>;
}

/* ── callout ─────────────────────────────────────────────────────────────── */

export function Callout({
  tone,
  title,
  children,
  role,
}: {
  tone?: "ok" | "warn" | "danger";
  title?: string;
  children?: ReactNode;
  role?: "alert" | "status";
}) {
  return (
    <div className="nx-callout" data-tone={tone} role={role}>
      {title && (
        <div className="nx-h3 mb-1" style={tone ? { color: `var(--nx-${tone})` } : undefined}>
          {title}
        </div>
      )}
      {children}
    </div>
  );
}

/* ── empty state ─────────────────────────────────────────────────────────── */

/**
 * States the fact and stops. No illustration and no encouragement: an empty
 * queue here is usually correct, and dressing it up would make a true reading
 * of the data look like a failure.
 */
export function EmptyState({ title, children }: { title: string; children?: ReactNode }) {
  return (
    <div className="px-5 py-10 text-center">
      <div className="nx-h3">{title}</div>
      {children && <p className="nx-body mx-auto mt-2 max-w-[46ch]">{children}</p>}
    </div>
  );
}

/* ── labelled fact ───────────────────────────────────────────────────────── */

export function Field({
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
      <div className="nx-label">{label}</div>
      <div className={`mt-1 break-words ${mono ? "nx-mono" : "nx-body"}`} style={{ color: "var(--nx-fg)" }}>
        {children}
      </div>
    </div>
  );
}

/* ── error banner ────────────────────────────────────────────────────────── */

/** A corrupt store is shown, never silently swallowed. */
export function ErrorBanner({ errors }: { errors: string[] }) {
  if (!errors.length) return null;
  return (
    <Callout tone="danger" role="alert" title="Store unreadable — every write is refused">
      {errors.map((e, i) => (
        <div key={i} className="nx-mono mt-1" style={{ color: "var(--nx-fg)" }}>
          {e}
        </div>
      ))}
    </Callout>
  );
}

/* ── icons ───────────────────────────────────────────────────────────────────
   Drawn, not typed. A glyph like `‹` or `▾` resolves from whichever face wins
   and drifts in weight and optical centre from the text beside it. One stroke
   width, one box, one source. */

type IconName =
  | "inbox"
  | "users"
  | "building"
  | "compass"
  | "search"
  | "chevron-left"
  | "chevron-right"
  | "chevron-down"
  | "external"
  | "check"
  | "x"
  | "clock"
  | "lock"
  | "alert"
  | "file"
  | "tag";

const PATHS: Record<IconName, string> = {
  inbox: "M2 9.5h3.5l1.2 2h4.6l1.2-2H16M2 9.5 4.4 3.2h9.2L16 9.5v5.3H2z",
  users: "M6.2 8.2a2.4 2.4 0 1 0 0-4.8 2.4 2.4 0 0 0 0 4.8M1.8 15v-1.4a3 3 0 0 1 3-3h2.8a3 3 0 0 1 3 3V15M12 3.6a2.4 2.4 0 0 1 0 4.6M13.4 10.7a3 3 0 0 1 2.8 3V15",
  building: "M3.2 15.2V3.4a1 1 0 0 1 1-1h6.2a1 1 0 0 1 1 1v11.8M11.4 7h2.4a1 1 0 0 1 1 1v7.2M1.6 15.2h14.8M5.8 5.4h3M5.8 8.2h3M5.8 11h3",
  compass: "M9 16a7 7 0 1 0 0-14 7 7 0 0 0 0 14M11.8 6.2 10.4 10.4 6.2 11.8l1.4-4.2z",
  search: "M8.2 13.6a5.4 5.4 0 1 0 0-10.8 5.4 5.4 0 0 0 0 10.8M15.4 15.4 12 12",
  "chevron-left": "M11 3.5 6 9l5 5.5",
  "chevron-right": "M7 3.5 12 9l-5 5.5",
  "chevron-down": "M3.5 7 9 12l5.5-5",
  external: "M14.4 10v4a1.4 1.4 0 0 1-1.4 1.4H4a1.4 1.4 0 0 1-1.4-1.4V5A1.4 1.4 0 0 1 4 3.6h4M11 2.6h4.4V7M8 10l7.2-7.2",
  check: "M3.4 9.4 7 13l7.6-8",
  x: "M4.2 4.2 13.8 13.8M13.8 4.2 4.2 13.8",
  clock: "M9 16a7 7 0 1 0 0-14 7 7 0 0 0 0 14M9 5.2V9l2.6 1.6",
  lock: "M4.4 7.8h9.2a1 1 0 0 1 1 1v5.4a1 1 0 0 1-1 1H4.4a1 1 0 0 1-1-1V8.8a1 1 0 0 1 1-1M6.2 7.8V5.6a2.8 2.8 0 0 1 5.6 0v2.2",
  alert: "M9 6.2v3.6M9 12.6h.01M7.7 2.9 1.5 13.4a1.5 1.5 0 0 0 1.3 2.2h12.4a1.5 1.5 0 0 0 1.3-2.2L10.3 2.9a1.5 1.5 0 0 0-2.6 0",
  file: "M4.5 1.8h6l3.5 3.5v10.9H4.5zM10.5 1.8v3.5H14M6.8 9h4.4M6.8 11.8h4.4",
  tag: "M2.2 2.2h6.1l7.5 7.5-6.1 6.1-7.5-7.5zM5.6 5.6h.01",
};

export function Icon({ name, className = "" }: { name: IconName; className?: string }) {
  return (
    <svg className={`nx-icon ${className}`} viewBox="0 0 18 18" aria-hidden focusable="false">
      <path d={PATHS[name]} />
    </svg>
  );
}
