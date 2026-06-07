/**
 * Four thin L-shaped corner brackets framing the viewport — the cheap, high-
 * payoff "command center" motif. Purely decorative, behind all content and
 * non-interactive. Accent color at low opacity so it reads as a frame, not a box.
 */
export function HudFrame() {
  const base =
    "pointer-events-none absolute h-12 w-12 border-[var(--accent)]/20";
  return (
    <div aria-hidden className="pointer-events-none absolute inset-0 z-0">
      <div className={`${base} left-3 top-3 rounded-tl border-l border-t`} />
      <div className={`${base} right-3 top-3 rounded-tr border-r border-t`} />
      <div className={`${base} bottom-3 left-3 rounded-bl border-b border-l`} />
      <div className={`${base} bottom-3 right-3 rounded-br border-b border-r`} />
    </div>
  );
}
