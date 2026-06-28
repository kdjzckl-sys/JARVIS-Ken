/**
 * Arc-reactor framing for the central orb — concentric glowing rings, two of them
 * slowly counter-rotating so the core reads as a living neural reactor (the
 * Command Bridge centerpiece). Purely decorative, centered on the viewport,
 * sits in the orb's z-0 layer behind the orb itself.
 */
export function CommandCore() {
  return (
    <div aria-hidden className="pointer-events-none absolute inset-0">
      {/* outer static halo */}
      <div
        className="reactor-ring"
        style={{ width: "46vmin", height: "46vmin", borderColor: "rgba(168,85,247,0.14)" }}
      />
      {/* cyan dashed ring, rotating */}
      <div
        className="reactor-ring animate-ring-spin"
        style={{
          width: "36vmin",
          height: "36vmin",
          borderStyle: "dashed",
          borderColor: "rgba(34,211,238,0.28)",
        }}
      />
      {/* purple dashed ring, counter-rotating */}
      <div
        className="reactor-ring animate-ring-spin-rev"
        style={{
          width: "27vmin",
          height: "27vmin",
          borderStyle: "dashed",
          borderColor: "rgba(168,85,247,0.30)",
        }}
      />
    </div>
  );
}
