// Icons and the Keel mark, from the council prototype.

export type IconName = "check" | "clock" | "x" | "dot" | "pen" | "bell" | "download" | "out" | "play";

export function Icon({ name, size = 16 }: { name: IconName; size?: number }) {
  const p = {
    width: size,
    height: size,
    viewBox: "0 0 16 16",
    fill: "none",
    stroke: "currentColor",
    strokeWidth: 1.75,
    strokeLinecap: "round" as const,
    strokeLinejoin: "round" as const,
    "aria-hidden": true,
    focusable: "false" as const,
  };
  switch (name) {
    case "check":
      return <svg {...p}><path d="M3.5 8.5l3 3 6-7" /></svg>;
    case "clock":
      return <svg {...p}><circle cx="8" cy="8" r="5.75" /><path d="M8 5v3.25l2 1.25" /></svg>;
    case "x":
      return <svg {...p}><path d="M4.5 4.5l7 7M11.5 4.5l-7 7" /></svg>;
    case "pen":
      return <svg {...p}><path d="M10.5 3.25l2.25 2.25-7 7H3.5v-2.25z" /></svg>;
    case "bell":
      return <svg {...p}><path d="M4.25 11.5V7.25a3.75 3.75 0 017.5 0v4.25l1 1H3.25z" /><path d="M6.75 13.75a1.25 1.25 0 002.5 0" /></svg>;
    case "download":
      return <svg {...p}><path d="M8 2.75v7.5M5 7.5l3 3 3-3M3.25 13.25h9.5" /></svg>;
    case "out":
      return <svg {...p}><path d="M6.5 3.25H3.75v9.5H6.5M9.5 5.25L12.25 8 9.5 10.75M12 8H6.25" /></svg>;
    case "play":
      return <svg {...p}><path d="M5.25 3.75v8.5l7-4.25z" /></svg>;
    default:
      return <svg {...p}><circle cx="8" cy="8" r="4.25" /></svg>;
  }
}

/** A hull in cross-section with the keel below the waterline. */
export function Mark({ size = 26 }: { size?: number }) {
  return (
    <svg width={size} height={size} viewBox="0 0 26 26" aria-hidden="true" focusable="false">
      <path d="M2.5 8.5h21l-5 7.5h-11z" style={{ fill: "var(--brass)" }} />
      <path d="M11.6 16h2.8l-.6 8h-1.6z" style={{ fill: "var(--brass)" }} />
      <path d="M0.5 12.25h25" style={{ stroke: "var(--harbor)", strokeOpacity: 0.6, strokeWidth: 1.25 }} />
    </svg>
  );
}
